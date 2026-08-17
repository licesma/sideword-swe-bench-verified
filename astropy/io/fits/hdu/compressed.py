
import ctypes
import gc
import itertools
import math
import re
import time
import warnings
from contextlib import suppress

import numpy as np

from astropy.io.fits import conf
from astropy.io.fits._tiled_compression import compress_hdu, decompress_hdu_section
from astropy.io.fits._tiled_compression.utils import _data_shape, _n_tiles, _tile_shape
from astropy.io.fits.card import Card
from astropy.io.fits.column import KEYWORD_NAMES as TABLE_KEYWORD_NAMES
from astropy.io.fits.column import TDEF_RE, ColDefs, Column
from astropy.io.fits.fitsrec import FITS_rec
from astropy.io.fits.header import Header
from astropy.io.fits.util import (
    _get_array_mmap,
    _is_int,
    _is_pseudo_integer,
    _pseudo_zero,
)
from astropy.utils import lazyproperty
from astropy.utils.decorators import deprecated_renamed_argument
from astropy.utils.exceptions import AstropyDeprecationWarning, AstropyUserWarning
from astropy.utils.shapes import simplify_basic_index

from .base import BITPIX2DTYPE, DELAYED, DTYPE2BITPIX, ExtensionHDU
from .image import ImageHDU
from .table import BinTableHDU

COMPRESSION_ENABLED = True

NO_DITHER = -1
SUBTRACTIVE_DITHER_1 = 1
SUBTRACTIVE_DITHER_2 = 2
QUANTIZE_METHOD_NAMES = {
    NO_DITHER: "NO_DITHER",
    SUBTRACTIVE_DITHER_1: "SUBTRACTIVE_DITHER_1",
    SUBTRACTIVE_DITHER_2: "SUBTRACTIVE_DITHER_2",
}
DITHER_SEED_CLOCK = 0
DITHER_SEED_CHECKSUM = -1

COMPRESSION_TYPES = (
    "NOCOMPRESS",
    "RICE_1",
    "GZIP_1",
    "GZIP_2",
    "PLIO_1",
    "HCOMPRESS_1",
)

DEFAULT_COMPRESSION_TYPE = "RICE_1"
DEFAULT_QUANTIZE_LEVEL = 16.0
DEFAULT_QUANTIZE_METHOD = NO_DITHER
DEFAULT_DITHER_SEED = DITHER_SEED_CLOCK
DEFAULT_HCOMP_SCALE = 0
DEFAULT_HCOMP_SMOOTH = 0
DEFAULT_BLOCK_SIZE = 32
DEFAULT_BYTE_PIX = 4

CMTYPE_ALIASES = {"RICE_ONE": "RICE_1"}

COMPRESSION_KEYWORDS = {
    "ZIMAGE",
    "ZCMPTYPE",
    "ZBITPIX",
    "ZNAXIS",
    "ZMASKCMP",
    "ZSIMPLE",
    "ZTENSION",
    "ZEXTEND",
}


