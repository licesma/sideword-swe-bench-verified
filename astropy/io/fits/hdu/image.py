
import mmap
import sys
import warnings

import numpy as np

from astropy.io.fits.header import Header
from astropy.io.fits.util import (
    _is_dask_array,
    _is_int,
    _is_pseudo_integer,
    _pseudo_zero,
)
from astropy.io.fits.verify import VerifyWarning
from astropy.utils import isiterable, lazyproperty

from .base import BITPIX2DTYPE, DELAYED, DTYPE2BITPIX, ExtensionHDU, _ValidHDU

__all__ = ["Section", "PrimaryHDU", "ImageHDU"]


class _ImageBaseHDU(_ValidHDU):

    standard_keyword_comments = {
        "SIMPLE": "conforms to FITS standard",
        "XTENSION": "Image extension",
        "BITPIX": "array data type",
        "NAXIS": "number of array dimensions",
        "GROUPS": "has groups",
        "PCOUNT": "number of parameters",
        "GCOUNT": "number of groups",
    }

    def __init__(
        self,
        data=None,
        header=None,
        do_not_scale_image_data=False,
        uint=True,
        scale_back=False,
        ignore_blank=False,
        **kwargs,
    ):
        from .groups import GroupsHDU

        super().__init__(data=data, header=header)

        if data is DELAYED:
            if header is None:
                raise ValueError("No header to setup HDU.")
        else:
            if isinstance(self, ExtensionHDU):
                c0 = ("XTENSION", "IMAGE", self.standard_keyword_comments["XTENSION"])
            else:
                c0 = ("SIMPLE", True, self.standard_keyword_comments["SIMPLE"])
            cards = [
                c0,
                ("BITPIX", 8, self.standard_keyword_comments["BITPIX"]),
                ("NAXIS", 0, self.standard_keyword_comments["NAXIS"]),
            ]

            if isinstance(self, GroupsHDU):
                cards.append(("GROUPS", True, self.standard_keyword_comments["GROUPS"]))

            if isinstance(self, (ExtensionHDU, GroupsHDU)):
                cards.append(("PCOUNT", 0, self.standard_keyword_comments["PCOUNT"]))
                cards.append(("GCOUNT", 1, self.standard_keyword_comments["GCOUNT"]))

            if header is not None:
                orig = header.copy()
                header = Header(cards)
                header.extend(orig, strip=True, update=True, end=True)
            else:
                header = Header(cards)

            self._header = header

        self._do_not_scale_image_data = do_not_scale_image_data

        self._uint = uint
        self._scale_back = scale_back

        bzero_in_header = "BZERO" in self._header
        bscale_in_header = "BSCALE" in self._header
        self._bzero = self._header.get("BZERO", 0)
        self._bscale = self._header.get("BSCALE", 1)

        self._axes = [
            self._header.get("NAXIS" + str(axis + 1), 0)
            for axis in range(self._header.get("NAXIS", 0))
        ]

        self._bitpix = self._header.get("BITPIX")
        self._gcount = self._header.get("GCOUNT", 1)
        self._pcount = self._header.get("PCOUNT", 0)
        self._blank = None if ignore_blank else self._header.get("BLANK")
        self._verify_blank()

        self._orig_bitpix = self._bitpix
        self._orig_blank = self._header.get("BLANK")

        self._orig_bzero = self._bzero
        self._orig_bscale = self._bscale

        if "name" in kwargs and kwargs["name"]:
            self.name = kwargs["name"]
        if "ver" in kwargs and kwargs["ver"]:
            self.ver = kwargs["ver"]

        self._modified = False

        if data is DELAYED:
            if not do_not_scale_image_data and (self._bscale != 1 or self._bzero != 0):
                self._data_needs_rescale = True
            return
        else:
            self.data = data

            self._bitpix = self._header.get("BITPIX")

            self._bzero = self._header.get("BZERO")
            self._bscale = self._header.get("BSCALE")

        if not bzero_in_header:
            self._orig_bzero = self._bzero
        if not bscale_in_header:
            self._orig_bscale = self._bscale

    @classmethod
    def match_header(cls, header):
        raise NotImplementedError

    @property
    def is_image(self):
        return True

    @property
    def section(self):
        return Section(self)

    @property
    def shape(self):
        return tuple(reversed(self._axes))

    @property
    def header(self):
        return self._header

    @header.setter
    def header(self, header):
        self._header = header
        self._modified = True
        self.update_header()

    @lazyproperty
    def data(self):
        if len(self._axes) < 1:
            return

        data = self._get_scaled_image_data(self._data_offset, self.shape)
        self._update_header_scale_info(data.dtype)

        return data

    @data.setter
    def data(self, data):
        if "data" in self.__dict__ and self.__dict__["data"] is not None:
            if self.__dict__["data"] is data:
                return
            else:
                self._data_replaced = True
            was_unsigned = _is_pseudo_integer(self.__dict__["data"].dtype)
        else:
            self._data_replaced = True
            was_unsigned = False

        if data is not None:
            if not isinstance(data, np.ndarray) and not _is_dask_array(data):
                try:
                    data = np.array(data)
                except Exception:  # pragma: no cover
                    raise TypeError(
                        f"data object {data!r} could not be coerced into an " f"ndarray"
                    )

            if data.shape == ():
                raise TypeError(
                    f"data object {data!r} should have at least one dimension"
                )

        self.__dict__["data"] = data
        self._modified = True

        if self.data is None:
            self._axes = []
        else:
            self._bitpix = DTYPE2BITPIX[data.dtype.name]
            self._bscale = 1
            self._bzero = 0
            self._blank = None
            self._axes = list(data.shape)
            self._axes.reverse()

        self.update_header()
        if data is not None and was_unsigned:
            self._update_header_scale_info(data.dtype)


        self._orig_bitpix = self._bitpix
        self._orig_bscale = self._bscale
        self._orig_bzero = self._bzero

        return data

    def update_header(self):
        if not (
            self._modified
            or self._header._modified
            or (self._has_data and self.shape != self.data.shape)
        ):
            return

        old_naxis = self._header.get("NAXIS", 0)

        if "BITPIX" not in self._header:
            bitpix_comment = self.standard_keyword_comments["BITPIX"]
        else:
            bitpix_comment = self._header.comments["BITPIX"]

        self._header.set("BITPIX", self._bitpix, bitpix_comment, after=0)

        if self._has_data and self.shape != self.data.shape:
            self._axes = list(self.data.shape)
            self._axes.reverse()

        if "NAXIS" in self._header:
            naxis_comment = self._header.comments["NAXIS"]
        else:
            naxis_comment = self.standard_keyword_comments["NAXIS"]
        self._header.set("NAXIS", len(self._axes), naxis_comment, after="BITPIX")

        for idx, axis in enumerate(self._axes):
            naxisn = "NAXIS" + str(idx + 1)
            if naxisn in self._header:
                self._header[naxisn] = axis
            else:
                if idx == 0:
                    after = "NAXIS"
                else:
                    after = "NAXIS" + str(idx)
                self._header.set(naxisn, axis, after=after)

        for idx in range(len(self._axes) + 1, old_naxis + 1):
            try:
                del self._header["NAXIS" + str(idx)]
            except KeyError:
                pass

        if "BLANK" in self._header:
            self._blank = self._header["BLANK"]

        self._update_pseudo_int_scale_keywords()

        self._modified = False

    def _update_header_scale_info(self, dtype=None):


        if self._do_not_scale_image_data or (
            self._orig_bzero == 0 and self._orig_bscale == 1
        ):
            return

        if dtype is None:
            dtype = self._dtype_for_bitpix()

        if (
            dtype is not None
            and dtype.kind == "u"
            and (self._scale_back or self._scale_back is None)
        ):
            return

        for keyword in ["BSCALE", "BZERO"]:
            try:
                del self._header[keyword]
                self._header.append()
            except KeyError:
                pass

        if dtype is None:
            dtype = self._dtype_for_bitpix()
        if dtype is not None:
            self._header["BITPIX"] = DTYPE2BITPIX[dtype.name]

        self._bzero = 0
        self._bscale = 1
        self._bitpix = self._header["BITPIX"]
        self._blank = self._header.pop("BLANK", None)

    def scale(self, type=None, option="old", bscale=None, bzero=None):
        self._scale_internal(
            type=type, option=option, bscale=bscale, bzero=bzero, blank=None
        )

    def _scale_internal(
        self, type=None, option="old", bscale=None, bzero=None, blank=0
    ):
        if self.data is None:
            return

        if type is None:
            type = BITPIX2DTYPE[self._bitpix]
        _type = getattr(np, type)

        if bscale is not None and bzero is not None:
            _scale = bscale
            _zero = bzero
        elif bscale is not None:
            _scale = bscale
            _zero = 0
        elif bzero is not None:
            _scale = 1
            _zero = bzero
        elif (
            option == "old"
            and self._orig_bscale is not None
            and self._orig_bzero is not None
        ):
            _scale = self._orig_bscale
            _zero = self._orig_bzero
        elif option == "minmax" and not issubclass(_type, np.floating):
            if _is_dask_array(self.data):
                min = self.data.min().compute()
                max = self.data.max().compute()
            else:
                min = np.minimum.reduce(self.data.flat)
                max = np.maximum.reduce(self.data.flat)

            if _type == np.uint8:
                _zero = min
                _scale = (max - min) / (2.0**8 - 1)
            else:
                _zero = (max + min) / 2.0

                nbytes = 8 * _type().itemsize
                _scale = (max - min) / (2.0**nbytes - 2)
        else:
            _scale = 1
            _zero = 0

        if _zero != 0:
            if _is_dask_array(self.data):
                self.data = self.data - _zero
            else:
                np.add(self.data, -_zero, out=self.data, casting="unsafe")
            self._header["BZERO"] = _zero
        else:
            try:
                del self._header["BZERO"]
            except KeyError:
                pass

        if _scale and _scale != 1:
            self.data = self.data / _scale
            self._header["BSCALE"] = _scale
        else:
            try:
                del self._header["BSCALE"]
            except KeyError:
                pass

        if blank is not None and issubclass(_type, np.integer):
            self.data[np.isnan(self.data)] = blank
            self._header["BLANK"] = blank

        if self.data.dtype.type != _type:
            self.data = np.array(np.around(self.data), dtype=_type)

        self._bitpix = DTYPE2BITPIX[self.data.dtype.name]
        self._bzero = self._header.get("BZERO", 0)
        self._bscale = self._header.get("BSCALE", 1)
        self._blank = blank
        self._header["BITPIX"] = self._bitpix

        self._orig_bitpix = self._bitpix
        self._orig_bzero = self._bzero
        self._orig_bscale = self._bscale
        self._orig_blank = self._blank

    def _verify(self, option="warn"):
        self.update_header()
        self._verify_blank()

        return super()._verify(option)

    def _verify_blank(self):
        if self._blank is None:
            return

        messages = []
        if not _is_int(self._blank):
            messages.append(
                "Invalid value for 'BLANK' keyword in header: {!r} "
                "The 'BLANK' keyword must be an integer.  It will be "
                "ignored in the meantime.".format(self._blank)
            )
            self._blank = None
        if not self._bitpix > 0:
            messages.append(
                "Invalid 'BLANK' keyword in header.  The 'BLANK' keyword "
                "is only applicable to integer data, and will be ignored "
                "in this HDU."
            )
            self._blank = None

        for msg in messages:
            warnings.warn(msg, VerifyWarning)

    def _prewriteto(self, checksum=False, inplace=False):
        if self._scale_back:
            self._scale_internal(
                BITPIX2DTYPE[self._orig_bitpix], blank=self._orig_blank
            )

        self.update_header()
        if not inplace and self._data_needs_rescale:
            _ = self.data

        return super()._prewriteto(checksum, inplace)

    def _writedata_internal(self, fileobj):
        size = 0

        if self.data is None:
            return size
        elif _is_dask_array(self.data):
            return self._writeinternal_dask(fileobj)
        else:
            if sys.byteorder == "little":
                swap_types = ("<", "=")
            else:
                swap_types = ("<",)
            if _is_pseudo_integer(self.data.dtype):
                output = np.array(
                    self.data - _pseudo_zero(self.data.dtype),
                    dtype=f">i{self.data.dtype.itemsize}",
                )
                should_swap = False
            else:
                output = self.data
                byteorder = output.dtype.str[0]
                should_swap = byteorder in swap_types

            if should_swap:
                if output.flags.writeable:
                    output.byteswap(True)
                    try:
                        fileobj.writearray(output)
                    finally:
                        output.byteswap(True)
                else:
                    fileobj.writearray(output.byteswap(False))
            else:
                fileobj.writearray(output)

            size += output.size * output.itemsize

            return size

    def _writeinternal_dask(self, fileobj):
        if sys.byteorder == "little":
            swap_types = ("<", "=")
        else:
            swap_types = ("<",)
        if _is_pseudo_integer(self.data.dtype):
            raise NotImplementedError("This dtype isn't currently supported with dask.")
        else:
            output = self.data
            byteorder = output.dtype.str[0]
            should_swap = byteorder in swap_types

        if should_swap:
            from dask.utils import M

            output = output.map_blocks(M.byteswap, False).map_blocks(
                M.newbyteorder, "S"
            )

        initial_position = fileobj.tell()
        n_bytes = output.nbytes

        fileobj.seek(initial_position + n_bytes - 1)
        fileobj.write(b"\0")
        fileobj.flush()

        if fileobj.fileobj_mode not in ("rb+", "wb+", "ab+"):
            fp = open(fileobj.name, mode="rb+")
            should_close = True
        else:
            fp = fileobj._file
            should_close = False

        try:
            outmmap = mmap.mmap(
                fp.fileno(), length=initial_position + n_bytes, access=mmap.ACCESS_WRITE
            )

            outarr = np.ndarray(
                shape=output.shape,
                dtype=output.dtype,
                offset=initial_position,
                buffer=outmmap,
            )

            output.store(outarr, lock=True, compute=True)
        finally:
            if should_close:
                fp.close()
            outmmap.close()

        fileobj.seek(initial_position + n_bytes)

        return n_bytes

    def _dtype_for_bitpix(self):
        bitpix = self._orig_bitpix
        if self._uint and self._orig_bscale == 1:
            if bitpix == 8 and self._orig_bzero == -128:
                return np.dtype("int8")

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

    def _convert_pseudo_integer(self, data):
        dtype = self._dtype_for_bitpix()
        if dtype is not None and dtype.kind == "u":
            bits = dtype.itemsize * 8
            data = np.array(data, dtype=dtype)
            data -= np.uint64(1 << (bits - 1))

            return data

    def _get_scaled_image_data(self, offset, shape):
        code = BITPIX2DTYPE[self._orig_bitpix]

        raw_data = self._get_raw_data(shape, code, offset)
        raw_data.dtype = raw_data.dtype.newbyteorder(">")

        if self._do_not_scale_image_data or (
            self._orig_bzero == 0 and self._orig_bscale == 1 and self._blank is None
        ):
            return raw_data

        try:
            if self._file.strict_memmap:
                raise ValueError(
                    "Cannot load a memory-mapped image: "
                    "BZERO/BSCALE/BLANK header keywords present. "
                    "Set memmap=False."
                )
        except AttributeError:
            pass

        data = None
        if not (self._orig_bzero == 0 and self._orig_bscale == 1):
            data = self._convert_pseudo_integer(raw_data)

        if data is None:
            blanks = None

            if self._blank is not None and self._bitpix > 0:
                blanks = raw_data.flat == self._blank
                if blanks.sum() < len(blanks) / 8:
                    blanks = np.where(blanks)

            new_dtype = self._dtype_for_bitpix()
            if new_dtype is not None:
                data = np.array(raw_data, dtype=new_dtype)
            else:
                if self._file is not None and self._file.memmap:
                    data = raw_data.copy()
                elif not raw_data.flags.writeable:
                    data = raw_data.copy()
                else:
                    data = raw_data

            del raw_data

            if self._orig_bscale != 1:
                np.multiply(data, self._orig_bscale, data)
            if self._orig_bzero != 0:
                data += self._orig_bzero

            if self._blank:
                data.flat[blanks] = np.nan

        return data

    def _summary(self):
        class_name = self.__class__.__name__

        if self._data_loaded:
            if self.data is None:
                format = ""
            else:
                format = self.data.dtype.name
                format = format[format.rfind(".") + 1 :]
        else:
            if self.shape and all(self.shape):
                format = BITPIX2DTYPE[self._bitpix]
            else:
                format = ""

            if (
                format
                and not self._do_not_scale_image_data
                and (self._orig_bscale != 1 or self._orig_bzero != 0)
            ):
                new_dtype = self._dtype_for_bitpix()
                if new_dtype is not None:
                    format += f" (rescales to {new_dtype.name})"

        shape = tuple(reversed(self.shape))

        return (self.name, self.ver, class_name, len(self._header), shape, format, "")

    def _calculate_datasum(self):
        if self._has_data:
            d = self.data

            if _is_pseudo_integer(self.data.dtype):
                d = np.array(
                    self.data - _pseudo_zero(self.data.dtype),
                    dtype=f"i{self.data.dtype.itemsize}",
                )

            if d.dtype.str[0] != ">":
                if d.flags.writeable:
                    byteswapped = True
                    d = d.byteswap(True)
                    d.dtype = d.dtype.newbyteorder(">")
                else:
                    d = d.byteswap(False)
                    d.dtype = d.dtype.newbyteorder(">")
                    byteswapped = False
            else:
                byteswapped = False

            cs = self._compute_checksum(d.flatten().view(np.uint8))

            if byteswapped and not _is_pseudo_integer(self.data.dtype):
                d.byteswap(True)
                d.dtype = d.dtype.newbyteorder("<")

            return cs
        else:
            return super()._calculate_datasum()


