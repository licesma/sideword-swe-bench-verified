

import datetime
import numbers
import os
import sys
import warnings
from contextlib import suppress
from inspect import Parameter, signature

import numpy as np

from astropy.io.fits import conf
from astropy.io.fits.file import _File
from astropy.io.fits.header import Header, _BasicHeader, _DelayedHeader, _pad_length
from astropy.io.fits.util import (
    _extract_number,
    _free_space_check,
    _get_array_mmap,
    _is_int,
    _is_pseudo_integer,
    _pseudo_zero,
    decode_ascii,
    first,
    itersubclasses,
)
from astropy.io.fits.verify import _ErrList, _Verify
from astropy.utils import lazyproperty
from astropy.utils.exceptions import AstropyUserWarning

__all__ = [
    "DELAYED",
    "InvalidHDUException",
    "ExtensionHDU",
    "NonstandardExtHDU",
]


class _Delayed:
    pass


DELAYED = _Delayed()


BITPIX2DTYPE = {
    8: "uint8",
    16: "int16",
    32: "int32",
    64: "int64",
    -32: "float32",
    -64: "float64",
}
"""Maps FITS BITPIX values to Numpy dtype names."""

DTYPE2BITPIX = {
    "int8": 8,
    "uint8": 8,
    "int16": 16,
    "uint16": 16,
    "int32": 32,
    "uint32": 32,
    "int64": 64,
    "uint64": 64,
    "float32": -32,
    "float64": -64,
}
"""
Maps Numpy dtype names to FITS BITPIX values (this includes unsigned
integers, with the assumption that the pseudo-unsigned integer convention
will be used in this case.
"""


class InvalidHDUException(Exception):
    pass


def _hdu_class_from_header(cls, header):
    klass = cls
    if header:
        for c in reversed(list(itersubclasses(cls))):
            try:
                if not (
                    c.__module__.startswith("astropy.io.fits.")
                    or c in cls._hdu_registry
                ):
                    continue
                if c.match_header(header):
                    klass = c
                    break
            except NotImplementedError:
                continue
            except Exception as exc:
                warnings.warn(
                    "An exception occurred matching an HDU header to the "
                    "appropriate HDU type: {}".format(exc),
                    AstropyUserWarning,
                )
                warnings.warn(
                    "The HDU will be treated as corrupted.", AstropyUserWarning
                )
                klass = _CorruptedHDU
                del exc
                break

    return klass