class CompImageHeader(Header):


    _keyword_remaps = {
        "SIMPLE": "ZSIMPLE",
        "XTENSION": "ZTENSION",
        "BITPIX": "ZBITPIX",
        "NAXIS": "ZNAXIS",
        "EXTEND": "ZEXTEND",
        "BLOCKED": "ZBLOCKED",
        "PCOUNT": "ZPCOUNT",
        "GCOUNT": "ZGCOUNT",
        "CHECKSUM": "ZHECKSUM",
        "DATASUM": "ZDATASUM",
    }

    _zdef_re = re.compile(r"(?P<label>^[Zz][a-zA-Z]*)(?P<num>[1-9][0-9 ]*$)?")
    _compression_keywords = set(_keyword_remaps.values()).union(
        ["ZIMAGE", "ZCMPTYPE", "ZMASKCMP", "ZQUANTIZ", "ZDITHER0"]
    )
    _indexed_compression_keywords = {"ZNAXIS", "ZTILE", "ZNAME", "ZVAL"}

    def __new__(cls, table_header, image_header=None):
        if image_header is None:
            return Header(table_header)
        else:
            return super().__new__(cls)

    def __init__(self, table_header, image_header):
        self._cards = image_header._cards
        self._keyword_indices = image_header._keyword_indices
        self._rvkc_indices = image_header._rvkc_indices
        self._modified = image_header._modified
        self._table_header = table_header


    def __setitem__(self, key, value):
        if self._set_slice(key, value, self):
            return

        if isinstance(key, int):
            keyword, index = self._keyword_from_index(key)
        elif isinstance(key, tuple):
            keyword, index = key
        else:
            keyword, index = key, None

        if self._is_reserved_keyword(keyword):
            return

        super().__setitem__(key, value)

        if index is not None:
            remapped_keyword = self._remap_keyword(keyword)
            self._table_header[remapped_keyword, index] = value

    def __delitem__(self, key):
        if isinstance(key, slice) or self._haswildcard(key):
            return super().__delitem__(key)

        if isinstance(key, int):
            keyword, index = self._keyword_from_index(key)
        elif isinstance(key, tuple):
            keyword, index = key
        else:
            keyword, index = key, None

        if key not in self:
            raise KeyError(f"Keyword {key!r} not found.")

        super().__delitem__(key)

        remapped_keyword = self._remap_keyword(keyword)

        if remapped_keyword in self._table_header:
            if index is not None:
                del self._table_header[(remapped_keyword, index)]
            else:
                del self._table_header[remapped_keyword]

    def append(self, card=None, useblanks=True, bottom=False, end=False):
        if isinstance(card, str):
            card = Card(card)
        elif isinstance(card, tuple):
            card = Card(*card)
        elif card is None:
            card = Card()
        elif not isinstance(card, Card):
            raise ValueError(
                "The value appended to a Header must be either a keyword or "
                "(keyword, value, [comment]) tuple; got: {!r}".format(card)
            )

        if self._is_reserved_keyword(card.keyword):
            return

        super().append(card=card, useblanks=useblanks, bottom=bottom, end=end)

        remapped_keyword = self._remap_keyword(card.keyword)

        if str(card).startswith("HIERARCH ") and not remapped_keyword.startswith(
            "HIERARCH "
        ):
            remapped_keyword = "HIERARCH " + remapped_keyword

        card = Card(remapped_keyword, card.value, card.comment)

        self._table_header.append(card=card, useblanks=False, bottom=bottom, end=end)

    def insert(self, key, card, useblanks=True, after=False):
        if isinstance(key, int):
            if after:
                if key == -1:
                    key = len(self._cards)
                else:
                    key += 1

            if key >= len(self._cards):
                self.append(card, end=True)
                return

        if isinstance(card, str):
            card = Card(card)
        elif isinstance(card, tuple):
            card = Card(*card)
        elif not isinstance(card, Card):
            raise ValueError(
                "The value inserted into a Header must be either a keyword or "
                "(keyword, value, [comment]) tuple; got: {!r}".format(card)
            )

        if self._is_reserved_keyword(card.keyword):
            return

        remapped_index = self._remap_index(key)
        remapped_keyword = self._remap_keyword(card.keyword)

        super().insert(key, card, useblanks=useblanks, after=after)

        card = Card(remapped_keyword, card.value, card.comment)

        self._table_header.insert(remapped_index, card, useblanks=False, after=after)

    def _update(self, card):
        keyword = card[0]

        if self._is_reserved_keyword(keyword):
            return

        super()._update(card)

        if keyword in Card._commentary_keywords:
            return

        remapped_keyword = self._remap_keyword(keyword)
        self._table_header._update((remapped_keyword,) + card[1:])

    def _relativeinsert(self, card, before=None, after=None, replace=False):
        keyword = card[0]

        if self._is_reserved_keyword(keyword):
            return

        if before is None:
            if isinstance(after, int):
                remapped_after = self._remap_index(after)
            else:
                remapped_after = self._remap_keyword(after)
            remapped_before = None
        else:
            if isinstance(before, int):
                remapped_before = self._remap_index(before)
            else:
                remapped_before = self._remap_keyword(before)
            remapped_after = None

        super()._relativeinsert(card, before=before, after=after, replace=replace)

        remapped_keyword = self._remap_keyword(keyword)

        card = Card(remapped_keyword, card[1], card[2])
        self._table_header._relativeinsert(
            card, before=remapped_before, after=remapped_after, replace=replace
        )

    @classmethod
    def _is_reserved_keyword(cls, keyword, warn=True):
        msg = (
            "Keyword {!r} is reserved for use by the FITS Tiled Image "
            "Convention and will not be stored in the header for the "
            "image being compressed.".format(keyword)
        )

        if keyword == "TFIELDS":
            if warn:
                warnings.warn(msg)
            return True

        m = TDEF_RE.match(keyword)

        if m and m.group("label").upper() in TABLE_KEYWORD_NAMES:
            if warn:
                warnings.warn(msg)
            return True

        m = cls._zdef_re.match(keyword)

        if m:
            label = m.group("label").upper()
            num = m.group("num")
            if num is not None and label in cls._indexed_compression_keywords:
                if warn:
                    warnings.warn(msg)
                return True
            elif label in cls._compression_keywords:
                if warn:
                    warnings.warn(msg)
                return True

        return False

    @classmethod
    def _remap_keyword(cls, keyword):

        is_naxisn = False
        if keyword[:5] == "NAXIS":
            with suppress(ValueError):
                index = int(keyword[5:])
                is_naxisn = index > 0

        if is_naxisn:
            return f"ZNAXIS{index}"

        return cls._keyword_remaps.get(keyword, keyword)

    def _remap_index(self, idx):
        if not isinstance(idx, int):
            idx = self._cardindex(idx)

        keyword, repeat = self._keyword_from_index(idx)
        remapped_insert_keyword = self._remap_keyword(keyword)

        with suppress(IndexError, KeyError):
            idx = self._table_header._cardindex((remapped_insert_keyword, repeat))

        return idx

    def clear(self):
        self._table_header.clear()
        super().clear()


