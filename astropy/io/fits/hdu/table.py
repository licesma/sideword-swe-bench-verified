

import contextlib
import csv
import operator
import os
import re
import sys
import textwrap
import warnings
from contextlib import suppress

import numpy as np
from numpy import char as chararray

from astropy.io.fits.column import (
    ATTRIBUTE_TO_KEYWORD,
    FITS2NUMPY,
    KEYWORD_NAMES,
    KEYWORD_TO_ATTRIBUTE,
    TDEF_RE,
    ColDefs,
    Column,
    _AsciiColDefs,
    _cmp_recformats,
    _convert_format,
    _FormatP,
    _FormatQ,
    _makep,
    _parse_tformat,
    _scalar_to_format,
)
from astropy.io.fits.fitsrec import FITS_rec, _get_recarray_field, _has_unicode_fields
from astropy.io.fits.header import Header, _pad_length
from astropy.io.fits.util import _is_int, _str_to_num, path_like
from astropy.utils import lazyproperty
from astropy.utils.exceptions import AstropyDeprecationWarning

from .base import DELAYED, ExtensionHDU, _ValidHDU


class FITSTableDumpDialect(csv.excel):

    delimiter = " "
    lineterminator = "\n"
    quotechar = '"'
    quoting = csv.QUOTE_ALL
    skipinitialspace = True


class _TableLikeHDU(_ValidHDU):

    _data_type = FITS_rec
    _columns_type = ColDefs

    _uint = False

    _load_variable_length_data = True

    @classmethod
    def match_header(cls, header):
        raise NotImplementedError

    @classmethod
    def from_columns(
        cls,
        columns,
        header=None,
        nrows=0,
        fill=False,
        character_as_bytes=False,
        **kwargs,
    ):
        coldefs = cls._columns_type(columns)
        data = FITS_rec.from_columns(
            coldefs, nrows=nrows, fill=fill, character_as_bytes=character_as_bytes
        )
        hdu = cls(
            data=data, header=header, character_as_bytes=character_as_bytes, **kwargs
        )
        coldefs._add_listener(hdu)
        return hdu

    @lazyproperty
    def columns(self):
        return ColDefs([])

    @property
    def _nrows(self):
        raise NotImplementedError

    def _get_tbdata(self):
        columns = self.columns

        if (
            self._load_variable_length_data
            and any(type(r) in (_FormatP, _FormatQ) for r in columns._recformats)
            and self._data_size is not None
            and self._data_size > self._theap
        ):
            raw_data = self._get_raw_data(self._data_size, np.uint8, self._data_offset)
            tbsize = self._header["NAXIS1"] * self._header["NAXIS2"]
            data = raw_data[:tbsize].view(dtype=columns.dtype, type=np.rec.recarray)
        else:
            raw_data = self._get_raw_data(self._nrows, columns.dtype, self._data_offset)
            if raw_data is None:
                raw_data = np.array([], dtype=columns.dtype)

            data = raw_data.view(np.rec.recarray)

        self._init_tbdata(data)
        data = data.view(self._data_type)
        data._load_variable_length_data = self._load_variable_length_data
        columns._add_listener(data)
        return data

    def _init_tbdata(self, data):
        columns = self.columns

        data.dtype = data.dtype.newbyteorder(">")

        data._uint = self._uint

        data._heapoffset = self._theap
        data._heapsize = self._header["PCOUNT"]
        tbsize = self._header["NAXIS1"] * self._header["NAXIS2"]
        data._gap = self._theap - tbsize

        for idx, col in enumerate(columns):
            col.array = data.field(idx)

        del columns._arrays

    def _update_load_data(self):
        if not self._data_loaded:
            self.data

    def _update_column_added(self, columns, column):
        self.data = FITS_rec.from_columns(
            self.columns,
            nrows=self._nrows,
            fill=False,
            character_as_bytes=self._character_as_bytes,
        )

    def _update_column_removed(self, columns, col_idx):
        self.data = FITS_rec.from_columns(
            self.columns,
            nrows=self._nrows,
            fill=False,
            character_as_bytes=self._character_as_bytes,
        )