class _BaseHDU:

    _hdu_registry = set()

    _standard = True

    _padding_byte = "\x00"

    _default_name = ""

    _header = _DelayedHeader()

    def __init__(self, data=None, header=None, *args, **kwargs):
        if header is None:
            header = Header()
        self._header = header
        self._header_str = None
        self._file = None
        self._buffer = None
        self._header_offset = None
        self._data_offset = None
        self._data_size = None

        self._data_replaced = False
        self._data_needs_rescale = False
        self._new = True
        self._output_checksum = False

        if "DATASUM" in self._header and "CHECKSUM" not in self._header:
            self._output_checksum = "datasum"
        elif "CHECKSUM" in self._header:
            self._output_checksum = True

    def __init_subclass__(cls, **kwargs):
        data_prop = cls.__dict__.get("data", None)
        if isinstance(data_prop, (lazyproperty, property)) and data_prop.fdel is None:
            def data(self):
                if self._file is not None and self._data_loaded:
                    has_getrefcount = hasattr(sys, "getrefcount")
                    if has_getrefcount:
                        data_refcount = sys.getrefcount(self.data)

                    del self.__dict__["data"]

                    if has_getrefcount and data_refcount == 2:
                        self._file._maybe_close_mmap()

            cls.data = data_prop.deleter(data)

        return super().__init_subclass__(**kwargs)

    @property
    def header(self):
        return self._header

    @header.setter
    def header(self, value):
        self._header = value

    @property
    def name(self):
        return str(self._header.get("EXTNAME", self._default_name))

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("'name' attribute must be a string")
        if not conf.extension_name_case_sensitive:
            value = value.upper()
        if "EXTNAME" in self._header:
            self._header["EXTNAME"] = value
        else:
            self._header["EXTNAME"] = (value, "extension name")

    @property
    def ver(self):
        return self._header.get("EXTVER", 1)

    @ver.setter
    def ver(self, value):
        if not _is_int(value):
            raise TypeError("'ver' attribute must be an integer")
        if "EXTVER" in self._header:
            self._header["EXTVER"] = value
        else:
            self._header["EXTVER"] = (value, "extension value")

    @property
    def level(self):
        return self._header.get("EXTLEVEL", 1)

    @level.setter
    def level(self, value):
        if not _is_int(value):
            raise TypeError("'level' attribute must be an integer")
        if "EXTLEVEL" in self._header:
            self._header["EXTLEVEL"] = value
        else:
            self._header["EXTLEVEL"] = (value, "extension level")

    @property
    def is_image(self):
        return self.name == "PRIMARY" or (
            "XTENSION" in self._header
            and (
                self._header["XTENSION"] == "IMAGE"
                or (
                    self._header["XTENSION"] == "BINTABLE"
                    and "ZIMAGE" in self._header
                    and self._header["ZIMAGE"] is True
                )
            )
        )

    @property
    def _data_loaded(self):
        return "data" in self.__dict__ and self.data is not DELAYED

    @property
    def _has_data(self):
        return self._data_loaded and self.data is not None

    @classmethod
    def register_hdu(cls, hducls):
        cls._hdu_registry.add(hducls)

    @classmethod
    def unregister_hdu(cls, hducls):
        if hducls in cls._hdu_registry:
            cls._hdu_registry.remove(hducls)

    @classmethod
    def match_header(cls, header):
        raise NotImplementedError

    @classmethod
    def fromstring(cls, data, checksum=False, ignore_missing_end=False, **kwargs):
        return cls._readfrom_internal(
            data, checksum=checksum, ignore_missing_end=ignore_missing_end, **kwargs
        )

    @classmethod
    def readfrom(cls, fileobj, checksum=False, ignore_missing_end=False, **kwargs):
        if not isinstance(fileobj, _File):
            fileobj = _File(fileobj)

        hdu = cls._readfrom_internal(
            fileobj, checksum=checksum, ignore_missing_end=ignore_missing_end, **kwargs
        )

        fileobj.seek(hdu._data_offset + hdu._data_size, os.SEEK_SET)
        return hdu

    def writeto(self, name, output_verify="exception", overwrite=False, checksum=False):
        from .hdulist import HDUList

        hdulist = HDUList([self])
        hdulist.writeto(name, output_verify, overwrite=overwrite, checksum=checksum)

    @classmethod
    def _from_data(cls, data, header, **kwargs):
        klass = _hdu_class_from_header(cls, header)
        return klass(data=data, header=header, **kwargs)

    @classmethod
    def _readfrom_internal(
        cls, data, header=None, checksum=False, ignore_missing_end=False, **kwargs
    ):
        hdu_buffer = None
        hdu_fileobj = None
        header_offset = 0

        if isinstance(data, _File):
            if header is None:
                header_offset = data.tell()
                try:
                    header_str, header = _BasicHeader.fromfile(data)
                except Exception:
                    data.seek(header_offset)
                    header = Header.fromfile(data, endcard=not ignore_missing_end)
            hdu_fileobj = data
            data_offset = data.tell()
        else:
            try:
                np.ndarray((), dtype="ubyte", buffer=data)
            except TypeError:
                raise TypeError(
                    f"The provided object {data!r} does not contain an underlying "
                    "memory buffer.  fromstring() requires an object that "
                    "supports the buffer interface such as bytes, buffer, "
                    "memoryview, ndarray, etc.  This restriction is to ensure "
                    "that efficient access to the array/table data is possible."
                )

            if header is None:

                def block_iter(nbytes):
                    idx = 0
                    while idx < len(data):
                        yield data[idx : idx + nbytes]
                        idx += nbytes

                header_str, header = Header._from_blocks(
                    block_iter, True, "", not ignore_missing_end, True
                )

                if len(data) > len(header_str):
                    hdu_buffer = data
            elif data:
                hdu_buffer = data

            header_offset = 0
            data_offset = len(header_str)

        cls = _hdu_class_from_header(cls, header)
        sig = signature(cls.__init__)
        new_kwargs = kwargs.copy()
        if Parameter.VAR_KEYWORD not in (x.kind for x in sig.parameters.values()):
            for key in kwargs:
                if key not in sig.parameters:
                    del new_kwargs[key]

        try:
            hdu = cls(data=DELAYED, header=header, **new_kwargs)
        except TypeError:
            if isinstance(header, _BasicHeader):
                header = Header.fromstring(header_str)
                hdu = cls(data=DELAYED, header=header, **new_kwargs)
            else:
                raise

        hdu._file = hdu_fileobj
        hdu._buffer = hdu_buffer

        hdu._header_offset = header_offset
        hdu._data_offset = data_offset

        size = hdu.size
        hdu._data_size = size + _pad_length(size)

        if isinstance(hdu._header, _BasicHeader):
            del hdu._header
            hdu._header_str = header_str

        if checksum and checksum != "remove" and isinstance(hdu, _ValidHDU):
            hdu._verify_checksum_datasum()

        return hdu

    def _get_raw_data(self, shape, code, offset):
        if isinstance(shape, numbers.Integral):
            shape = (shape,)

        if self._buffer:
            return np.ndarray(shape, dtype=code, buffer=self._buffer, offset=offset)
        elif self._file:
            return self._file.readarray(offset=offset, dtype=code, shape=shape)
        else:
            return None

    def _prewriteto(self, checksum=False, inplace=False):
        self._update_pseudo_int_scale_keywords()

        self._update_checksum(checksum)

    def _update_pseudo_int_scale_keywords(self):
        if self._has_data and self._standard and _is_pseudo_integer(self.data.dtype):
            if "TFIELDS" in self._header:
                self._header.set("BSCALE", 1, after="TFIELDS")
            elif "GCOUNT" in self._header:
                self._header.set("BSCALE", 1, after="GCOUNT")
            else:
                self._header.set("BSCALE", 1)
            self._header.set("BZERO", _pseudo_zero(self.data.dtype), after="BSCALE")

    def _update_checksum(
        self, checksum, checksum_keyword="CHECKSUM", datasum_keyword="DATASUM"
    ):
        modified = self._header._modified or self._data_loaded

        if checksum == "remove":
            if checksum_keyword in self._header:
                del self._header[checksum_keyword]

            if datasum_keyword in self._header:
                del self._header[datasum_keyword]
        elif (
            modified
            or self._new
            or (
                checksum
                and (
                    "CHECKSUM" not in self._header
                    or "DATASUM" not in self._header
                    or not self._checksum_valid
                    or not self._datasum_valid
                )
            )
        ):
            if checksum == "datasum":
                self.add_datasum(datasum_keyword=datasum_keyword)
            elif checksum:
                self.add_checksum(
                    checksum_keyword=checksum_keyword, datasum_keyword=datasum_keyword
                )

    def _postwriteto(self):
        if self._has_data and self._standard and _is_pseudo_integer(self.data.dtype):
            for keyword in ("BSCALE", "BZERO"):
                with suppress(KeyError):
                    del self._header[keyword]

    def _writeheader(self, fileobj):
        offset = 0
        with suppress(AttributeError, OSError):
            offset = fileobj.tell()

        self._header.tofile(fileobj)

        try:
            size = fileobj.tell() - offset
        except (AttributeError, OSError):
            size = len(str(self._header))

        return offset, size

    def _writedata(self, fileobj):
        size = 0
        fileobj.flush()
        try:
            offset = fileobj.tell()
        except (AttributeError, OSError):
            offset = 0

        if self._data_loaded or self._data_needs_rescale:
            if self.data is not None:
                size += self._writedata_internal(fileobj)
            if size > 0 and _pad_length(size) > 0:
                padding = _pad_length(size) * self._padding_byte
                fileobj.write(padding.encode("ascii"))
                size += len(padding)
        else:
            size += self._writedata_direct_copy(fileobj)

        fileobj.flush()

        return offset, size

    def _writedata_internal(self, fileobj):
        fileobj.writearray(self.data)
        return self.data.size * self.data.itemsize

    def _writedata_direct_copy(self, fileobj):
        raw = self._get_raw_data(self._data_size, "ubyte", self._data_offset)
        if raw is not None:
            fileobj.writearray(raw)
            return raw.nbytes
        else:
            return 0

    def _writeto(self, fileobj, inplace=False, copy=False):
        try:
            dirname = os.path.dirname(fileobj._file.name)
        except (AttributeError, TypeError):
            dirname = None

        with _free_space_check(self, dirname):
            self._writeto_internal(fileobj, inplace, copy)

    def _writeto_internal(self, fileobj, inplace, copy):
        if not inplace or self._new:
            header_offset, _ = self._writeheader(fileobj)
            data_offset, data_size = self._writedata(fileobj)

            if self._new:
                self._header_offset = header_offset
                self._data_offset = data_offset
                self._data_size = data_size
            return

        hdrloc = self._header_offset
        hdrsize = self._data_offset - self._header_offset
        datloc = self._data_offset
        datsize = self._data_size

        if self._header._modified:
            self._file.seek(hdrloc)
            hdrloc, hdrsize = self._writeheader(fileobj)

            datloc = hdrloc + hdrsize
        elif copy:
            self._file.seek(hdrloc)
            hdrloc = fileobj.tell()
            fileobj.write(self._file.read(hdrsize))
            datloc = fileobj.tell()

        if self._data_loaded:
            if self.data is not None:
                if copy or self._data_replaced:
                    array_mmap = None
                else:
                    array_mmap = _get_array_mmap(self.data)

                if array_mmap is not None:
                    array_mmap.flush()
                else:
                    self._file.seek(self._data_offset)
                    datloc, datsize = self._writedata(fileobj)
        elif copy:
            datsize = self._writedata_direct_copy(fileobj)

        self._header_offset = hdrloc
        self._data_offset = datloc
        self._data_size = datsize
        self._data_replaced = False

    def _close(self, closed=True):
        if closed and self._data_loaded and _get_array_mmap(self.data) is not None:
            del self.data