class CompImageHDU(BinTableHDU):

    _manages_own_heap = True
    """
    The calls to CFITSIO lay out the heap data in memory, and we write it out
    the same way CFITSIO organizes it.  In principle this would break if a user
    manually changes the underlying compressed data by hand, but there is no
    reason they would want to do that (and if they do that's their
    responsibility).
    """

    _load_variable_length_data = False
    """
    We don't want to always load all the tiles so by setting this option
    we can then access the tiles as needed.
    """

    _default_name = "COMPRESSED_IMAGE"

    @deprecated_renamed_argument(
        "tile_size",
        None,
        since="5.3",
        message="The tile_size argument has been deprecated. Use tile_shape "
        "instead, but note that this should be given in the reverse "
        "order to tile_size (tile_shape should be in Numpy C order).",
    )
    def __init__(
        self,
        data=None,
        header=None,
        name=None,
        compression_type=DEFAULT_COMPRESSION_TYPE,
        tile_shape=None,
        hcomp_scale=DEFAULT_HCOMP_SCALE,
        hcomp_smooth=DEFAULT_HCOMP_SMOOTH,
        quantize_level=DEFAULT_QUANTIZE_LEVEL,
        quantize_method=DEFAULT_QUANTIZE_METHOD,
        dither_seed=DEFAULT_DITHER_SEED,
        do_not_scale_image_data=False,
        uint=False,
        scale_back=False,
        tile_size=None,
    ):
        compression_type = CMTYPE_ALIASES.get(compression_type, compression_type)

        if tile_shape is None and tile_size is not None:
            tile_shape = tuple(tile_size[::-1])
        elif tile_shape is not None and tile_size is not None:
            raise ValueError(
                "Cannot specify both tile_size and tile_shape. "
                "Note that tile_size is deprecated and tile_shape "
                "alone should be used."
            )

        if data is DELAYED:
            super().__init__(data=data, header=header)
        else:
            super().__init__(data=None, header=header)

            self.data = data

            self._update_header_data(
                header,
                name,
                compression_type=compression_type,
                tile_shape=tile_shape,
                hcomp_scale=hcomp_scale,
                hcomp_smooth=hcomp_smooth,
                quantize_level=quantize_level,
                quantize_method=quantize_method,
                dither_seed=dither_seed,
            )

        self._do_not_scale_image_data = do_not_scale_image_data
        self._uint = uint
        self._scale_back = scale_back

        self._axes = [
            self._header.get("ZNAXIS" + str(axis + 1), 0)
            for axis in range(self._header.get("ZNAXIS", 0))
        ]

        if do_not_scale_image_data:
            self._bzero = 0
            self._bscale = 1
        else:
            self._bzero = self._header.get("BZERO", 0)
            self._bscale = self._header.get("BSCALE", 1)
        self._bitpix = self._header["ZBITPIX"]

        self._orig_bzero = self._bzero
        self._orig_bscale = self._bscale
        self._orig_bitpix = self._bitpix

    def _remove_unnecessary_default_extnames(self, header):
        if "EXTNAME" in header:
            indices = header._keyword_indices["EXTNAME"]
            n_extname = len(indices)
            if n_extname > 1:
                extnames_to_remove = [
                    index for index in indices if header[index] == self._default_name
                ]
                if len(extnames_to_remove) == n_extname:
                    extnames_to_remove.pop(0)
                for index in reversed(sorted(extnames_to_remove)):
                    del header[index]

    @property
    def name(self):
        return str(self.header.get("EXTNAME", self._default_name))

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("'name' attribute must be a string")
        if not conf.extension_name_case_sensitive:
            value = value.upper()
        if "EXTNAME" in self.header:
            self.header["EXTNAME"] = value
        else:
            self.header["EXTNAME"] = (value, "extension name")

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        if card.keyword != "XTENSION":
            return False

        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()

        if xtension not in ("BINTABLE", "A3DTABLE"):
            return False

        if "ZIMAGE" not in header or not header["ZIMAGE"]:
            return False

        return COMPRESSION_ENABLED

    def _update_header_data(
        self,
        image_header,
        name=None,
        compression_type=None,
        tile_shape=None,
        hcomp_scale=None,
        hcomp_smooth=None,
        quantize_level=None,
        quantize_method=None,
        dither_seed=None,
    ):
        self._remove_unnecessary_default_extnames(self._header)

        image_hdu = ImageHDU(data=self.data, header=self._header)
        self._image_header = CompImageHeader(self._header, image_hdu.header)
        self._axes = image_hdu._axes
        del image_hdu

        if self._has_data:
            huge_hdu = self.data.nbytes > 2**32
        else:
            huge_hdu = False

        if not name and "EXTNAME" not in self._header:
            self._header.set(
                "EXTNAME",
                self._default_name,
                "name of this binary table extension",
                after="TFIELDS",
            )
        elif name:
            self.name = name

        if compression_type:
            if compression_type not in COMPRESSION_TYPES:
                warnings.warn(
                    "Unknown compression type provided (supported are {}). "
                    "Default ({}) compression will be used.".format(
                        ", ".join(map(repr, COMPRESSION_TYPES)),
                        DEFAULT_COMPRESSION_TYPE,
                    ),
                    AstropyUserWarning,
                )
                compression_type = DEFAULT_COMPRESSION_TYPE

            self._header.set(
                "ZCMPTYPE", compression_type, "compression algorithm", after="TFIELDS"
            )
        else:
            compression_type = self.compression_type
            compression_type = CMTYPE_ALIASES.get(compression_type, compression_type)


        if image_header:
            bzero = image_header.get("BZERO", 0.0)
            bscale = image_header.get("BSCALE", 1.0)
            after_keyword = "EXTNAME"

            if bscale != 1.0:
                self._header.set("BSCALE", bscale, after=after_keyword)
                after_keyword = "BSCALE"

            if bzero != 0.0:
                self._header.set("BZERO", bzero, after=after_keyword)

        try:
            bitpix_comment = image_header.comments["BITPIX"]
        except (AttributeError, KeyError):
            bitpix_comment = "data type of original image"

        try:
            naxis_comment = image_header.comments["NAXIS"]
        except (AttributeError, KeyError):
            naxis_comment = "dimension of original image"


        self._header.set(
            "TTYPE1", "COMPRESSED_DATA", "label for field 1", after="TFIELDS"
        )


        if compression_type == "PLIO_1":
            tform1 = "1QI" if huge_hdu else "1PI"
        else:
            tform1 = "1QB" if huge_hdu else "1PB"

        self._header.set(
            "TFORM1",
            tform1,
            "data format of field: variable length array",
            after="TTYPE1",
        )

        col1 = Column(name=self._header["TTYPE1"], format=tform1)


        zbitpix = self._image_header["BITPIX"]

        if zbitpix < 0 and quantize_level != 0.0:
            ncols = 4


            ttype2 = "GZIP_COMPRESSED_DATA"
            tform2 = "1QB" if huge_hdu else "1PB"

            self._header.set("TTYPE2", ttype2, "label for field 2", after="TFORM1")

            self._header.set(
                "TFORM2",
                tform2,
                "data format of field: variable length array",
                after="TTYPE2",
            )

            col2 = Column(name=ttype2, format=tform2)

            self._header.set("TTYPE3", "ZSCALE", "label for field 3", after="TFORM2")
            self._header.set(
                "TFORM3", "1D", "data format of field: 8-byte DOUBLE", after="TTYPE3"
            )
            col3 = Column(name=self._header["TTYPE3"], format=self._header["TFORM3"])

            self._header.set("TTYPE4", "ZZERO", "label for field 4", after="TFORM3")
            self._header.set(
                "TFORM4", "1D", "data format of field: 8-byte DOUBLE", after="TTYPE4"
            )
            after = "TFORM4"
            col4 = Column(name=self._header["TTYPE4"], format=self._header["TFORM4"])

            cols = ColDefs([col1, col2, col3, col4])
        else:
            ncols = 1
            after = "TFORM1"

            to_remove = ["TTYPE2", "TFORM2", "TTYPE3", "TFORM3", "TTYPE4", "TFORM4"]

            for k in to_remove:
                try:
                    del self._header[k]
                except KeyError:
                    pass

            cols = ColDefs([col1])

        self._header.set("NAXIS1", cols.dtype.itemsize, "width of table in bytes")
        self._header.set(
            "TFIELDS", ncols, "number of fields in each row", after="GCOUNT"
        )
        self._header.set(
            "ZIMAGE", True, "extension contains compressed image", after=after
        )
        self._header.set("ZBITPIX", zbitpix, bitpix_comment, after="ZIMAGE")
        self._header.set(
            "ZNAXIS", self._image_header["NAXIS"], naxis_comment, after="ZBITPIX"
        )


        for idx in itertools.count(1):
            try:
                del self._header["ZNAXIS" + str(idx)]
                del self._header["ZTILE" + str(idx)]
            except KeyError:
                break


        naxis = self._image_header["NAXIS"]

        if not tile_shape:
            tile_shape = []
        elif len(tile_shape) != naxis:
            warnings.warn(
                "Provided tile size not appropriate for the data.  "
                "Default tile size will be used.",
                AstropyUserWarning,
            )
            tile_shape = []


        if compression_type == "HCOMPRESS_1":
            if self._image_header["NAXIS1"] < 4 or self._image_header["NAXIS2"] < 4:
                raise ValueError("Hcompress minimum image dimension is 4 pixels")
            elif tile_shape:
                if tile_shape[-1] < 4 or tile_shape[-2] < 4:
                    raise ValueError("Hcompress minimum tile dimension is 4 pixels")
                major_dims = len([ts for ts in tile_shape if ts > 1])
                if major_dims > 2:
                    raise ValueError(
                        "HCOMPRESS can only support 2-dimensional tile sizes."
                        "All but two of the tile_shape dimensions must be set "
                        "to 1."
                    )

            if tile_shape and (tile_shape[-1] == 0 and tile_shape[-2] == 0):
                tile_shape[-1] = self._image_header["NAXIS1"]
                tile_shape[-2] = self._image_header["NAXIS2"]

                for i in range(2, naxis):
                    tile_shape[i] = 1
            elif not tile_shape:

                tile_shape = [self._image_header["NAXIS1"]]

                if self._image_header["NAXIS2"] <= 30:
                    tile_shape.insert(0, self._image_header["NAXIS1"])
                else:
                    naxis2 = self._image_header["NAXIS2"]
                    for dim in [16, 24, 20, 30, 28, 26, 22, 18, 14]:
                        if naxis2 % dim == 0 or naxis2 % dim > 3:
                            tile_shape.insert(0, dim)
                            break
                    else:
                        tile_shape.insert(0, 17)

                for i in range(2, naxis):
                    tile_shape.insert(0, 1)


            remain = self._image_header["NAXIS1"] % tile_shape[-1]

            original_tile_shape = tile_shape[:]

            if remain > 0 and remain < 4:
                tile_shape[-1] += 1

                remain = self._image_header["NAXIS1"] % tile_shape[-1]

                if remain > 0 and remain < 4:
                    raise ValueError(
                        "Last tile along 1st dimension has less than 4 pixels"
                    )

            remain = self._image_header["NAXIS2"] % tile_shape[-2]

            if remain > 0 and remain < 4:
                tile_shape[-2] += 1

                remain = self._image_header["NAXIS2"] % tile_shape[-2]

                if remain > 0 and remain < 4:
                    raise ValueError(
                        "Last tile along 2nd dimension has less than 4 pixels"
                    )

            if tile_shape != original_tile_shape:
                warnings.warn(
                    f"The tile shape should be such that no tiles have "
                    f"fewer than 4 pixels. The tile shape has "
                    f"automatically been changed from {original_tile_shape} "
                    f"to {tile_shape}, but in future this will raise an "
                    f"error and the correct tile shape should be specified "
                    f"directly.",
                    AstropyDeprecationWarning,
                )

        last_znaxis = "ZNAXIS"

        if self._image_header["NAXIS"] > 0:
            after1 = "ZNAXIS1"
        else:
            after1 = "ZNAXIS"

        nrows = 0

        for idx, axis in enumerate(self._axes):
            naxis = "NAXIS" + str(idx + 1)
            znaxis = "ZNAXIS" + str(idx + 1)
            ztile = "ZTILE" + str(idx + 1)

            if tile_shape and len(tile_shape) >= idx + 1:
                ts = tile_shape[len(self._axes) - 1 - idx]
            else:
                if ztile not in self._header:
                    if not idx:
                        ts = self._image_header["NAXIS1"]
                    else:
                        ts = 1
                else:
                    ts = self._header[ztile]
                tile_shape.insert(0, ts)

            if not nrows:
                nrows = (axis - 1) // ts + 1
            else:
                nrows *= (axis - 1) // ts + 1

            if image_header and naxis in image_header:
                self._header.set(
                    znaxis, axis, image_header.comments[naxis], after=last_znaxis
                )
            else:
                self._header.set(
                    znaxis, axis, "length of original image axis", after=last_znaxis
                )

            self._header.set(ztile, ts, "size of tiles to be compressed", after=after1)
            last_znaxis = znaxis
            after1 = ztile

        self._header.set("NAXIS2", nrows, "number of rows in table")

        self.columns = cols


        for idx in itertools.count(1):
            zname = "ZNAME" + str(idx)
            if zname not in self._header:
                break
            zval = "ZVAL" + str(idx)
            if self._header[zname] == "NOISEBIT":
                if quantize_level is None:
                    quantize_level = self._header[zval]
            if self._header[zname] == "SCALE   ":
                if hcomp_scale is None:
                    hcomp_scale = self._header[zval]
            if self._header[zname] == "SMOOTH  ":
                if hcomp_smooth is None:
                    hcomp_smooth = self._header[zval]

        if quantize_level is None:
            quantize_level = DEFAULT_QUANTIZE_LEVEL

        if hcomp_scale is None:
            hcomp_scale = DEFAULT_HCOMP_SCALE

        if hcomp_smooth is None:
            hcomp_smooth = DEFAULT_HCOMP_SCALE

        for idx in itertools.count(1):
            zname = "ZNAME" + str(idx)
            if zname not in self._header:
                break
            zval = "ZVAL" + str(idx)
            del self._header[zname]
            del self._header[zval]


        after_keyword = "ZCMPTYPE"
        idx = 1

        if compression_type == "RICE_1":
            self._header.set(
                "ZNAME1", "BLOCKSIZE", "compression block size", after=after_keyword
            )
            self._header.set(
                "ZVAL1", DEFAULT_BLOCK_SIZE, "pixels per block", after="ZNAME1"
            )

            self._header.set(
                "ZNAME2", "BYTEPIX", "bytes per pixel (1, 2, 4, or 8)", after="ZVAL1"
            )

            if self._header["ZBITPIX"] == 8:
                bytepix = 1
            elif self._header["ZBITPIX"] == 16:
                bytepix = 2
            else:
                bytepix = DEFAULT_BYTE_PIX

            self._header.set(
                "ZVAL2", bytepix, "bytes per pixel (1, 2, 4, or 8)", after="ZNAME2"
            )
            after_keyword = "ZVAL2"
            idx = 3
        elif compression_type == "HCOMPRESS_1":
            self._header.set(
                "ZNAME1", "SCALE", "HCOMPRESS scale factor", after=after_keyword
            )
            self._header.set(
                "ZVAL1", hcomp_scale, "HCOMPRESS scale factor", after="ZNAME1"
            )
            self._header.set(
                "ZNAME2", "SMOOTH", "HCOMPRESS smooth option", after="ZVAL1"
            )
            self._header.set(
                "ZVAL2", hcomp_smooth, "HCOMPRESS smooth option", after="ZNAME2"
            )
            after_keyword = "ZVAL2"
            idx = 3

        if self._image_header["BITPIX"] < 0:
            self._header.set(
                "ZNAME" + str(idx),
                "NOISEBIT",
                "floating point quantization level",
                after=after_keyword,
            )
            self._header.set(
                "ZVAL" + str(idx),
                quantize_level,
                "floating point quantization level",
                after="ZNAME" + str(idx),
            )

            if quantize_method:
                if quantize_method not in [
                    NO_DITHER,
                    SUBTRACTIVE_DITHER_1,
                    SUBTRACTIVE_DITHER_2,
                ]:
                    name = QUANTIZE_METHOD_NAMES[DEFAULT_QUANTIZE_METHOD]
                    warnings.warn(
                        "Unknown quantization method provided.  "
                        "Default method ({}) used.".format(name)
                    )
                    quantize_method = DEFAULT_QUANTIZE_METHOD

                if quantize_method == NO_DITHER:
                    zquantiz_comment = "No dithering during quantization"
                else:
                    zquantiz_comment = "Pixel Quantization Algorithm"

                self._header.set(
                    "ZQUANTIZ",
                    QUANTIZE_METHOD_NAMES[quantize_method],
                    zquantiz_comment,
                    after="ZVAL" + str(idx),
                )
            else:
                quantize_method = self._header.get("ZQUANTIZ", NO_DITHER)

                if isinstance(quantize_method, str):
                    for k, v in QUANTIZE_METHOD_NAMES.items():
                        if v.upper() == quantize_method:
                            quantize_method = k
                            break
                    else:
                        quantize_method = NO_DITHER

            if quantize_method == NO_DITHER:
                if "ZDITHER0" in self._header:
                    del self._header["ZDITHER0"]
            else:
                if dither_seed:
                    dither_seed = self._generate_dither_seed(dither_seed)
                elif "ZDITHER0" in self._header:
                    dither_seed = self._header["ZDITHER0"]
                else:
                    dither_seed = self._generate_dither_seed(DEFAULT_DITHER_SEED)

                self._header.set(
                    "ZDITHER0",
                    dither_seed,
                    "dithering offset when quantizing floats",
                    after="ZQUANTIZ",
                )

        if image_header:

            if "SIMPLE" in image_header:
                self._header.set(
                    "ZSIMPLE",
                    image_header["SIMPLE"],
                    image_header.comments["SIMPLE"],
                    before="ZBITPIX",
                )


            if "EXTEND" in image_header:
                self._header.set(
                    "ZEXTEND", image_header["EXTEND"], image_header.comments["EXTEND"]
                )


            if "BLOCKED" in image_header:
                self._header.set(
                    "ZBLOCKED",
                    image_header["BLOCKED"],
                    image_header.comments["BLOCKED"],
                )


            if "XTENSION" in image_header:
                self._header.set(
                    "ZTENSION",
                    "IMAGE",
                    image_header.comments["XTENSION"],
                    before="ZBITPIX",
                )


            if "PCOUNT" in image_header:
                self._header.set(
                    "ZPCOUNT",
                    image_header["PCOUNT"],
                    image_header.comments["PCOUNT"],
                    after=last_znaxis,
                )

            if "GCOUNT" in image_header:
                self._header.set(
                    "ZGCOUNT",
                    image_header["GCOUNT"],
                    image_header.comments["GCOUNT"],
                    after="ZPCOUNT",
                )


            if "CHECKSUM" in image_header:
                self._header.set(
                    "ZHECKSUM",
                    image_header["CHECKSUM"],
                    image_header.comments["CHECKSUM"],
                )

            if "DATASUM" in image_header:
                self._header.set(
                    "ZDATASUM",
                    image_header["DATASUM"],
                    image_header.comments["DATASUM"],
                )
        else:

            if "XTENSION" in self._image_header:
                self._header.set(
                    "ZTENSION",
                    "IMAGE",
                    self._image_header.comments["XTENSION"],
                    before="ZBITPIX",
                )


            if "PCOUNT" in self._image_header:
                self._header.set(
                    "ZPCOUNT",
                    self._image_header["PCOUNT"],
                    self._image_header.comments["PCOUNT"],
                    after=last_znaxis,
                )

            if "GCOUNT" in self._image_header:
                self._header.set(
                    "ZGCOUNT",
                    self._image_header["GCOUNT"],
                    self._image_header.comments["GCOUNT"],
                    after="ZPCOUNT",
                )


        if "ZHECKSUM" in self._header:
            required_blanks = image_header._countblanks()
            image_blanks = self._image_header._countblanks()
            table_blanks = self._header._countblanks()

            for _ in range(required_blanks - image_blanks):
                self._image_header.append()
                table_blanks += 1

            for _ in range(required_blanks - table_blanks):
                self._header.append()

    def _scale_data(self, data):
        if self._orig_bzero != 0 or self._orig_bscale != 1:
            new_dtype = self._dtype_for_bitpix()
            data = np.array(data, dtype=new_dtype)

            if "BLANK" in self._header:
                blanks = data == np.array(self._header["BLANK"], dtype="int32")
            else:
                blanks = None

            if self._orig_bscale != 1:
                np.multiply(data, self._orig_bscale, data)
            if self._orig_bzero != 0:
                np.add(data, self._orig_bzero, out=data, casting="unsafe")

            if blanks is not None:
                data = np.where(blanks, np.nan, data)

        return data

    @lazyproperty
    def data(self):
        if len(self.compressed_data) == 0:
            return None

        data = self.section[...]

        self._update_header_scale_info(data.dtype)

        return data

    @data.setter
    def data(self, data):
        if (data is not None) and (
            not isinstance(data, np.ndarray) or data.dtype.fields is not None
        ):
            raise TypeError(
                "CompImageHDU data has incorrect type:{}; dtype.fields = {}".format(
                    type(data), data.dtype.fields
                )
            )

    @lazyproperty
    def compressed_data(self):
        compressed_data = super().data
        if isinstance(compressed_data, np.rec.recarray):
            del self.__dict__["data"]
            return compressed_data
        else:
            self._update_compressed_data()

        return self.compressed_data

    @compressed_data.deleter
    def compressed_data(self):
        if "compressed_data" in self.__dict__:
            del self.__dict__["compressed_data"]._coldefs

            del self.__dict__["compressed_data"]

            gc.collect()

    @property
    def shape(self):
        return tuple(reversed(self._axes))

    @lazyproperty
    def header(self):
        if hasattr(self, "_image_header"):
            return self._image_header

        self._remove_unnecessary_default_extnames(self._header)

        image_header = self._header.copy()

        for keyword in set(image_header):
            if CompImageHeader._is_reserved_keyword(keyword, warn=False):
                del image_header[keyword]

        hcomments = self._header.comments

        if "ZSIMPLE" in self._header:
            image_header.set(
                "SIMPLE", self._header["ZSIMPLE"], hcomments["ZSIMPLE"], before=0
            )
            del image_header["XTENSION"]
        elif "ZTENSION" in self._header:
            if self._header["ZTENSION"] != "IMAGE":
                warnings.warn(
                    "ZTENSION keyword in compressed extension != 'IMAGE'",
                    AstropyUserWarning,
                )
            image_header.set("XTENSION", "IMAGE", hcomments["ZTENSION"], before=0)
        else:
            image_header.set("XTENSION", "IMAGE", before=0)

        image_header.set(
            "BITPIX", self._header["ZBITPIX"], hcomments["ZBITPIX"], before=1
        )

        image_header.set("NAXIS", self._header["ZNAXIS"], hcomments["ZNAXIS"], before=2)

        last_naxis = "NAXIS"
        for idx in range(image_header["NAXIS"]):
            znaxis = "ZNAXIS" + str(idx + 1)
            naxis = znaxis[1:]
            image_header.set(
                naxis, self._header[znaxis], hcomments[znaxis], after=last_naxis
            )
            last_naxis = naxis

        naxis = image_header["NAXIS"]
        for keyword in list(image_header["NAXIS?*"]):
            try:
                n = int(keyword[5:])
            except Exception:
                continue

            if n > naxis:
                del image_header[keyword]

        if "ZPCOUNT" in self._header:
            image_header.set(
                "PCOUNT",
                self._header["ZPCOUNT"],
                hcomments["ZPCOUNT"],
                after=last_naxis,
            )
        else:
            image_header.set("PCOUNT", 0, after=last_naxis)

        if "ZGCOUNT" in self._header:
            image_header.set(
                "GCOUNT", self._header["ZGCOUNT"], hcomments["ZGCOUNT"], after="PCOUNT"
            )
        else:
            image_header.set("GCOUNT", 1, after="PCOUNT")

        if "ZEXTEND" in self._header:
            image_header.set("EXTEND", self._header["ZEXTEND"], hcomments["ZEXTEND"])

        if "ZBLOCKED" in self._header:
            image_header.set("BLOCKED", self._header["ZBLOCKED"], hcomments["ZBLOCKED"])

        if "ZHECKSUM" in self._header:
            image_header.set(
                "CHECKSUM", self._header["ZHECKSUM"], hcomments["ZHECKSUM"]
            )

        if "ZDATASUM" in self._header:
            image_header.set("DATASUM", self._header["ZDATASUM"], hcomments["ZDATASUM"])

        if "EXTNAME" in image_header and image_header["EXTNAME"] == self._default_name:
            del image_header["EXTNAME"]

        if "SIMPLE" in image_header:
            del image_header["PCOUNT"]
            del image_header["GCOUNT"]

        table_blanks = self._header._countblanks()
        image_blanks = image_header._countblanks()

        for _ in range(table_blanks - image_blanks):
            image_header.append()

        self._image_header = CompImageHeader(self._header, image_header)

        return self._image_header

    def _summary(self):
        class_name = self.__class__.__name__

        if self._data_loaded:
            if self.data is None:
                _shape, _format = (), ""
            else:
                _shape = list(self.data.shape)
                _format = self.data.dtype.name
                _shape.reverse()
                _shape = tuple(_shape)
                _format = _format[_format.rfind(".") + 1 :]

        else:
            _shape = ()

            for idx in range(self.header["NAXIS"]):
                _shape += (self.header["NAXIS" + str(idx + 1)],)

            _format = BITPIX2DTYPE[self.header["BITPIX"]]

        return (self.name, self.ver, class_name, len(self.header), _shape, _format)

    def _update_compressed_data(self):
        image_bitpix = DTYPE2BITPIX[self.data.dtype.name]

        if image_bitpix != self._orig_bitpix or self.data.shape != self.shape:
            self._update_header_data(self.header)

        old_data = self.data
        if _is_pseudo_integer(self.data.dtype):
            self.data = np.array(
                self.data - _pseudo_zero(self.data.dtype),
                dtype=f"=i{self.data.dtype.itemsize}",
            )

        try:
            nrows = self._header["NAXIS2"]
            tbsize = self._header["NAXIS1"] * nrows

            self._header["PCOUNT"] = 0
            if "THEAP" in self._header:
                del self._header["THEAP"]
            self._theap = tbsize

            del self.compressed_data

            heapsize, self.compressed_data = compress_hdu(self)
        finally:
            self.data = old_data

        dtype = self.columns.dtype.newbyteorder(">")
        buf = self.compressed_data
        compressed_data = buf[: self._theap].view(dtype=dtype, type=np.rec.recarray)
        self.compressed_data = compressed_data.view(FITS_rec)
        self.compressed_data._coldefs = self.columns
        self.compressed_data._heapoffset = self._theap
        self.compressed_data._heapsize = heapsize

    def scale(self, type=None, option="old", bscale=1, bzero=0):
        if self.data is None:
            return

        if type is None:
            type = BITPIX2DTYPE[self._bitpix]
        _type = getattr(np, type)

        if bscale != 1 or bzero != 0:
            _scale = bscale
            _zero = bzero
        else:
            if option == "old":
                _scale = self._orig_bscale
                _zero = self._orig_bzero
            elif option == "minmax":
                if isinstance(_type, np.floating):
                    _scale = 1
                    _zero = 0
                else:
                    _min = np.minimum.reduce(self.data.flat)
                    _max = np.maximum.reduce(self.data.flat)

                    if _type == np.uint8:
                        _zero = _min
                        _scale = (_max - _min) / (2.0**8 - 1)
                    else:
                        _zero = (_max + _min) / 2.0

                        _scale = (_max - _min) / (2.0 ** (8 * _type.bytes) - 2)

        if _zero != 0:
            np.subtract(self.data, _zero, out=self.data, casting="unsafe")
            self.header["BZERO"] = _zero
        else:
            for header in (self.header, self._header):
                with suppress(KeyError):
                    del header["BZERO"]

        if _scale != 1:
            self.data /= _scale
            self.header["BSCALE"] = _scale
        else:
            for header in (self.header, self._header):
                with suppress(KeyError):
                    del header["BSCALE"]

        if self.data.dtype.type != _type:
            self.data = np.array(np.around(self.data), dtype=_type)

        self._bitpix = DTYPE2BITPIX[self.data.dtype.name]
        self._bzero = self.header.get("BZERO", 0)
        self._bscale = self.header.get("BSCALE", 1)
        self.header["BITPIX"] = self._bitpix

        self._update_header_data(self.header)

        self._orig_bitpix = self._bitpix
        self._orig_bzero = self._bzero
        self._orig_bscale = self._bscale

    def _prewriteto(self, checksum=False, inplace=False):
        if self._scale_back:
            self.scale(BITPIX2DTYPE[self._orig_bitpix])

        if self._has_data:
            self._update_compressed_data()

            self._update_pseudo_int_scale_keywords()

            image_hdu = ImageHDU(data=self.data, header=self.header)
            image_hdu._update_checksum(checksum)
            if "CHECKSUM" in image_hdu.header:
                self._image_header.set(
                    "CHECKSUM",
                    image_hdu.header["CHECKSUM"],
                    image_hdu.header.comments["CHECKSUM"],
                )
            if "DATASUM" in image_hdu.header:
                self._image_header.set(
                    "DATASUM",
                    image_hdu.header["DATASUM"],
                    image_hdu.header.comments["DATASUM"],
                )
            self._imagedata = self.data

            self.__dict__["data"] = self.compressed_data

        return super()._prewriteto(checksum=checksum, inplace=inplace)

    def _writeheader(self, fileobj):
        return ExtensionHDU._writeheader(self, fileobj)

    def _writedata(self, fileobj):
        try:
            return super()._writedata(fileobj)
        finally:
            if hasattr(self, "_imagedata"):
                self.__dict__["data"] = self._imagedata
                del self._imagedata
            else:
                del self.data

    def _close(self, closed=True):
        super()._close(closed=closed)

        if (
            closed
            and self._data_loaded
            and _get_array_mmap(self.compressed_data) is not None
        ):
            del self.compressed_data

    def _dtype_for_bitpix(self):
        bitpix = self._orig_bitpix
        if self._uint and self._orig_bscale == 1:
            for bits, dtype in (
                (16, np.dtype("uint16")),
                (32, np.dtype("uint32")),
                (64, np.dtype("uint64")),
            ):
                if bitpix == bits and self._orig_bzero == 1 << (bits - 1):
                    return dtype

        if bitpix > 16:
            return np.dtype("float64")
        elif bitpix > 0:
            return np.dtype("float32")

    def _update_header_scale_info(self, dtype=None):
        if not self._do_not_scale_image_data and not (
            self._orig_bzero == 0 and self._orig_bscale == 1
        ):
            for keyword in ["BSCALE", "BZERO"]:
                for header in (self.header, self._header):
                    with suppress(KeyError):
                        del header[keyword]
                        header.append()

            if dtype is None:
                dtype = self._dtype_for_bitpix()
            if dtype is not None:
                self.header["BITPIX"] = DTYPE2BITPIX[dtype.name]

            self._bzero = 0
            self._bscale = 1
            self._bitpix = self.header["BITPIX"]

    def _generate_dither_seed(self, seed):
        if not _is_int(seed):
            raise TypeError("Seed must be an integer")

        if not -1 <= seed <= 10000:
            raise ValueError(
                "Seed for random dithering must be either between 1 and "
                "10000 inclusive, 0 for autogeneration from the system "
                "clock, or -1 for autogeneration from a checksum of the first "
                "image tile (got {})".format(seed)
            )

        if seed == DITHER_SEED_CHECKSUM:
            tile_dims = self.tile_shape

            first_tile = self.data[tuple(slice(d) for d in tile_dims)]

            csum = first_tile.view(dtype="uint8").sum()

            return (ctypes.c_ulong(csum).value % 10000) + 1
        elif seed == DITHER_SEED_CLOCK:
            return (
                (sum(int(x) for x in math.modf(time.time())) + id(self)) % 10000
            ) + 1
        else:
            return seed

    @property
    def section(self):
        return CompImageSection(self)

    @property
    def tile_shape(self):
        return tuple(
            [
                self._header[f"ZTILE{idx + 1}"]
                for idx in range(self._header["ZNAXIS"] - 1, -1, -1)
            ]
        )

    @property
    def compression_type(self):
        return self._header.get("ZCMPTYPE", DEFAULT_COMPRESSION_TYPE)