class _TableBaseHDU(ExtensionHDU, _TableLikeHDU):

    _manages_own_heap = False
    """
    This flag implies that when writing VLA tables (P/Q format) the heap
    pointers that go into P/Q table columns should not be reordered or
    rearranged in any way by the default heap management code.

    This is included primarily as an optimization for compressed image HDUs
    which perform their own heap maintenance.
    """

    def __init__(
        self,
        data=None,
        header=None,
        name=None,
        uint=False,
        ver=None,
        character_as_bytes=False,
    ):
        super().__init__(data=data, header=header, name=name, ver=ver)

        self._uint = uint
        self._character_as_bytes = character_as_bytes

        if data is DELAYED:
            if header is None:
                raise ValueError("No header to setup HDU.")

            else:
                self._header = header
        else:
            cards = [
                ("XTENSION", self._extension, self._ext_comment),
                ("BITPIX", 8, "array data type"),
                ("NAXIS", 2, "number of array dimensions"),
                ("NAXIS1", 0, "length of dimension 1"),
                ("NAXIS2", 0, "length of dimension 2"),
                ("PCOUNT", 0, "number of group parameters"),
                ("GCOUNT", 1, "number of groups"),
                ("TFIELDS", 0, "number of table fields"),
            ]

            if header is not None:
                hcopy = header.copy(strip=True)
                cards.extend(hcopy.cards)

            self._header = Header(cards)

            if isinstance(data, np.ndarray) and data.dtype.fields is not None:
                if isinstance(data, self._data_type):
                    self.data = data
                else:
                    self.data = self._data_type.from_columns(data)

                if header is not None:
                    future_ignore = set()
                    for keyword in header.keys():
                        match = TDEF_RE.match(keyword)
                        try:
                            base_keyword = match.group("label")
                        except Exception:
                            continue
                        if base_keyword in {
                            "TCTYP",
                            "TCUNI",
                            "TCRPX",
                            "TCRVL",
                            "TCDLT",
                            "TRPOS",
                        }:
                            future_ignore.add(base_keyword)
                    if future_ignore:
                        keys = ", ".join(x + "n" for x in sorted(future_ignore))
                        warnings.warn(
                            "The following keywords are now recognized as special "
                            "column-related attributes and should be set via the "
                            "Column objects: {}. In future, these values will be "
                            "dropped from manually specified headers automatically "
                            "and replaced with values generated based on the "
                            "Column objects.".format(keys),
                            AstropyDeprecationWarning,
                        )

                self._header["NAXIS1"] = self.data._raw_itemsize
                self._header["NAXIS2"] = self.data.shape[0]
                self._header["TFIELDS"] = len(self.data._coldefs)

                self.columns = self.data._coldefs
                self.columns._add_listener(self.data)
                self.update()

                with suppress(TypeError, AttributeError):
                    for idx, col in enumerate(self.columns):
                        col.array = self.data.field(idx)

                    del self.columns._arrays
            elif data is None:
                pass
            else:
                raise TypeError("Table data has incorrect type.")

        if name:
            self.name = name
        if ver is not None:
            self.ver = ver

    @classmethod
    def match_header(cls, header):
        raise NotImplementedError

    @lazyproperty
    def columns(self):
        if self._has_data and hasattr(self.data, "_coldefs"):
            return self.data._coldefs
        return self._columns_type(self)

    @lazyproperty
    def data(self):
        data = self._get_tbdata()
        data._coldefs = self.columns
        data._character_as_bytes = self._character_as_bytes
        del self.columns
        return data

    @data.setter
    def data(self, data):
        if "data" in self.__dict__:
            if self.__dict__["data"] is data:
                return
            else:
                self._data_replaced = True
        else:
            self._data_replaced = True

        self._modified = True

        if data is None and self.columns:
            formats = ",".join(self.columns._recformats)
            data = np.rec.array(
                None, formats=formats, names=self.columns.names, shape=0
            )

        if isinstance(data, np.ndarray) and data.dtype.fields is not None:
            data = data.view(self._data_type)

            if not isinstance(data.columns, self._columns_type):
                new_columns = self._columns_type(data.columns)
                data = FITS_rec.from_columns(new_columns)

            if "data" in self.__dict__:
                self.columns._remove_listener(self.__dict__["data"])
            self.__dict__["data"] = data

            self.columns = self.data.columns
            self.columns._add_listener(self.data)
            self.update()

            with suppress(TypeError, AttributeError):
                for idx, col in enumerate(self.columns):
                    col.array = self.data.field(idx)

                del self.columns._arrays
        elif data is None:
            pass
        else:
            raise TypeError("Table data has incorrect type.")

        return data

    @property
    def _nrows(self):
        if not self._data_loaded:
            return self._header.get("NAXIS2", 0)
        else:
            return len(self.data)

    @lazyproperty
    def _theap(self):
        size = self._header["NAXIS1"] * self._header["NAXIS2"]
        return self._header.get("THEAP", size)

    def update(self):
        self._header.set("NAXIS1", self.data._raw_itemsize, after="NAXIS")
        self._header.set("NAXIS2", self.data.shape[0], after="NAXIS1")
        self._header.set("TFIELDS", len(self.columns), after="GCOUNT")

        self._clear_table_keywords()
        self._populate_table_keywords()

    def copy(self):
        return self.__class__(data=self.data.copy(), header=self._header.copy())

    def _prewriteto(self, checksum=False, inplace=False):
        if self._has_data:
            self.data._scale_back(update_heap_pointers=not self._manages_own_heap)
            self._header["TFIELDS"] = len(self.data._coldefs)
            self._header["NAXIS2"] = self.data.shape[0]

            tbsize = self._header["NAXIS1"] * self._header["NAXIS2"]
            heapstart = self._header.get("THEAP", tbsize)
            self.data._gap = heapstart - tbsize
            pcount = self.data._heapsize + self.data._gap
            if pcount > 0:
                self._header["PCOUNT"] = pcount

            self._populate_table_keywords()

            for idx in range(self.data._nfields):
                format = self.data._coldefs._recformats[idx]
                if isinstance(format, _FormatP):
                    _max = self.data.field(idx).max
                    format_cls = format.__class__
                    format = format_cls(format.dtype, repeat=format.repeat, max=_max)
                    self._header["TFORM" + str(idx + 1)] = format.tform
        return super()._prewriteto(checksum, inplace)

    def _verify(self, option="warn"):
        errs = super()._verify(option=option)
        if len(self._header) > 1:
            if not (
                isinstance(self._header[0], str)
                and self._header[0].rstrip() == self._extension
            ):
                err_text = "The XTENSION keyword must match the HDU type."
                fix_text = f"Converted the XTENSION keyword to {self._extension}."

                def fix(header=self._header):
                    header[0] = (self._extension, self._ext_comment)

                errs.append(
                    self.run_option(
                        option, err_text=err_text, fix_text=fix_text, fix=fix
                    )
                )

            self.req_cards("NAXIS", None, lambda v: (v == 2), 2, option, errs)
            self.req_cards("BITPIX", None, lambda v: (v == 8), 8, option, errs)
            self.req_cards(
                "TFIELDS",
                7,
                lambda v: (_is_int(v) and v >= 0 and v <= 999),
                0,
                option,
                errs,
            )
            tfields = self._header["TFIELDS"]
            for idx in range(tfields):
                self.req_cards("TFORM" + str(idx + 1), None, None, None, option, errs)
        return errs

    def _summary(self):
        class_name = self.__class__.__name__

        if self._data_loaded:
            if self.data is None:
                nrows = 0
            else:
                nrows = len(self.data)

            ncols = len(self.columns)
            format = self.columns.formats

        else:
            nrows = self._header["NAXIS2"]
            ncols = self._header["TFIELDS"]
            format = ", ".join(
                [self._header["TFORM" + str(j + 1)] for j in range(ncols)]
            )
            format = f"[{format}]"
        dims = f"{nrows}R x {ncols}C"
        ncards = len(self._header)

        return (self.name, self.ver, class_name, ncards, dims, format)

    def _update_column_removed(self, columns, idx):
        super()._update_column_removed(columns, idx)

        self._clear_table_keywords(index=idx)

    def _update_column_attribute_changed(
        self, column, col_idx, attr, old_value, new_value
    ):
        base_keyword = ATTRIBUTE_TO_KEYWORD[attr]
        keyword = base_keyword + str(col_idx + 1)

        if keyword in self._header:
            if new_value is None:
                del self._header[keyword]
            else:
                self._header[keyword] = new_value
        else:
            keyword_idx = KEYWORD_NAMES.index(base_keyword)
            for before_keyword in reversed(KEYWORD_NAMES[:keyword_idx]):
                before_keyword += str(col_idx + 1)
                if before_keyword in self._header:
                    self._header.insert(
                        before_keyword, (keyword, new_value), after=True
                    )
                    break
            else:
                for after_keyword in KEYWORD_NAMES[keyword_idx + 1 :]:
                    after_keyword += str(col_idx + 1)
                    if after_keyword in self._header:
                        self._header.insert(after_keyword, (keyword, new_value))
                        break
                else:
                    self._header[keyword] = new_value

    def _clear_table_keywords(self, index=None):
        table_keywords = []

        for idx, keyword in enumerate(self._header.keys()):
            match = TDEF_RE.match(keyword)
            try:
                base_keyword = match.group("label")
            except Exception:
                continue

            if base_keyword in KEYWORD_TO_ATTRIBUTE:
                if base_keyword in {
                    "TCTYP",
                    "TCUNI",
                    "TCRPX",
                    "TCRVL",
                    "TCDLT",
                    "TRPOS",
                }:
                    continue

                num = int(match.group("num")) - 1
                table_keywords.append((idx, match.group(0), base_keyword, num))

        rev_sorted_idx_0 = sorted(
            table_keywords, key=operator.itemgetter(0), reverse=True
        )
        for idx, keyword, _, num in rev_sorted_idx_0:
            if index is None or index == num:
                del self._header[idx]

        if index is not None:
            sorted_idx_3 = sorted(table_keywords, key=operator.itemgetter(3))
            for _, keyword, base_keyword, num in sorted_idx_3:
                if num <= index:
                    continue

                old_card = self._header.cards[keyword]
                new_card = (base_keyword + str(num), old_card.value, old_card.comment)
                self._header.insert(keyword, new_card)
                del self._header[keyword]

            if "TFIELDS" in self._header:
                self._header["TFIELDS"] -= 1

    def _populate_table_keywords(self):
        for idx, column in enumerate(self.columns):
            for keyword, attr in KEYWORD_TO_ATTRIBUTE.items():
                val = getattr(column, attr)
                if val is not None:
                    keyword = keyword + str(idx + 1)
                    self._header[keyword] = val