_AllHDU = _BaseHDU

register_hdu = _BaseHDU.register_hdu
unregister_hdu = _BaseHDU.unregister_hdu


class _CorruptedHDU(_BaseHDU):

    @property
    def size(self):
        if self._buffer is not None:
            return len(self._buffer) - self._data_offset

        return self._file.size - self._data_offset

    def _summary(self):
        return (self.name, self.ver, "CorruptedHDU")

    def verify(self):
        pass


class _NonstandardHDU(_BaseHDU, _Verify):

    _standard = False

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]

        if card.keyword == "SIMPLE":
            if "GROUPS" not in header and card.value is False:
                return True
            else:
                raise InvalidHDUException
        else:
            return False

    @property
    def size(self):
        if self._buffer is not None:
            return len(self._buffer) - self._data_offset

        return self._file.size - self._data_offset

    def _writedata(self, fileobj):
        offset = 0
        size = 0

        fileobj.flush()
        try:
            offset = fileobj.tell()
        except OSError:
            offset = 0

        if self.data is not None:
            fileobj.write(self.data)
            fileobj.flush()
            size = len(self.data)

        return offset, size

    def _summary(self):
        return (self.name, self.ver, "NonstandardHDU", len(self._header))

    @lazyproperty
    def data(self):
        return self._get_raw_data(self.size, "ubyte", self._data_offset)

    def _verify(self, option="warn"):
        errs = _ErrList([], unit="Card")

        for card in self._header.cards:
            errs.append(card._verify(option))

        return errs