class CompImageSection:

    def __init__(self, hdu):
        self.hdu = hdu
        self._data_shape = _data_shape(self.hdu._header)
        self._tile_shape = _tile_shape(self.hdu._header)
        self._n_dim = len(self._data_shape)
        self._n_tiles = np.array(
            _n_tiles(self._data_shape, self._tile_shape), dtype=int
        )

    @property
    def shape(self):
        return tuple(self._data_shape)

    @property
    def ndim(self):
        return self.hdu._header["ZNAXIS"]

    @property
    def dtype(self):
        return BITPIX2DTYPE[self.hdu._header["ZBITPIX"]]

    def __getitem__(self, index):
        if index is Ellipsis:
            first_tile_index = np.zeros(self._n_dim, dtype=int)
            last_tile_index = self._n_tiles - 1
            data = decompress_hdu_section(self.hdu, first_tile_index, last_tile_index)
            return self.hdu._scale_data(data)

        index = simplify_basic_index(index, shape=self._data_shape)


        first_tile_index = np.zeros(self._n_dim, dtype=int)
        last_tile_index = np.zeros(self._n_dim, dtype=int)

        final_array_index = []

        for dim, idx in enumerate(index):
            if isinstance(idx, slice):
                if idx.step > 0:
                    first_tile_index[dim] = idx.start // self._tile_shape[dim]
                    last_tile_index[dim] = (idx.stop - 1) // self._tile_shape[dim]
                else:
                    stop = 0 if idx.stop is None else max(idx.stop - 1, 0)
                    first_tile_index[dim] = stop // self._tile_shape[dim]
                    last_tile_index[dim] = idx.start // self._tile_shape[dim]

                last_tile_index = np.maximum(last_tile_index, first_tile_index)

                if idx.step < 0 and idx.stop is None:
                    final_array_index.append(idx)
                else:
                    final_array_index.append(
                        slice(
                            idx.start - self._tile_shape[dim] * first_tile_index[dim],
                            idx.stop - self._tile_shape[dim] * first_tile_index[dim],
                            idx.step,
                        )
                    )
            else:
                first_tile_index[dim] = idx // self._tile_shape[dim]
                last_tile_index[dim] = first_tile_index[dim]
                final_array_index.append(
                    idx - self._tile_shape[dim] * first_tile_index[dim]
                )

        data = decompress_hdu_section(self.hdu, first_tile_index, last_tile_index)

        return self.hdu._scale_data(data[tuple(final_array_index)])