class TableHDU(_TableBaseHDU):

    _extension = "TABLE"
    _ext_comment = "ASCII table extension"

    _padding_byte = " "
    _columns_type = _AsciiColDefs

    __format_RE = re.compile(r"(?P<code>[ADEFIJ])(?P<width>\d+)(?:\.(?P<prec>\d+))?")

    def __init__(
        self, data=None, header=None, name=None, ver=None, character_as_bytes=False
    ):
        super().__init__(
            data, header, name=name, ver=ver, character_as_bytes=character_as_bytes
        )

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()
        return card.keyword == "XTENSION" and xtension == cls._extension

    def _get_tbdata(self):
        columns = self.columns
        names = [n for idx, n in enumerate(columns.names)]

        dup = np.rec.find_duplicate(names)

        if dup:
            raise ValueError(f"Duplicate field names: {dup}")

        itemsize = columns.spans[-1] + columns.starts[-1] - 1
        dtype = {}

        for idx in range(len(columns)):
            data_type = "S" + str(columns.spans[idx])

            if idx == len(columns) - 1:
                if self._header["NAXIS1"] > itemsize:
                    data_type = "S" + str(
                        columns.spans[idx] + self._header["NAXIS1"] - itemsize
                    )
            dtype[columns.names[idx]] = (data_type, columns.starts[idx] - 1)

        raw_data = self._get_raw_data(self._nrows, dtype, self._data_offset)
        data = raw_data.view(np.rec.recarray)
        self._init_tbdata(data)
        return data.view(self._data_type)

    def _calculate_datasum(self):
        if self._has_data:
            bytes_array = self.data.view(type=np.ndarray, dtype=np.ubyte)
            padding = np.frombuffer(_pad_length(self.size) * b" ", dtype=np.ubyte)

            d = np.append(bytes_array, padding)

            cs = self._compute_checksum(d)
            return cs
        else:
            return super()._calculate_datasum()

    def _verify(self, option="warn"):
        errs = super()._verify(option=option)
        self.req_cards("PCOUNT", None, lambda v: (v == 0), 0, option, errs)
        tfields = self._header["TFIELDS"]
        for idx in range(tfields):
            self.req_cards("TBCOL" + str(idx + 1), None, _is_int, None, option, errs)
        return errs