class Section:

    def __init__(self, hdu):
        self.hdu = hdu

    @property
    def shape(self):
        return self.hdu.shape

    def __getitem__(self, key):
        if not isinstance(key, tuple):
            key = (key,)
        naxis = len(self.hdu.shape)
        return_scalar = (
            all(isinstance(k, (int, np.integer)) for k in key) and len(key) == naxis
        )
        if not any(k is Ellipsis for k in key):
            key += (Ellipsis,)
        ellipsis_count = len([k for k in key if k is Ellipsis])
        if len(key) - ellipsis_count > naxis or ellipsis_count > 1:
            raise IndexError("too many indices for array")
        idx = next(i for i, k in enumerate(key + (Ellipsis,)) if k is Ellipsis)
        key = key[:idx] + (slice(None),) * (naxis - len(key) + 1) + key[idx + 1 :]
        return_0dim = (
            all(isinstance(k, (int, np.integer)) for k in key) and len(key) == naxis
        )

        dims = []
        offset = 0
        for idx in range(naxis):
            axis = self.hdu.shape[idx]
            indx = _IndexInfo(key[idx], axis)
            offset = offset * axis + indx.offset
            if not _is_int(key[idx]):
                dims.append(indx.npts)
                break

        is_contiguous = indx.contiguous
        for jdx in range(idx + 1, naxis):
            axis = self.hdu.shape[jdx]
            indx = _IndexInfo(key[jdx], axis)
            dims.append(indx.npts)
            if indx.npts == axis and indx.contiguous:
                offset *= axis
            else:
                is_contiguous = False

        if is_contiguous:
            dims = tuple(dims) or (1,)
            bitpix = self.hdu._orig_bitpix
            offset = self.hdu._data_offset + offset * abs(bitpix) // 8
            data = self.hdu._get_scaled_image_data(offset, dims)
        else:
            data = self._getdata(key)

        if return_scalar:
            data = data.item()
        elif return_0dim:
            data = data.squeeze()
        return data

    def _getdata(self, keys):
        for idx, (key, axis) in enumerate(zip(keys, self.hdu.shape)):
            if isinstance(key, slice):
                ks = range(*key.indices(axis))
                break
            elif isiterable(key):
                ks = np.arange(axis, dtype=int)[key]
                break

        data = [self[keys[:idx] + (k,) + keys[idx + 1 :]] for k in ks]

        if any(isinstance(key, slice) or isiterable(key) for key in keys[idx + 1 :]):
            return np.array(data)
        else:
            return np.concatenate([np.atleast_1d(array) for array in data])