class _ValidHDU(_BaseHDU, _Verify):

    def __init__(self, data=None, header=None, name=None, ver=None, **kwargs):
        super().__init__(data=data, header=header)

        if header is not None and not isinstance(header, (Header, _BasicHeader)):
            raise ValueError("header must be a Header object")

        self._checksum = None
        self._checksum_valid = None
        self._datasum = None
        self._datasum_valid = None

        if name is not None:
            self.name = name
        if ver is not None:
            self.ver = ver

    @classmethod
    def match_header(cls, header):
        return first(header.keys()) not in ("SIMPLE", "XTENSION")

    @property
    def size(self):
        return self._header.data_size

    def filebytes(self):
        f = _File()
        return self._writeheader(f)[1] + self._writedata(f)[1]

    def fileinfo(self):
        if hasattr(self, "_file") and self._file:
            return {
                "file": self._file,
                "filemode": self._file.mode,
                "hdrLoc": self._header_offset,
                "datLoc": self._data_offset,
                "datSpan": self._data_size,
            }
        else:
            return None

    def copy(self):
        if self.data is not None:
            data = self.data.copy()
        else:
            data = None
        return self.__class__(data=data, header=self._header.copy())

    def _verify(self, option="warn"):
        errs = _ErrList([], unit="Card")

        is_valid = BITPIX2DTYPE.__contains__

        if isinstance(self, ExtensionHDU):
            firstkey = "XTENSION"
            firstval = self._extension
        else:
            firstkey = "SIMPLE"
            firstval = True

        self.req_cards(firstkey, 0, None, firstval, option, errs)
        self.req_cards(
            "BITPIX", 1, lambda v: (_is_int(v) and is_valid(v)), 8, option, errs
        )
        self.req_cards(
            "NAXIS", 2, lambda v: (_is_int(v) and 0 <= v <= 999), 0, option, errs
        )

        naxis = self._header.get("NAXIS", 0)
        if naxis < 1000:
            for ax in range(3, naxis + 3):
                key = "NAXIS" + str(ax - 2)
                self.req_cards(
                    key,
                    ax,
                    lambda v: (_is_int(v) and v >= 0),
                    _extract_number(self._header[key], default=1),
                    option,
                    errs,
                )

            for keyword in self._header:
                if keyword.startswith("NAXIS") and len(keyword) > 5:
                    try:
                        number = int(keyword[5:])
                        if number <= 0 or number > naxis:
                            raise ValueError
                    except ValueError:
                        err_text = (
                            "NAXISj keyword out of range ('{}' when "
                            "NAXIS == {})".format(keyword, naxis)
                        )

                        def fix(self=self, keyword=keyword):
                            del self._header[keyword]

                        errs.append(
                            self.run_option(
                                option=option,
                                err_text=err_text,
                                fix=fix,
                                fix_text="Deleted.",
                            )
                        )

        if "EXTNAME" in self._header:
            if not isinstance(self._header["EXTNAME"], str):
                err_text = "The EXTNAME keyword must have a string value."
                fix_text = "Converted the EXTNAME keyword to a string value."

                def fix(header=self._header):
                    header["EXTNAME"] = str(header["EXTNAME"])

                errs.append(
                    self.run_option(
                        option, err_text=err_text, fix_text=fix_text, fix=fix
                    )
                )

        for card in self._header.cards:
            errs.append(card._verify(option))

        return errs

    def req_cards(self, keyword, pos, test, fix_value, option, errlist):
        errs = errlist
        fix = None

        try:
            index = self._header.index(keyword)
        except ValueError:
            index = None

        fixable = fix_value is not None

        insert_pos = len(self._header) + 1

        if _is_int(pos):
            insert_pos = pos
            pos = lambda x: x == insert_pos

        if index is None:
            err_text = f"'{keyword}' card does not exist."
            fix_text = f"Fixed by inserting a new '{keyword}' card."
            if fixable:
                card = (keyword, fix_value)

                def fix(self=self, insert_pos=insert_pos, card=card):
                    self._header.insert(insert_pos, card)

            errs.append(
                self.run_option(
                    option,
                    err_text=err_text,
                    fix_text=fix_text,
                    fix=fix,
                    fixable=fixable,
                )
            )
        else:
            if pos is not None:
                if not pos(index):
                    err_text = f"'{keyword}' card at the wrong place (card {index})."
                    fix_text = (
                        f"Fixed by moving it to the right place (card {insert_pos})."
                    )

                    def fix(self=self, index=index, insert_pos=insert_pos):
                        card = self._header.cards[index]
                        del self._header[index]
                        self._header.insert(insert_pos, card)

                    errs.append(
                        self.run_option(
                            option, err_text=err_text, fix_text=fix_text, fix=fix
                        )
                    )

            if test:
                val = self._header[keyword]
                if not test(val):
                    err_text = f"'{keyword}' card has invalid value '{val}'."
                    fix_text = f"Fixed by setting a new value '{fix_value}'."

                    if fixable:

                        def fix(self=self, keyword=keyword, val=fix_value):
                            self._header[keyword] = fix_value

                    errs.append(
                        self.run_option(
                            option,
                            err_text=err_text,
                            fix_text=fix_text,
                            fix=fix,
                            fixable=fixable,
                        )
                    )

        return errs

    def add_datasum(self, when=None, datasum_keyword="DATASUM"):
        cs = self._calculate_datasum()

        if when is None:
            when = f"data unit checksum updated {self._get_timestamp()}"

        self._header[datasum_keyword] = (str(cs), when)
        return cs

    def add_checksum(
        self,
        when=None,
        override_datasum=False,
        checksum_keyword="CHECKSUM",
        datasum_keyword="DATASUM",
    ):
        if not override_datasum:
            data_cs = self.add_datasum(when, datasum_keyword=datasum_keyword)
        else:
            data_cs = self._calculate_datasum()

        if when is None:
            when = f"HDU checksum updated {self._get_timestamp()}"

        if datasum_keyword in self._header:
            self._header.set(checksum_keyword, "0" * 16, when, before=datasum_keyword)
        else:
            self._header.set(checksum_keyword, "0" * 16, when)

        csum = self._calculate_checksum(data_cs, checksum_keyword=checksum_keyword)
        self._header[checksum_keyword] = csum

    def verify_datasum(self):
        if "DATASUM" in self._header:
            datasum = self._calculate_datasum()
            if datasum == int(self._header["DATASUM"]):
                return 1
            else:
                return 0
        else:
            return 2

    def verify_checksum(self):
        if "CHECKSUM" in self._header:
            if "DATASUM" in self._header:
                datasum = self._calculate_datasum()
            else:
                datasum = 0
            checksum = self._calculate_checksum(datasum)
            if checksum == self._header["CHECKSUM"]:
                return 1
            else:
                return 0
        else:
            return 2

    def _verify_checksum_datasum(self):
        if "CHECKSUM" in self._header:
            self._checksum = self._header["CHECKSUM"]
            self._checksum_valid = self.verify_checksum()
            if not self._checksum_valid:
                warnings.warn(
                    f"Checksum verification failed for HDU {self.name, self.ver}.\n",
                    AstropyUserWarning,
                )

        if "DATASUM" in self._header:
            self._datasum = self._header["DATASUM"]
            self._datasum_valid = self.verify_datasum()
            if not self._datasum_valid:
                warnings.warn(
                    f"Datasum verification failed for HDU {self.name, self.ver}.\n",
                    AstropyUserWarning,
                )

    def _get_timestamp(self):
        return datetime.datetime.now().isoformat()[:19]

    def _calculate_datasum(self):
        if not self._data_loaded:
            if self.size > 0:
                raw_data = self._get_raw_data(
                    self._data_size, "ubyte", self._data_offset
                )
                return self._compute_checksum(raw_data)
            else:
                return 0
        elif self.data is not None:
            return self._compute_checksum(self.data.view("ubyte"))
        else:
            return 0

    def _calculate_checksum(self, datasum, checksum_keyword="CHECKSUM"):
        old_checksum = self._header[checksum_keyword]
        self._header[checksum_keyword] = "0" * 16

        s = self._header.tostring().encode("utf8")

        cs = self._compute_checksum(np.frombuffer(s, dtype="ubyte"), datasum)

        s = self._char_encode(~cs)

        self._header[checksum_keyword] = old_checksum

        return s

    def _compute_checksum(self, data, sum32=0):
        blocklen = 2880
        sum32 = np.uint32(sum32)
        for i in range(0, len(data), blocklen):
            length = min(blocklen, len(data) - i)
            sum32 = self._compute_hdu_checksum(data[i : i + length], sum32)
        return sum32

    def _compute_hdu_checksum(self, data, sum32=0):
        u8 = np.uint32(8)
        u16 = np.uint32(16)
        uFFFF = np.uint32(0xFFFF)

        if data.nbytes % 2:
            last = data[-1]
            data = data[:-1]
        else:
            last = np.uint32(0)

        data = data.view(">u2")

        hi = sum32 >> u16
        lo = sum32 & uFFFF
        hi += np.add.reduce(data[0::2], dtype=np.uint64)
        lo += np.add.reduce(data[1::2], dtype=np.uint64)

        if (data.nbytes // 2) % 2:
            lo += last << u8
        else:
            hi += last << u8

        hicarry = hi >> u16
        locarry = lo >> u16

        while hicarry or locarry:
            hi = (hi & uFFFF) + locarry
            lo = (lo & uFFFF) + hicarry
            hicarry = hi >> u16
            locarry = lo >> u16

        return (hi << u16) + lo

    _MASK = [0xFF000000, 0x00FF0000, 0x0000FF00, 0x000000FF]

    _EXCLUDE = [0x3A, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F, 0x40,
                0x5B, 0x5C, 0x5D, 0x5E, 0x5F, 0x60]  # fmt: skip

    def _encode_byte(self, byte):
        quotient = byte // 4 + ord("0")
        remainder = byte % 4

        ch = np.array(
            [(quotient + remainder), quotient, quotient, quotient], dtype="int32"
        )

        check = True
        while check:
            check = False
            for x in self._EXCLUDE:
                for j in [0, 2]:
                    if ch[j] == x or ch[j + 1] == x:
                        ch[j] += 1
                        ch[j + 1] -= 1
                        check = True
        return ch

    def _char_encode(self, value):
        value = np.uint32(value)

        asc = np.zeros((16,), dtype="byte")
        ascii = np.zeros((16,), dtype="byte")

        for i in range(4):
            byte = (value & self._MASK[i]) >> ((3 - i) * 8)
            ch = self._encode_byte(byte)
            for j in range(4):
                asc[4 * j + i] = ch[j]

        for i in range(16):
            ascii[i] = asc[(i + 15) % 16]

        return decode_ascii(ascii.tobytes())


class ExtensionHDU(_ValidHDU):

    _extension = ""

    @classmethod
    def match_header(cls, header):
        raise NotImplementedError

    def writeto(self, name, output_verify="exception", overwrite=False, checksum=False):
        from .hdulist import HDUList
        from .image import PrimaryHDU

        hdulist = HDUList([PrimaryHDU(), self])
        hdulist.writeto(name, output_verify, overwrite=overwrite, checksum=checksum)

    def _verify(self, option="warn"):
        errs = super()._verify(option=option)

        naxis = self._header.get("NAXIS", 0)
        self.req_cards(
            "PCOUNT", naxis + 3, lambda v: (_is_int(v) and v >= 0), 0, option, errs
        )
        self.req_cards(
            "GCOUNT", naxis + 4, lambda v: (_is_int(v) and v == 1), 1, option, errs
        )

        return errs


_ExtensionHDU = ExtensionHDU


class NonstandardExtHDU(ExtensionHDU):

    _standard = False

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()
        standard_xtensions = ("IMAGE", "TABLE", "BINTABLE", "A3DTABLE")
        return card.keyword == "XTENSION" and xtension not in standard_xtensions

    def _summary(self):
        axes = tuple(self.data.shape)
        return (self.name, self.ver, "NonstandardExtHDU", len(self._header), axes)

    @lazyproperty
    def data(self):
        return self._get_raw_data(self.size, "ubyte", self._data_offset)


_NonstandardExtHDU = NonstandardExtHDU