class BinTableHDU(_TableBaseHDU):

    _extension = "BINTABLE"
    _ext_comment = "binary table extension"

    def __init__(
        self,
        data=None,
        header=None,
        name=None,
        uint=False,
        ver=None,
        character_as_bytes=False,
    ):
        if data is not None and data is not DELAYED:
            from astropy.table import Table

            if isinstance(data, Table):
                from astropy.io.fits.convenience import table_to_hdu

                hdu = table_to_hdu(data)
                if header is not None:
                    hdu.header.update(header)
                data = hdu.data
                header = hdu.header

        super().__init__(
            data,
            header,
            name=name,
            uint=uint,
            ver=ver,
            character_as_bytes=character_as_bytes,
        )

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()
        return card.keyword == "XTENSION" and xtension in (cls._extension, "A3DTABLE")

    def _calculate_datasum_with_heap(self):
        with _binary_table_byte_swap(self.data) as data:
            dout = data.view(type=np.ndarray, dtype=np.ubyte)
            csum = self._compute_checksum(dout)

            if data._get_raw_data() is None:
                for idx in range(data._nfields):
                    if isinstance(data.columns._recformats[idx], _FormatP):
                        for coldata in data.field(idx):
                            if not len(coldata):
                                continue

                            csum = self._compute_checksum(coldata, csum)
            else:
                csum = self._compute_checksum(data._get_heap_data(), csum)

            return csum

    def _calculate_datasum(self):
        if self._has_data:
            return self._calculate_datasum_with_heap()
        else:
            return super()._calculate_datasum()

    def _writedata_internal(self, fileobj):
        size = 0

        if self.data is None:
            return size

        with _binary_table_byte_swap(self.data) as data:
            if _has_unicode_fields(data):
                self._writedata_by_row(fileobj)
            else:
                fileobj.writearray(data)
                if data._gap > 0:
                    fileobj.write((data._gap * "\0").encode("ascii"))

            nbytes = data._gap

            if not self._manages_own_heap:
                for idx in range(data._nfields):
                    if not isinstance(data.columns._recformats[idx], _FormatP):
                        continue

                    field = self.data.field(idx)
                    for row in field:
                        if len(row) > 0:
                            nbytes += row.nbytes
                            fileobj.writearray(row)
            else:
                heap_data = data._get_heap_data()
                if len(heap_data) > 0:
                    nbytes += len(heap_data)
                    fileobj.writearray(heap_data)

            data._heapsize = nbytes - data._gap
            size += nbytes

        size += self.data.size * self.data._raw_itemsize

        return size

    def _writedata_by_row(self, fileobj):
        fields = [self.data.field(idx) for idx in range(len(self.data.columns))]

        for idx in range(len(self.data)):
            for field in fields:
                item = field[idx]
                field_width = None

                if field.dtype.kind == "U":
                    i = field.dtype.str.index(field.dtype.kind)
                    field_width = int(field.dtype.str[i + 1 :])
                    item = np.char.encode(item, "ascii")

                fileobj.writearray(item)
                if field_width is not None:
                    j = item.dtype.str.index(item.dtype.kind)
                    item_length = int(item.dtype.str[j + 1 :])
                    padding = "\x00" * (field_width - item_length)
                    fileobj.write(padding.encode("ascii"))

    _tdump_file_format = textwrap.dedent(
        """

        - **datafile:** Each line of the data file represents one row of table
          data.  The data is output one column at a time in column order.  If
          a column contains an array, each element of the column array in the
          current row is output before moving on to the next column.  Each row
          ends with a new line.

          Integer data is output right-justified in a 21-character field
          followed by a blank.  Floating point data is output right justified
          using 'g' format in a 21-character field with 15 digits of
          precision, followed by a blank.  String data that does not contain
          whitespace is output left-justified in a field whose width matches
          the width specified in the ``TFORM`` header parameter for the
          column, followed by a blank.  When the string data contains
          whitespace characters, the string is enclosed in quotation marks
          (``""``).  For the last data element in a row, the trailing blank in
          the field is replaced by a new line character.

          For column data containing variable length arrays ('P' format), the
          array data is preceded by the string ``'VLA_Length= '`` and the
          integer length of the array for that row, left-justified in a
          21-character field, followed by a blank.

          .. note::

              This format does *not* support variable length arrays using the
              ('Q' format) due to difficult to overcome ambiguities. What this
              means is that this file format cannot support VLA columns in
              tables stored in files that are over 2 GB in size.

          For column data representing a bit field ('X' format), each bit
          value in the field is output right-justified in a 21-character field
          as 1 (for true) or 0 (for false).

        - **cdfile:** Each line of the column definitions file provides the
          definitions for one column in the table.  The line is broken up into
          8, sixteen-character fields.  The first field provides the column
          name (``TTYPEn``).  The second field provides the column format
          (``TFORMn``).  The third field provides the display format
          (``TDISPn``).  The fourth field provides the physical units
          (``TUNITn``).  The fifth field provides the dimensions for a
          multidimensional array (``TDIMn``).  The sixth field provides the
          value that signifies an undefined value (``TNULLn``).  The seventh
          field provides the scale factor (``TSCALn``).  The eighth field
          provides the offset value (``TZEROn``).  A field value of ``""`` is
          used to represent the case where no value is provided.

        - **hfile:** Each line of the header parameters file provides the
          definition of a single HDU header card as represented by the card
          image.
      """
    )

    def dump(self, datafile=None, cdfile=None, hfile=None, overwrite=False):
        if isinstance(datafile, path_like):
            datafile = os.path.expanduser(datafile)
        if isinstance(cdfile, path_like):
            cdfile = os.path.expanduser(cdfile)
        if isinstance(hfile, path_like):
            hfile = os.path.expanduser(hfile)
        exist = []
        files = [datafile, cdfile, hfile]

        for f in files:
            if isinstance(f, path_like):
                if os.path.exists(f) and os.path.getsize(f) != 0:
                    if overwrite:
                        os.remove(f)
                    else:
                        exist.append(f)

        if exist:
            raise OSError(
                "  ".join([f"File '{f}' already exists." for f in exist])
                + "  If you mean to replace the file(s) then use the argument "
                "'overwrite=True'."
            )

        self._dump_data(datafile)

        if cdfile:
            self._dump_coldefs(cdfile)

        if hfile:
            self._header.tofile(hfile, sep="\n", endcard=False, padding=False)

    if isinstance(dump.__doc__, str):
        dump.__doc__ += _tdump_file_format.replace("\n", "\n        ")

    def load(cls, datafile, cdfile=None, hfile=None, replace=False, header=None):
        if header is None:
            header = Header()

        if hfile:
            if replace:
                header = Header.fromtextfile(hfile)
            else:
                header.extend(
                    Header.fromtextfile(hfile), update=True, update_first=True
                )

        coldefs = None
        if cdfile:
            coldefs = cls._load_coldefs(cdfile)

        data = cls._load_data(datafile, coldefs)
        if coldefs is None:
            coldefs = ColDefs(data)

        hdu = cls(data=data, header=header)
        hdu.columns = coldefs
        return hdu

    if isinstance(load.__doc__, str):
        load.__doc__ += _tdump_file_format.replace("\n", "\n        ")

    load = classmethod(load)

    def _dump_data(self, fileobj):
        if not fileobj and self._file:
            root = os.path.splitext(self._file.name)[0]
            fileobj = root + ".txt"

        close_file = False

        if isinstance(fileobj, str):
            fileobj = open(fileobj, "w")
            close_file = True

        linewriter = csv.writer(fileobj, dialect=FITSTableDumpDialect)

        def format_value(val, format):
            if format[0] == "S":
                itemsize = int(format[1:])
                return "{:{size}}".format(val, size=itemsize)
            elif format in np.typecodes["AllInteger"]:
                return f"{val:21d}"
            elif format in np.typecodes["Complex"]:
                return f"{val.real:21.15g}+{val.imag:.15g}j"
            elif format in np.typecodes["Float"]:
                return f"{val:#21.15g}"

        for row in self.data:
            line = []

            for column in self.columns:
                vla_format = None
                format = _convert_format(column.format)

                if isinstance(format, _FormatP):
                    line.append("VLA_Length=")
                    line.append(f"{len(row[column.name]):21d}")
                    _, dtype, option = _parse_tformat(column.format)
                    vla_format = FITS2NUMPY[option[0]][0]

                if vla_format:
                    for val in row[column.name].flat:
                        line.append(format_value(val, vla_format))
                else:
                    dtype = self.data.dtype.fields[column.name][0]
                    array_format = dtype.char
                    if array_format == "V":
                        array_format = dtype.base.char
                    if array_format == "S":
                        array_format += str(dtype.itemsize)

                    if dtype.char == "V":
                        for value in row[column.name].flat:
                            line.append(format_value(value, array_format))
                    else:
                        line.append(format_value(row[column.name], array_format))
            linewriter.writerow(line)
        if close_file:
            fileobj.close()

    def _dump_coldefs(self, fileobj):
        close_file = False

        if isinstance(fileobj, str):
            fileobj = open(fileobj, "w")
            close_file = True

        for column in self.columns:
            line = [column.name, column.format]
            attrs = ["disp", "unit", "dim", "null", "bscale", "bzero"]
            line += [
                "{!s:16s}".format(value if value else '""')
                for value in (getattr(column, attr) for attr in attrs)
            ]
            fileobj.write(" ".join(line))
            fileobj.write("\n")

        if close_file:
            fileobj.close()

    @classmethod
    def _load_data(cls, fileobj, coldefs=None):
        close_file = False

        if isinstance(fileobj, path_like):
            fileobj = os.path.expanduser(fileobj)
            fileobj = open(fileobj)
            close_file = True

        initialpos = fileobj.tell()
        linereader = csv.reader(fileobj, dialect=FITSTableDumpDialect)

        vla_lengths = []
        recformats = []
        names = []
        nrows = 0
        if coldefs is not None:
            recformats = coldefs._recformats
            names = coldefs.names

        def update_recformats(value, idx):
            fitsformat = _scalar_to_format(value)
            recformat = _convert_format(fitsformat)
            if idx >= len(recformats):
                recformats.append(recformat)
            else:
                if _cmp_recformats(recformats[idx], recformat) < 0:
                    recformats[idx] = recformat

        for row in linereader:
            nrows += 1
            if coldefs is not None:
                continue
            col = 0
            idx = 0
            while idx < len(row):
                if row[idx] == "VLA_Length=":
                    if col < len(vla_lengths):
                        vla_length = vla_lengths[col]
                    else:
                        vla_length = int(row[idx + 1])
                        vla_lengths.append(vla_length)
                    idx += 2
                    while vla_length:
                        update_recformats(row[idx], col)
                        vla_length -= 1
                        idx += 1
                    col += 1
                else:
                    if col >= len(vla_lengths):
                        vla_lengths.append(None)
                    update_recformats(row[idx], col)
                    col += 1
                    idx += 1

        for idx, length in enumerate(vla_lengths):
            if length is not None:
                recformats[idx] = str(length) + recformats[idx]

        dtype = np.rec.format_parser(recformats, names, None).dtype

        hdu = BinTableHDU.from_columns(
            np.recarray(shape=1, dtype=dtype), nrows=nrows, fill=True
        )

        data = hdu.data
        for idx, length in enumerate(vla_lengths):
            if length is not None:
                arr = data.columns._arrays[idx]
                dt = recformats[idx][len(str(length)) :]

                recformats[idx] = _FormatP(dt, max=length)
                data.columns._recformats[idx] = recformats[idx]
                name = data.columns.names[idx]
                data._cache_field(name, _makep(arr, arr, recformats[idx]))

        def format_value(col, val):
            if recformats[col] == FITS2NUMPY["L"]:
                return bool(int(val))
            elif recformats[col] == FITS2NUMPY["M"]:
                return complex(val)
            else:
                return val

        fileobj.seek(initialpos)
        linereader = csv.reader(fileobj, dialect=FITSTableDumpDialect)
        for row, line in enumerate(linereader):
            col = 0
            idx = 0
            while idx < len(line):
                if line[idx] == "VLA_Length=":
                    vla_len = vla_lengths[col]
                    idx += 2
                    slice_ = slice(idx, idx + vla_len)
                    data[row][col][:] = line[idx : idx + vla_len]
                    idx += vla_len
                elif dtype[col].shape:
                    array_size = int(np.multiply.reduce(dtype[col].shape))
                    slice_ = slice(idx, idx + array_size)
                    idx += array_size
                else:
                    slice_ = None

                if slice_ is None:
                    data[row][col] = format_value(col, line[idx])
                    idx += 1
                else:
                    data[row][col].flat[:] = [
                        format_value(col, val) for val in line[slice_]
                    ]

                col += 1

        if close_file:
            fileobj.close()

        return data

    @classmethod
    def _load_coldefs(cls, fileobj):
        close_file = False

        if isinstance(fileobj, path_like):
            fileobj = os.path.expanduser(fileobj)
            fileobj = open(fileobj)
            close_file = True

        columns = []

        for line in fileobj:
            words = line[:-1].split()
            kwargs = {}
            for key in ["name", "format", "disp", "unit", "dim"]:
                kwargs[key] = words.pop(0).replace('""', "")

            for key in ["null", "bscale", "bzero"]:
                word = words.pop(0).replace('""', "")
                if word:
                    word = _str_to_num(word)
                kwargs[key] = word
            columns.append(Column(**kwargs))

        if close_file:
            fileobj.close()

        return ColDefs(columns)