class PrimaryHDU(_ImageBaseHDU):

    _default_name = "PRIMARY"

    def __init__(
        self,
        data=None,
        header=None,
        do_not_scale_image_data=False,
        ignore_blank=False,
        uint=True,
        scale_back=None,
    ):
        super().__init__(
            data=data,
            header=header,
            do_not_scale_image_data=do_not_scale_image_data,
            uint=uint,
            ignore_blank=ignore_blank,
            scale_back=scale_back,
        )

        if header is None:
            dim = self._header["NAXIS"]
            if dim == 0:
                dim = ""
            self._header.set("EXTEND", True, after="NAXIS" + str(dim))

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        return (
            card.keyword == "SIMPLE"
            and ("GROUPS" not in header or header["GROUPS"] != True)  # noqa: E712
            and card.value
        )

    def update_header(self):
        super().update_header()

        if "EXTEND" in self._header:
            if len(self._axes):
                after = "NAXIS" + str(len(self._axes))
            else:
                after = "NAXIS"
            self._header.set("EXTEND", after=after)

    def _verify(self, option="warn"):
        errs = super()._verify(option=option)

        if "EXTEND" in self._header:
            naxis = self._header.get("NAXIS", 0)
            self.req_cards(
                "EXTEND", naxis + 3, lambda v: isinstance(v, bool), True, option, errs
            )
        return errs