@contextlib.contextmanager
def _binary_table_byte_swap(data):
    orig_dtype = data.dtype

    names = []
    formats = []
    offsets = []

    to_swap = []

    if sys.byteorder == "little":
        swap_types = ("<", "=")
    else:
        swap_types = ("<",)

    for idx, name in enumerate(orig_dtype.names):
        field = _get_recarray_field(data, idx)

        field_dtype, field_offset = orig_dtype.fields[name]
        names.append(name)
        formats.append(field_dtype)
        offsets.append(field_offset)

        if isinstance(field, chararray.chararray):
            continue

        if field.itemsize > 1 and field_dtype.base.str[0] in swap_types:
            to_swap.append(field)
            formats[-1] = field_dtype.newbyteorder()

        recformat = data.columns._recformats[idx]
        if isinstance(recformat, _FormatP):
            coldata = data.field(idx)
            for c in coldata:
                if (
                    not isinstance(c, chararray.chararray)
                    and c.itemsize > 1
                    and c.dtype.str[0] in swap_types
                ):
                    to_swap.append(c)

    for arr in reversed(to_swap):
        arr.byteswap(True)

    data.dtype = np.dtype({"names": names, "formats": formats, "offsets": offsets})

    yield data

    for arr in to_swap:
        arr.byteswap(True)

    data.dtype = orig_dtype