class ImageHDU(_ImageBaseHDU, ExtensionHDU):

    _extension = "IMAGE"

    def __init__(
        self,
        data=None,
        header=None,
        name=None,
        do_not_scale_image_data=False,
        uint=True,
        scale_back=None,
        ver=None,
    ):

        super().__init__(
            data=data,
            header=header,
            name=name,
            do_not_scale_image_data=do_not_scale_image_data,
            uint=uint,
            scale_back=scale_back,
            ver=ver,
        )

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()
        return card.keyword == "XTENSION" and xtension == cls._extension

    def _verify(self, option="warn"):
        errs = super()._verify(option=option)
        naxis = self._header.get("NAXIS", 0)
        self.req_cards(
            "PCOUNT", naxis + 3, lambda v: (_is_int(v) and v == 0), 0, option, errs
        )
        return errs


class _IndexInfo:
    def __init__(self, indx, naxis):
        if _is_int(indx):
            if indx < 0:
                indx = indx + naxis
            if 0 <= indx < naxis:
                self.npts = 1
                self.offset = indx
                self.contiguous = True
            else:
                raise IndexError(f"Index {indx} out of range.")
        elif isinstance(indx, slice):
            start, stop, step = indx.indices(naxis)
            self.npts = (stop - start) // step
            self.offset = start
            self.contiguous = step == 1
        elif isiterable(indx):
            self.npts = len(indx)
            self.offset = 0
            self.contiguous = False
        else:
            raise IndexError(f"Illegal index {indx}")
