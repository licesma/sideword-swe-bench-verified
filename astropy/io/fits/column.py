
import copy
import numbers
import operator
import re
import sys
import warnings
import weakref
from collections import OrderedDict
from contextlib import suppress
from functools import reduce

import numpy as np
from numpy import char as chararray

from astropy.utils import indent, isiterable, lazyproperty
from astropy.utils.exceptions import AstropyUserWarning

from .card import CARD_LENGTH, Card
from .util import NotifierMixin, _convert_array, _is_int, cmp, encode_ascii, pairwise
from .verify import VerifyError, VerifyWarning

__all__ = ["Column", "ColDefs", "Delayed"]


FITS2NUMPY = {
    "L": "i1",
    "B": "u1",
    "I": "i2",
    "J": "i4",
    "K": "i8",
    "E": "f4",
    "D": "f8",
    "C": "c8",
    "M": "c16",
    "A": "a",
}

NUMPY2FITS = {val: key for key, val in FITS2NUMPY.items()}
NUMPY2FITS["b1"] = "L"
NUMPY2FITS["u2"] = "I"
NUMPY2FITS["u4"] = "J"
NUMPY2FITS["u8"] = "K"
NUMPY2FITS["f2"] = "E"

FORMATORDER = ["L", "B", "I", "J", "K", "D", "M", "A"]

FITSUPCONVERTERS = {"E": "D", "C": "M"}

ASCII2NUMPY = {"A": "a", "I": "i4", "J": "i8", "F": "f8", "E": "f8", "D": "f8"}

ASCII2STR = {"A": "", "I": "d", "J": "d", "F": "f", "E": "E", "D": "E"}

ASCII_DEFAULT_WIDTHS = {
    "A": (1, 0),
    "I": (10, 0),
    "J": (15, 0),
    "E": (15, 7),
    "F": (16, 7),
    "D": (25, 17),
}

TDISP_RE_DICT = {}
TDISP_RE_DICT["F"] = re.compile(
    r"(?:(?P<formatc>[F])(?:(?P<width>[0-9]+)\.{1}(?P<precision>[0-9])+)+)|"
)
TDISP_RE_DICT["A"] = TDISP_RE_DICT["L"] = re.compile(
    r"(?:(?P<formatc>[AL])(?P<width>[0-9]+)+)|"
)
TDISP_RE_DICT["I"] = TDISP_RE_DICT["B"] = TDISP_RE_DICT["O"] = TDISP_RE_DICT[
    "Z"
] = re.compile(
    r"(?:(?P<formatc>[IBOZ])(?:(?P<width>[0-9]+)"
    r"(?:\.{0,1}(?P<precision>[0-9]+))?))|"
)
TDISP_RE_DICT["E"] = TDISP_RE_DICT["G"] = TDISP_RE_DICT["D"] = re.compile(
    r"(?:(?P<formatc>[EGD])(?:(?P<width>[0-9]+)\."
    r"(?P<precision>[0-9]+))+)"
    r"(?:E{0,1}(?P<exponential>[0-9]+)?)|"
)
TDISP_RE_DICT["EN"] = TDISP_RE_DICT["ES"] = re.compile(
    r"(?:(?P<formatc>E[NS])(?:(?P<width>[0-9]+)\.{1}(?P<precision>[0-9])+)+)"
)

TDISP_FMT_DICT = {
    "I": "{{:{width}d}}",
    "B": "{{:{width}b}}",
    "O": "{{:{width}o}}",
    "Z": "{{:{width}x}}",
    "F": "{{:{width}.{precision}f}}",
    "G": "{{:{width}.{precision}g}}",
}
TDISP_FMT_DICT["A"] = TDISP_FMT_DICT["L"] = "{{:>{width}}}"
TDISP_FMT_DICT["E"] = TDISP_FMT_DICT["D"] = TDISP_FMT_DICT["EN"] = TDISP_FMT_DICT[
    "ES"
] = "{{:{width}.{precision}e}}"

KEYWORD_NAMES = (
    "TTYPE",
    "TFORM",
    "TUNIT",
    "TNULL",
    "TSCAL",
    "TZERO",
    "TDISP",
    "TBCOL",
    "TDIM",
    "TCTYP",
    "TCUNI",
    "TCRPX",
    "TCRVL",
    "TCDLT",
    "TRPOS",
)
KEYWORD_ATTRIBUTES = (
    "name",
    "format",
    "unit",
    "null",
    "bscale",
    "bzero",
    "disp",
    "start",
    "dim",
    "coord_type",
    "coord_unit",
    "coord_ref_point",
    "coord_ref_value",
    "coord_inc",
    "time_ref_pos",
)
"""This is a list of the attributes that can be set on `Column` objects."""


KEYWORD_TO_ATTRIBUTE = OrderedDict(zip(KEYWORD_NAMES, KEYWORD_ATTRIBUTES))

ATTRIBUTE_TO_KEYWORD = OrderedDict(zip(KEYWORD_ATTRIBUTES, KEYWORD_NAMES))



TFORMAT_RE = re.compile(
    r"(?P<repeat>^[0-9]*)(?P<format>[LXBIJKAEDCMPQ])(?P<option>[!-~]*)", re.I
)

TFORMAT_ASCII_RE = re.compile(
    r"(?:(?P<format>[AIJ])(?P<width>[0-9]+)?)|"
    r"(?:(?P<formatf>[FED])"
    r"(?:(?P<widthf>[0-9]+)(?:\."
    r"(?P<precision>[0-9]+))?)?)"
)

TTYPE_RE = re.compile(r"[0-9a-zA-Z_]+")
"""
Regular expression for valid table column names.  See FITS Standard v3.0 section 7.2.2.
"""

TDEF_RE = re.compile(r"(?P<label>^T[A-Z]*)(?P<num>[1-9][0-9 ]*$)")

TDIM_RE = re.compile(r"\(\s*(?P<dims>(?:\d+\s*)(?:,\s*\d+\s*)*\s*)\)\s*")

ASCIITNULL = 0

DEFAULT_ASCII_TNULL = "---"


class Delayed:

    def __init__(self, hdu=None, field=None):
        self.hdu = weakref.proxy(hdu)
        self.field = field

    def __getitem__(self, key):
        return self.hdu.data[key][self.field]


class _BaseColumnFormat(str):

    def __eq__(self, other):
        if not other:
            return False

        if isinstance(other, str):
            if not isinstance(other, self.__class__):
                try:
                    other = self.__class__(other)
                except ValueError:
                    return False
        else:
            return False

        return self.canonical == other.canonical

    def __hash__(self):
        return hash(self.canonical)

    @lazyproperty
    def dtype(self):
        return np.dtype(self.recformat)

    @classmethod
    def from_column_format(cls, format):
        return cls.from_recformat(format.recformat)


class _ColumnFormat(_BaseColumnFormat):

    def __new__(cls, format):
        self = super().__new__(cls, format)
        self.repeat, self.format, self.option = _parse_tformat(format)
        self.format = self.format.upper()
        if self.format in ("P", "Q"):
            if self.format == "P":
                recformat = _FormatP.from_tform(format)
            else:
                recformat = _FormatQ.from_tform(format)
            self.p_format = recformat.format
        else:
            self.p_format = None
        return self

    @classmethod
    def from_recformat(cls, recformat):
        return cls(_convert_format(recformat, reverse=True))

    @lazyproperty
    def recformat(self):
        return _convert_format(self)

    @lazyproperty
    def canonical(self):
        if self.repeat == 1:
            repeat = ""
        else:
            repeat = str(self.repeat)

        return f"{repeat}{self.format}{self.option}"


class _AsciiColumnFormat(_BaseColumnFormat):

    def __new__(cls, format, strict=False):
        self = super().__new__(cls, format)
        self.format, self.width, self.precision = _parse_ascii_tformat(format, strict)

        if format == self.format:
            self.recformat = ASCII2NUMPY[format]

        self._pseudo_logical = False
        return self

    @classmethod
    def from_column_format(cls, format):
        inst = cls.from_recformat(format.recformat)
        if format.format == "L":
            inst._pseudo_logical = True
        return inst

    @classmethod
    def from_recformat(cls, recformat):
        return cls(_convert_ascii_format(recformat, reverse=True))

    @lazyproperty
    def recformat(self):
        return _convert_ascii_format(self)

    @lazyproperty
    def canonical(self):
        if self.format in ("E", "F", "D"):
            return f"{self.format}{self.width}.{self.precision}"

        return f"{self.format}{self.width}"


class _FormatX(str):

    def __new__(cls, repeat=1):
        nbytes = ((repeat - 1) // 8) + 1
        obj = super().__new__(cls, repr((nbytes,)) + "u1")
        obj.repeat = repeat
        return obj

    def __getnewargs__(self):
        return (self.repeat,)

    @property
    def tform(self):
        return f"{self.repeat}X"


class _FormatP(str):

    _format_re_template = (
        r"(?P<repeat>\d+)?{}(?P<dtype>[LXBIJKAEDCM])(?:\((?P<max>\d*)\))?"
    )
    _format_code = "P"
    _format_re = re.compile(_format_re_template.format(_format_code))
    _descriptor_format = "2i4"

    def __new__(cls, dtype, repeat=None, max=None):
        obj = super().__new__(cls, cls._descriptor_format)
        obj.format = NUMPY2FITS[dtype]
        obj.dtype = dtype
        obj.repeat = repeat
        obj.max = max
        return obj

    def __getnewargs__(self):
        return (self.dtype, self.repeat, self.max)

    @classmethod
    def from_tform(cls, format):
        m = cls._format_re.match(format)
        if not m or m.group("dtype") not in FITS2NUMPY:
            raise VerifyError(f"Invalid column format: {format}")
        repeat = m.group("repeat")
        array_dtype = m.group("dtype")
        max = m.group("max")
        if not max:
            max = None
        return cls(FITS2NUMPY[array_dtype], repeat=repeat, max=max)

    @property
    def tform(self):
        repeat = "" if self.repeat is None else self.repeat
        max = "" if self.max is None else self.max
        return f"{repeat}{self._format_code}{self.format}({max})"


class _FormatQ(_FormatP):

    _format_code = "Q"
    _format_re = re.compile(_FormatP._format_re_template.format(_format_code))
    _descriptor_format = "2i8"


class ColumnAttribute:

    def __init__(self, keyword):
        self._keyword = keyword
        self._validator = None

        self._attr = "_" + KEYWORD_TO_ATTRIBUTE[self._keyword]

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        else:
            return getattr(obj, self._attr)

    def __set__(self, obj, value):
        if self._validator is not None:
            self._validator(obj, value)

        old_value = getattr(obj, self._attr, None)
        setattr(obj, self._attr, value)
        obj._notify("column_attribute_changed", obj, self._attr[1:], old_value, value)

    def __call__(self, func):
        self._validator = func

        return self

    def __repr__(self):
        return f"{self.__class__.__name__}('{self._keyword}')"


class Column(NotifierMixin):

    def __init__(
        self,
        name=None,
        format=None,
        unit=None,
        null=None,
        bscale=None,
        bzero=None,
        disp=None,
        start=None,
        dim=None,
        array=None,
        ascii=None,
        coord_type=None,
        coord_unit=None,
        coord_ref_point=None,
        coord_ref_value=None,
        coord_inc=None,
        time_ref_pos=None,
    ):
        if format is None:
            raise ValueError("Must specify format to construct Column.")

        kwargs = {"ascii": ascii}
        for attr in KEYWORD_ATTRIBUTES:
            value = locals()[attr]

            if isinstance(value, Card):
                value = value.value

            kwargs[attr] = value

        valid_kwargs, invalid_kwargs = self._verify_keywords(**kwargs)

        if invalid_kwargs:
            msg = ["The following keyword arguments to Column were invalid:"]

            for val in invalid_kwargs.values():
                msg.append(indent(val[1]))

            raise VerifyError("\n".join(msg))

        for attr in KEYWORD_ATTRIBUTES:
            setattr(self, attr, valid_kwargs.get(attr))

        recformat = valid_kwargs["recformat"]

        self._dims = self.dim
        self.dim = dim

        self._pseudo_unsigned_ints = False

        if not isinstance(array, (np.ndarray, chararray.chararray, Delayed)):
            try:
                if array is not None:
                    array = np.array(array)
            except Exception:
                try:
                    itemsize = int(recformat[1:])
                    array = chararray.array(array, itemsize=itemsize)
                except ValueError:
                    if isinstance(recformat, _FormatP):
                        array = _VLF(array, dtype=recformat.dtype)
                    else:
                        raise ValueError(
                            f"Data is inconsistent with the format `{format}`."
                        )

        array = self._convert_to_valid_data_type(array)

        if isinstance(array, np.ndarray):
            self._physical_values = True
        else:
            self._physical_values = False

        self._parent_fits_rec = None
        self.array = array

    def __repr__(self):
        text = ""
        for attr in KEYWORD_ATTRIBUTES:
            value = getattr(self, attr)
            if value is not None:
                text += attr + " = " + repr(value) + "; "
        return text[:-2]

    def __eq__(self, other):
        a = (self.name.lower(), self.format)
        b = (other.name.lower(), other.format)
        return a == b

    def __hash__(self):
        return hash((self.name.lower(), self.format))

    @property
    def array(self):


        if "array" in self.__dict__:
            return self.__dict__["array"]
        elif self._parent_fits_rec is not None:
            parent = self._parent_fits_rec()
            if parent is not None:
                return parent[self.name]
        else:
            return None

    @array.setter
    def array(self, array):
        base = array
        while True:
            if hasattr(base, "_coldefs") and isinstance(base._coldefs, ColDefs):
                for col in base._coldefs:
                    if col is self and self._parent_fits_rec is None:
                        self._parent_fits_rec = weakref.ref(base)

                        if "array" in self.__dict__:
                            del self.__dict__["array"]
                        return

            if getattr(base, "base", None) is not None:
                base = base.base
            else:
                break

        self.__dict__["array"] = array

    @array.deleter
    def array(self):
        try:
            del self.__dict__["array"]
        except KeyError:
            pass

        self._parent_fits_rec = None

    @ColumnAttribute("TTYPE")
    def name(col, name):
        if name is None:
            return

        if isinstance(name, str) and not TTYPE_RE.match(name):
            warnings.warn(
                "It is strongly recommended that column names contain only "
                "upper and lower-case ASCII letters, digits, or underscores "
                "for maximum compatibility with other software "
                "(got {!r}).".format(name),
                VerifyWarning,
            )

        if not isinstance(name, str) or len(str(Card("TTYPE", name))) != CARD_LENGTH:
            raise AssertionError(
                "Column name must be a string able to fit in a single "
                "FITS card--typically this means a maximum of 68 "
                "characters, though it may be fewer if the string "
                "contains special characters like quotes."
            )

    @ColumnAttribute("TCTYP")
    def coord_type(col, coord_type):
        if coord_type is None:
            return

        if not isinstance(coord_type, str) or len(coord_type) > 8:
            raise AssertionError(
                "Coordinate/axis type must be a string of atmost 8 characters."
            )

    @ColumnAttribute("TCUNI")
    def coord_unit(col, coord_unit):
        if coord_unit is not None and not isinstance(coord_unit, str):
            raise AssertionError("Coordinate/axis unit must be a string.")

    @ColumnAttribute("TCRPX")
    def coord_ref_point(col, coord_ref_point):
        if coord_ref_point is not None and not isinstance(
            coord_ref_point, numbers.Real
        ):
            raise AssertionError(
                "Pixel coordinate of the reference point must be real floating type."
            )

    @ColumnAttribute("TCRVL")
    def coord_ref_value(col, coord_ref_value):
        if coord_ref_value is not None and not isinstance(
            coord_ref_value, numbers.Real
        ):
            raise AssertionError(
                "Coordinate value at reference point must be real floating type."
            )

    @ColumnAttribute("TCDLT")
    def coord_inc(col, coord_inc):
        if coord_inc is not None and not isinstance(coord_inc, numbers.Real):
            raise AssertionError("Coordinate increment must be real floating type.")

    @ColumnAttribute("TRPOS")
    def time_ref_pos(col, time_ref_pos):
        if time_ref_pos is not None and not isinstance(time_ref_pos, str):
            raise AssertionError("Time reference position must be a string.")

    format = ColumnAttribute("TFORM")
    unit = ColumnAttribute("TUNIT")
    null = ColumnAttribute("TNULL")
    bscale = ColumnAttribute("TSCAL")
    bzero = ColumnAttribute("TZERO")
    disp = ColumnAttribute("TDISP")
    start = ColumnAttribute("TBCOL")
    dim = ColumnAttribute("TDIM")

    @lazyproperty
    def ascii(self):
        return isinstance(self.format, _AsciiColumnFormat)

    @lazyproperty
    def dtype(self):
        return self.format.dtype

    def copy(self):
        tmp = Column(format="I")
        tmp.__dict__ = self.__dict__.copy()
        return tmp

    @staticmethod
    def _convert_format(format, cls):
        if isinstance(format, _BaseColumnFormat):
            return format, format.recformat

        if format in NUMPY2FITS:
            with suppress(VerifyError):
                recformat = format
                format = cls.from_recformat(format)

        try:
            format = cls(format)
            recformat = format.recformat
        except VerifyError:
            raise VerifyError(f"Illegal format `{format}`.")

        return format, recformat

    @classmethod
    def _verify_keywords(
        cls,
        name=None,
        format=None,
        unit=None,
        null=None,
        bscale=None,
        bzero=None,
        disp=None,
        start=None,
        dim=None,
        ascii=None,
        coord_type=None,
        coord_unit=None,
        coord_ref_point=None,
        coord_ref_value=None,
        coord_inc=None,
        time_ref_pos=None,
    ):
        valid = {}
        invalid = {}

        try:
            format, recformat = cls._determine_formats(format, start, dim, ascii)
            valid.update(format=format, recformat=recformat)
        except (ValueError, VerifyError) as err:
            msg = (
                f"Column format option (TFORMn) failed verification: {err!s} "
                "The invalid value will be ignored for the purpose of "
                "formatting the data in this column."
            )
            invalid["format"] = (format, msg)
        except AttributeError as err:
            msg = (
                "Column format option (TFORMn) must be a string with a valid "
                f"FITS table format (got {format!s}: {err!s}). "
                "The invalid value will be ignored for the purpose of "
                "formatting the data in this column."
            )
            invalid["format"] = (format, msg)

        for k, v in [
            ("name", name),
            ("unit", unit),
            ("bscale", bscale),
            ("bzero", bzero),
        ]:
            if v is not None and v != "":
                valid[k] = v

        if null is not None and null != "":
            msg = None
            if isinstance(format, _AsciiColumnFormat):
                null = str(null)
                if len(null) > format.width:
                    msg = (
                        "ASCII table null option (TNULLn) is longer than "
                        "the column's character width and will be truncated "
                        "(got {!r}).".format(null)
                    )
            else:
                tnull_formats = ("B", "I", "J", "K")

                if not _is_int(null):
                    msg = (
                        "Column null option (TNULLn) must be an integer for "
                        "binary table columns (got {!r}).  The invalid value "
                        "will be ignored for the purpose of formatting "
                        "the data in this column.".format(null)
                    )

                elif not (
                    format.format in tnull_formats
                    or (
                        format.format in ("P", "Q") and format.p_format in tnull_formats
                    )
                ):
                    msg = (
                        "Column null option (TNULLn) is invalid for binary "
                        "table columns of type {!r} (got {!r}).  The invalid "
                        "value will be ignored for the purpose of formatting "
                        "the data in this column.".format(format, null)
                    )

            if msg is None:
                valid["null"] = null
            else:
                invalid["null"] = (null, msg)

        if disp is not None and disp != "":
            msg = None
            if not isinstance(disp, str):
                msg = (
                    "Column disp option (TDISPn) must be a string (got "
                    f"{disp!r}). The invalid value will be ignored for the "
                    "purpose of formatting the data in this column."
                )

            elif isinstance(format, _AsciiColumnFormat) and disp[0].upper() == "L":
                msg = (
                    "Column disp option (TDISPn) may not use the 'L' format "
                    "with ASCII table columns.  The invalid value will be "
                    "ignored for the purpose of formatting the data in this "
                    "column."
                )

            if msg is None:
                try:
                    _parse_tdisp_format(disp)
                    valid["disp"] = disp
                except VerifyError as err:
                    msg = (
                        "Column disp option (TDISPn) failed verification: "
                        f"{err!s} The invalid value will be ignored for the "
                        "purpose of formatting the data in this column."
                    )
                    invalid["disp"] = (disp, msg)
            else:
                invalid["disp"] = (disp, msg)

        if start is not None and start != "":
            msg = None
            if not isinstance(format, _AsciiColumnFormat):
                msg = (
                    "Column start option (TBCOLn) is not allowed for binary "
                    "table columns (got {!r}).  The invalid keyword will be "
                    "ignored for the purpose of formatting the data in this "
                    "column.".format(start)
                )
            else:
                try:
                    start = int(start)
                except (TypeError, ValueError):
                    pass

                if not _is_int(start) or start < 1:
                    msg = (
                        "Column start option (TBCOLn) must be a positive integer "
                        "(got {!r}).  The invalid value will be ignored for the "
                        "purpose of formatting the data in this column.".format(start)
                    )

            if msg is None:
                valid["start"] = start
            else:
                invalid["start"] = (start, msg)

        if dim is not None and dim != "":
            msg = None
            dims_tuple = tuple()
            if isinstance(format, _AsciiColumnFormat):
                msg = (
                    "Column dim option (TDIMn) is not allowed for ASCII table "
                    "columns (got {!r}).  The invalid keyword will be ignored "
                    "for the purpose of formatting this column.".format(dim)
                )

            elif isinstance(dim, str):
                dims_tuple = _parse_tdim(dim)
            elif isinstance(dim, tuple):
                dims_tuple = dim
            else:
                msg = (
                    "`dim` argument must be a string containing a valid value "
                    "for the TDIMn header keyword associated with this column, "
                    "or a tuple containing the C-order dimensions for the "
                    "column.  The invalid value will be ignored for the purpose "
                    "of formatting this column."
                )

            if dims_tuple:
                if isinstance(recformat, _FormatP):
                    msg = None
                elif reduce(operator.mul, dims_tuple) > format.repeat:
                    msg = (
                        "The repeat count of the column format {!r} for column {!r} "
                        "is fewer than the number of elements per the TDIM "
                        "argument {!r}.  The invalid TDIMn value will be ignored "
                        "for the purpose of formatting this column.".format(
                            name, format, dim
                        )
                    )

            if msg is None:
                valid["dim"] = dims_tuple
            else:
                invalid["dim"] = (dim, msg)

        if coord_type is not None and coord_type != "":
            msg = None
            if not isinstance(coord_type, str):
                msg = (
                    "Coordinate/axis type option (TCTYPn) must be a string "
                    "(got {!r}). The invalid keyword will be ignored for the "
                    "purpose of formatting this column.".format(coord_type)
                )
            elif len(coord_type) > 8:
                msg = (
                    "Coordinate/axis type option (TCTYPn) must be a string "
                    "of atmost 8 characters (got {!r}). The invalid keyword "
                    "will be ignored for the purpose of formatting this "
                    "column.".format(coord_type)
                )

            if msg is None:
                valid["coord_type"] = coord_type
            else:
                invalid["coord_type"] = (coord_type, msg)

        if coord_unit is not None and coord_unit != "":
            msg = None
            if not isinstance(coord_unit, str):
                msg = (
                    "Coordinate/axis unit option (TCUNIn) must be a string "
                    "(got {!r}). The invalid keyword will be ignored for the "
                    "purpose of formatting this column.".format(coord_unit)
                )

            if msg is None:
                valid["coord_unit"] = coord_unit
            else:
                invalid["coord_unit"] = (coord_unit, msg)

        for k, v in [
            ("coord_ref_point", coord_ref_point),
            ("coord_ref_value", coord_ref_value),
            ("coord_inc", coord_inc),
        ]:
            if v is not None and v != "":
                msg = None
                if not isinstance(v, numbers.Real):
                    msg = (
                        "Column {} option ({}n) must be a real floating type (got"
                        " {!r}). The invalid value will be ignored for the purpose of"
                        " formatting the data in this column.".format(
                            k, ATTRIBUTE_TO_KEYWORD[k], v
                        )
                    )

                if msg is None:
                    valid[k] = v
                else:
                    invalid[k] = (v, msg)

        if time_ref_pos is not None and time_ref_pos != "":
            msg = None
            if not isinstance(time_ref_pos, str):
                msg = (
                    "Time coordinate reference position option (TRPOSn) must be "
                    "a string (got {!r}). The invalid keyword will be ignored for "
                    "the purpose of formatting this column.".format(time_ref_pos)
                )

            if msg is None:
                valid["time_ref_pos"] = time_ref_pos
            else:
                invalid["time_ref_pos"] = (time_ref_pos, msg)

        return valid, invalid

    @classmethod
    def _determine_formats(cls, format, start, dim, ascii):
        if isinstance(format, np.dtype):
            format, _, _ = _dtype_to_recformat(format)

        if ascii is None and not isinstance(format, _BaseColumnFormat):
            format, recformat = cls._guess_format(format, start, dim)
        elif not ascii and not isinstance(format, _BaseColumnFormat):
            format, recformat = cls._convert_format(format, _ColumnFormat)
        elif ascii and not isinstance(format, _AsciiColumnFormat):
            format, recformat = cls._convert_format(format, _AsciiColumnFormat)
        else:
            recformat = format.recformat

        return format, recformat

    @classmethod
    def _guess_format(cls, format, start, dim):
        if start and dim:
            raise ValueError(
                "Columns cannot have both a start (TCOLn) and dim "
                "(TDIMn) option, since the former is only applies to "
                "ASCII tables, and the latter is only valid for binary tables."
            )
        elif start:
            guess_format = _AsciiColumnFormat
        elif dim:
            guess_format = _ColumnFormat
        else:
            with suppress(VerifyError):
                format = _AsciiColumnFormat(format, strict=True)

            guess_format = _ColumnFormat

        try:
            format, recformat = cls._convert_format(format, guess_format)
        except VerifyError:
            guess_format = (
                _AsciiColumnFormat if guess_format is _ColumnFormat else _ColumnFormat
            )
            format, recformat = cls._convert_format(format, guess_format)

        return format, recformat

    def _convert_to_valid_data_type(self, array):
        if isinstance(array, Delayed):
            return array
        elif array is None:
            return array
        else:
            format = self.format
            dims = self._dims
            if dims and format.format not in "PQ":
                shape = dims[:-1] if "A" in format else dims
                shape = (len(array),) + shape
                array = array.reshape(shape)

            if "P" in format or "Q" in format:
                return array
            elif "A" in format:
                if array.dtype.char in "SU":
                    if dims:
                        fsize = dims[-1]
                    else:
                        fsize = np.dtype(format.recformat).itemsize
                    return chararray.array(array, itemsize=fsize, copy=False)
                else:
                    return _convert_array(array, np.dtype(format.recformat))
            elif "L" in format:
                if array.dtype == np.dtype("bool"):
                    return np.where(array == np.False_, ord("F"), ord("T"))
                else:
                    return np.where(array == 0, ord("F"), ord("T"))
            elif "X" in format:
                return _convert_array(array, np.dtype("uint8"))
            else:
                numpy_format = array.dtype.byteorder + format.recformat

                bzeros = {
                    2: np.uint16(2**15),
                    4: np.uint32(2**31),
                    8: np.uint64(2**63),
                }
                if (
                    array.dtype.kind == "u"
                    and array.dtype.itemsize in bzeros
                    and self.bscale in (1, None, "")
                    and self.bzero == bzeros[array.dtype.itemsize]
                ):
                    numpy_format = numpy_format.replace("i", "u")
                    self._pseudo_unsigned_ints = True

                dtype = np.dtype(numpy_format).base

                return _convert_array(array, dtype)


class ColDefs(NotifierMixin):

    _padding_byte = "\x00"
    _col_format_cls = _ColumnFormat

    def __new__(cls, input, ascii=False):
        klass = cls

        if hasattr(input, "_columns_type") and issubclass(input._columns_type, ColDefs):
            klass = input._columns_type
        elif hasattr(input, "_col_format_cls") and issubclass(
            input._col_format_cls, _AsciiColumnFormat
        ):
            klass = _AsciiColDefs

        if ascii:
            klass = _AsciiColDefs

        return object.__new__(klass)

    def __getnewargs__(self):
        return (self._arrays,)

    def __init__(self, input, ascii=False):
        from .fitsrec import FITS_rec
        from .hdu.table import _TableBaseHDU

        if isinstance(input, ColDefs):
            self._init_from_coldefs(input)
        elif (
            isinstance(input, FITS_rec)
            and hasattr(input, "_coldefs")
            and input._coldefs
        ):
            self._init_from_coldefs(input._coldefs)
        elif isinstance(input, np.ndarray) and input.dtype.fields is not None:
            self._init_from_array(input)
        elif isiterable(input):
            self._init_from_sequence(input)
        elif isinstance(input, _TableBaseHDU):
            self._init_from_table(input)
        else:
            raise TypeError(
                "Input to ColDefs must be a table HDU, a list "
                "of Columns, or a record/field array."
            )

        for col in self.columns:
            col._add_listener(self)

    def _init_from_coldefs(self, coldefs):
        self.columns = [self._copy_column(col) for col in coldefs]

    def _init_from_sequence(self, columns):
        for idx, col in enumerate(columns):
            if not isinstance(col, Column):
                raise TypeError(f"Element {idx} in the ColDefs input is not a Column.")

        self._init_from_coldefs(columns)

    def _init_from_array(self, array):
        self.columns = []
        for idx in range(len(array.dtype)):
            cname = array.dtype.names[idx]
            ftype = array.dtype.fields[cname][0]

            if ftype.kind == "O":
                dtypes = {np.array(array[cname][i]).dtype for i in range(len(array))}
                if (len(dtypes) > 1) or (np.dtype("O") in dtypes):
                    raise TypeError(
                        f"Column '{cname}' contains unsupported object types or "
                        f"mixed types: {dtypes}"
                    )
                ftype = dtypes.pop()
                format = self._col_format_cls.from_recformat(ftype)
                format = f"P{format}()"
            else:
                format = self._col_format_cls.from_recformat(ftype)

            dim = array.dtype[idx].shape[::-1]
            if dim and (len(dim) > 0 or "A" in format):
                if "A" in format:
                    dimel = int(re.findall("[0-9]+", str(ftype.subdtype[0]))[0])
                    dim = (dimel,) + dim
                dim = "(" + ",".join(str(d) for d in dim) + ")"
            else:
                dim = None

            bzero = None
            if ftype.base.kind == "u":
                if "I" in format:
                    bzero = np.uint16(2**15)
                elif "J" in format:
                    bzero = np.uint32(2**31)
                elif "K" in format:
                    bzero = np.uint64(2**63)

            c = Column(
                name=cname,
                format=format,
                array=array.view(np.ndarray)[cname],
                bzero=bzero,
                dim=dim,
            )
            self.columns.append(c)

    def _init_from_table(self, table):
        hdr = table._header
        nfields = hdr["TFIELDS"]

        col_keywords = [{} for i in range(nfields)]
        for keyword in hdr:
            key = TDEF_RE.match(keyword)
            try:
                label = key.group("label")
            except Exception:
                continue
            if label in KEYWORD_NAMES:
                col = int(key.group("num"))
                if 0 < col <= nfields:
                    attr = KEYWORD_TO_ATTRIBUTE[label]
                    value = hdr[keyword]
                    if attr == "format":
                        value = self._col_format_cls(value)
                    col_keywords[col - 1][attr] = value

        for idx, kwargs in enumerate(col_keywords):
            valid_kwargs, invalid_kwargs = Column._verify_keywords(**kwargs)
            for val in invalid_kwargs.values():
                warnings.warn(
                    f"Invalid keyword for column {idx + 1}: {val[1]}", VerifyWarning
                )
            del valid_kwargs["recformat"]
            if "dim" in valid_kwargs:
                valid_kwargs["dim"] = kwargs["dim"]
            col_keywords[idx] = valid_kwargs

        for col in range(nfields):
            col_keywords[col]["array"] = Delayed(table, col)

        self.columns = [Column(**attrs) for attrs in col_keywords]

        self._add_listener(table)

    def __copy__(self):
        return self.__class__(self)

    def __deepcopy__(self, memo):
        return self.__class__([copy.deepcopy(c, memo) for c in self.columns])

    def _copy_column(self, column):
        if isinstance(column.format, self._col_format_cls):
            return column.copy()

        new_column = column.copy()

        new_column.format = self._col_format_cls.from_column_format(column.format)

        if not isinstance(new_column.format, _AsciiColumnFormat):
            new_column.start = None
            if new_column.null is not None:
                new_column.null = None
        else:
            if new_column.null is not None:
                new_column.null = DEFAULT_ASCII_TNULL
            if new_column.disp is not None and new_column.disp.upper().startswith("L"):
                new_column.disp = None

        return new_column

    def __getattr__(self, name):
        cname = name[:-1]
        if cname in KEYWORD_ATTRIBUTES and name[-1] == "s":
            attr = []
            for col in self.columns:
                val = getattr(col, cname)
                attr.append(val if val is not None else "")
            return attr
        raise AttributeError(name)

    @lazyproperty
    def dtype(self):
        formats = []
        offsets = [0]

        for format_, dim in zip(self.formats, self._dims):
            dt = format_.dtype

            if len(offsets) < len(self.formats):
                offsets.append(offsets[-1] + dt.itemsize)

            if dim and format_.format not in "PQ":
                if format_.format == "A":
                    dt = np.dtype((dt.char + str(dim[-1]), dim[:-1]))
                else:
                    dt = np.dtype((dt.base, dim))

            formats.append(dt)

        return np.dtype({"names": self.names, "formats": formats, "offsets": offsets})

    @lazyproperty
    def names(self):
        return [col.name for col in self.columns]

    @lazyproperty
    def formats(self):
        return [col.format for col in self.columns]

    @lazyproperty
    def _arrays(self):
        return [col.array for col in self.columns]

    @lazyproperty
    def _recformats(self):
        return [fmt.recformat for fmt in self.formats]

    @lazyproperty
    def _dims(self):
        return [col._dims for col in self.columns]

    def __getitem__(self, key):
        if isinstance(key, str):
            key = _get_index(self.names, key)

        x = self.columns[key]
        if _is_int(key):
            return x
        else:
            return ColDefs(x)

    def __len__(self):
        return len(self.columns)

    def __repr__(self):
        rep = "ColDefs("
        if hasattr(self, "columns") and self.columns:
            rep += "\n    "
            rep += "\n    ".join([repr(c) for c in self.columns])
            rep += "\n"
        rep += ")"
        return rep

    def __add__(self, other, option="left"):
        if isinstance(other, Column):
            b = [other]
        elif isinstance(other, ColDefs):
            b = list(other.columns)
        else:
            raise TypeError("Wrong type of input.")
        if option == "left":
            tmp = list(self.columns) + b
        else:
            tmp = b + list(self.columns)
        return ColDefs(tmp)

    def __radd__(self, other):
        return self.__add__(other, "right")

    def __sub__(self, other):
        if not isinstance(other, (list, tuple)):
            other = [other]
        _other = [_get_index(self.names, key) for key in other]
        indx = list(range(len(self)))
        for x in _other:
            indx.remove(x)
        tmp = [self[i] for i in indx]
        return ColDefs(tmp)

    def _update_column_attribute_changed(self, column, attr, old_value, new_value):
        idx = 0
        for idx, col in enumerate(self.columns):
            if col is column:
                break

        if attr == "name":
            del self.names
        elif attr == "format":
            del self.formats

        self._notify(
            "column_attribute_changed", column, idx, attr, old_value, new_value
        )

    def add_col(self, column):
        if not isinstance(column, Column):
            raise AssertionError

        self._notify("load_data")

        self._arrays.append(column.array)
        del self.dtype
        del self._recformats
        del self._dims
        del self.names
        del self.formats

        self.columns.append(column)

        column._add_listener(self)

        self._notify("column_added", self, column)
        return self

    def del_col(self, col_name):
        self._notify("load_data")

        indx = _get_index(self.names, col_name)
        col = self.columns[indx]

        del self._arrays[indx]
        del self.dtype
        del self._recformats
        del self._dims
        del self.names
        del self.formats

        del self.columns[indx]

        col._remove_listener(self)

        self._notify("column_removed", self, indx)
        return self

    def change_attrib(self, col_name, attrib, new_value):
        setattr(self[col_name], attrib, new_value)

    def change_name(self, col_name, new_name):
        if new_name != col_name and new_name in self.names:
            raise ValueError(f"New name {new_name} already exists.")
        else:
            self.change_attrib(col_name, "name", new_name)

    def change_unit(self, col_name, new_unit):
        self.change_attrib(col_name, "unit", new_unit)

    def info(self, attrib="all", output=None):
        if output is None:
            output = sys.stdout

        if attrib.strip().lower() in ["all", ""]:
            lst = KEYWORD_ATTRIBUTES
        else:
            lst = attrib.split(",")
            for idx in range(len(lst)):
                lst[idx] = lst[idx].strip().lower()
                if lst[idx][-1] == "s":
                    lst[idx] = list[idx][:-1]

        ret = {}

        for attr in lst:
            if output:
                if attr not in KEYWORD_ATTRIBUTES:
                    output.write(
                        f"'{attr}' is not an attribute of the column definitions.\n"
                    )
                    continue
                output.write(f"{attr}:\n")
                output.write(f"    {getattr(self, attr + 's')}\n")
            else:
                ret[attr] = getattr(self, attr + "s")

        if not output:
            return ret


class _AsciiColDefs(ColDefs):

    _padding_byte = " "
    _col_format_cls = _AsciiColumnFormat

    def __init__(self, input, ascii=True):
        super().__init__(input)

        if not isinstance(input, _AsciiColDefs):
            self._update_field_metrics()
        else:
            for idx, s in enumerate(input.starts):
                self.columns[idx].start = s

            self._spans = input.spans
            self._width = input._width

    @lazyproperty
    def dtype(self):
        dtype = {}

        for j in range(len(self)):
            data_type = "S" + str(self.spans[j])
            dtype[self.names[j]] = (data_type, self.starts[j] - 1)

        return np.dtype(dtype)

    @property
    def spans(self):
        return self._spans

    @lazyproperty
    def _recformats(self):
        if len(self) == 1:
            widths = []
        else:
            widths = [y - x for x, y in pairwise(self.starts)]

        widths.append(self._width - self.starts[-1] + 1)
        return ["a" + str(w) for w in widths]

    def add_col(self, column):
        super().add_col(column)
        self._update_field_metrics()

    def del_col(self, col_name):
        super().del_col(col_name)
        self._update_field_metrics()

    def _update_field_metrics(self):
        spans = [0] * len(self.columns)
        end_col = 0
        for idx, col in enumerate(self.columns):
            width = col.format.width

            if not col.start:
                col.start = end_col + 1
            end_col = col.start + width - 1
            spans[idx] = width

        self._spans = spans
        self._width = end_col




class _VLF(np.ndarray):

    def __new__(cls, input, dtype="a"):
        if dtype == "a":
            try:
                input = [chararray.array(x, itemsize=1) for x in input]
            except Exception:
                raise ValueError(f"Inconsistent input data array: {input}")

        a = np.array(input, dtype=object)
        self = np.ndarray.__new__(cls, shape=(len(input),), buffer=a, dtype=object)
        self.max = 0
        self.element_dtype = dtype
        return self

    def __array_finalize__(self, obj):
        if obj is None:
            return
        self.max = obj.max
        self.element_dtype = obj.element_dtype

    def __setitem__(self, key, value):
        if isinstance(value, np.ndarray) and value.dtype == self.dtype:
            pass
        elif isinstance(value, chararray.chararray) and value.itemsize == 1:
            pass
        elif self.element_dtype == "a":
            value = chararray.array(value, itemsize=1)
        else:
            value = np.array(value, dtype=self.element_dtype)
        np.ndarray.__setitem__(self, key, value)
        nelem = value.shape
        len_value = np.prod(nelem)
        self.max = max(self.max, len_value)

    def tolist(self):
        return [list(item) for item in super().tolist()]


def _get_index(names, key):
    if _is_int(key):
        indx = int(key)
    elif isinstance(key, str):
        try:
            indx = names.index(key.rstrip())
        except ValueError:
            _key = key.lower().rstrip()
            names = [n.lower().rstrip() for n in names]
            count = names.count(_key)
            if count == 1:
                indx = names.index(_key)
            elif count == 0:
                raise KeyError(f"Key '{key}' does not exist.")
            else:
                raise KeyError(f"Ambiguous key name '{key}'.")
    else:
        raise KeyError(f"Illegal key '{key!r}'.")

    return indx


def _unwrapx(input, output, repeat):
    pow2 = np.array([128, 64, 32, 16, 8, 4, 2, 1], dtype="uint8")
    nbytes = ((repeat - 1) // 8) + 1
    for i in range(nbytes):
        _min = i * 8
        _max = min((i + 1) * 8, repeat)
        for j in range(_min, _max):
            output[..., j] = np.bitwise_and(input[..., i], pow2[j - i * 8])


def _wrapx(input, output, repeat):
    output[...] = 0
    nbytes = ((repeat - 1) // 8) + 1
    unused = nbytes * 8 - repeat
    for i in range(nbytes):
        _min = i * 8
        _max = min((i + 1) * 8, repeat)
        for j in range(_min, _max):
            if j != _min:
                np.left_shift(output[..., i], 1, output[..., i])
            np.add(output[..., i], input[..., j], output[..., i])

    np.left_shift(output[..., i], unused, output[..., i])


def _makep(array, descr_output, format, nrows=None):

    _offset = 0

    if not nrows:
        nrows = len(array)

    data_output = _VLF([None] * nrows, dtype=format.dtype)

    if format.dtype == "a":
        _nbytes = 1
    else:
        _nbytes = np.array([], dtype=format.dtype).itemsize

    for idx in range(nrows):
        if idx < len(array):
            rowval = array[idx]
        else:
            if format.dtype == "a":
                rowval = " " * data_output.max
            else:
                rowval = [0] * data_output.max
        if format.dtype == "a":
            data_output[idx] = chararray.array(encode_ascii(rowval), itemsize=1)
        else:
            data_output[idx] = np.array(rowval, dtype=format.dtype)

        nelem = data_output[idx].shape
        descr_output[idx, 0] = np.prod(nelem)
        descr_output[idx, 1] = _offset
        _offset += descr_output[idx, 0] * _nbytes

    return data_output


def _parse_tformat(tform):
    try:
        (repeat, format, option) = TFORMAT_RE.match(tform.strip()).groups()
    except Exception:
        raise VerifyError(f"Format {tform!r} is not recognized.")

    if repeat == "":
        repeat = 1
    else:
        repeat = int(repeat)

    return (repeat, format.upper(), option)


def _parse_ascii_tformat(tform, strict=False):
    match = TFORMAT_ASCII_RE.match(tform.strip())
    if not match:
        raise VerifyError(f"Format {tform!r} is not recognized.")

    format = match.group("format")
    if format is None:
        format = match.group("formatf").upper()
        width = match.group("widthf")
        precision = match.group("precision")
        if width is None or precision is None:
            if strict:
                raise VerifyError(
                    "Format {!r} is not unambiguously an ASCII table format."
                )
            else:
                width = 0 if width is None else width
                precision = 1 if precision is None else precision
    else:
        format = format.upper()
        width = match.group("width")
        if width is None:
            if strict:
                raise VerifyError(
                    "Format {!r} is not unambiguously an ASCII table format."
                )
            else:
                width = 0
        precision = 0

    def convert_int(val):
        msg = (
            "Format {!r} is not valid--field width and decimal precision "
            "must be integers."
        )
        try:
            val = int(val)
        except (ValueError, TypeError):
            raise VerifyError(msg.format(tform))

        return val

    if width and precision:
        width, precision = convert_int(width), convert_int(precision)
    elif width:
        width = convert_int(width)
    else:
        width, precision = ASCII_DEFAULT_WIDTHS[format]

    if width <= 0:
        raise VerifyError(
            f"Format {tform!r} not valid--field width must be a positive integeter."
        )

    if precision >= width:
        raise VerifyError(
            f"Format {tform!r} not valid--the number of decimal digits "
            f"must be less than the format's total width {width}."
        )

    return format, width, precision


def _parse_tdim(tdim):
    m = tdim and TDIM_RE.match(tdim)
    if m:
        dims = m.group("dims")
        return tuple(int(d.strip()) for d in dims.split(","))[::-1]

    return tuple()


def _scalar_to_format(value):
    for type_ in (int, float, complex):
        try:
            value = type_(value)
            break
        except ValueError:
            continue

    numpy_dtype_str = np.min_scalar_type(value).str
    numpy_dtype_str = numpy_dtype_str[1:]

    try:
        fits_format = NUMPY2FITS[numpy_dtype_str]
        return FITSUPCONVERTERS.get(fits_format, fits_format)
    except KeyError:
        return "A" + str(len(value))


def _cmp_recformats(f1, f2):
    if f1[0] == "a" and f2[0] == "a":
        return cmp(int(f1[1:]), int(f2[1:]))
    else:
        f1, f2 = NUMPY2FITS[f1], NUMPY2FITS[f2]
        return cmp(FORMATORDER.index(f1), FORMATORDER.index(f2))


def _convert_fits2record(format):
    repeat, dtype, option = _parse_tformat(format)

    if dtype in FITS2NUMPY:
        if dtype == "A":
            output_format = FITS2NUMPY[dtype] + str(repeat)
            if format.lstrip()[0] == "A" and option != "":
                output_format = FITS2NUMPY[dtype] + str(int(option))
        else:
            repeat_str = ""
            if repeat != 1:
                repeat_str = str(repeat)
            output_format = repeat_str + FITS2NUMPY[dtype]

    elif dtype == "X":
        output_format = _FormatX(repeat)
    elif dtype == "P":
        output_format = _FormatP.from_tform(format)
    elif dtype == "Q":
        output_format = _FormatQ.from_tform(format)
    elif dtype == "F":
        output_format = "f8"
    else:
        raise ValueError(f"Illegal format `{format}`.")

    return output_format


def _convert_record2fits(format):
    recformat, kind, dtype = _dtype_to_recformat(format)
    shape = dtype.shape
    itemsize = dtype.base.itemsize
    if dtype.char == "U" or (
        dtype.subdtype is not None and dtype.subdtype[0].char == "U"
    ):
        itemsize = itemsize // 4

    option = str(itemsize)

    ndims = len(shape)
    repeat = 1
    if ndims > 0:
        nel = np.array(shape, dtype="i8").prod()
        if nel > 1:
            repeat = nel

    if kind == "a":

        ntot = int(repeat) * int(option)

        output_format = str(ntot) + "A"
    elif recformat in NUMPY2FITS:
        if repeat != 1:
            repeat = str(repeat)
        else:
            repeat = ""
        output_format = repeat + NUMPY2FITS[recformat]
    else:
        raise ValueError(f"Illegal format `{format}`.")

    return output_format


def _dtype_to_recformat(dtype):
    if not isinstance(dtype, np.dtype):
        dtype = np.dtype(dtype)

    kind = dtype.base.kind

    if kind in ("U", "S"):
        recformat = kind = "a"
    else:
        itemsize = dtype.base.itemsize
        recformat = kind + str(itemsize)

    return recformat, kind, dtype


def _convert_format(format, reverse=False):
    if reverse:
        return _convert_record2fits(format)
    else:
        return _convert_fits2record(format)


def _convert_ascii_format(format, reverse=False):
    if reverse:
        recformat, kind, dtype = _dtype_to_recformat(format)
        itemsize = dtype.itemsize

        if kind == "a":
            return "A" + str(itemsize)
        elif NUMPY2FITS.get(recformat) == "L":
            return "A1"
        elif kind == "i":
            width = 1 + len(str(2 ** (itemsize * 8)))
            width = max(width, ASCII_DEFAULT_WIDTHS["I"][0])
            return "I" + str(width)
        elif kind == "f":
            if itemsize >= 8:
                format = "D"
            else:
                format = "E"
            width = ".".join(str(w) for w in ASCII_DEFAULT_WIDTHS[format])
            return format + width
    else:
        format, width, precision = _parse_ascii_tformat(format)

        recformat = ASCII2NUMPY[format]

        if format == "I":
            if width <= 4:
                recformat = "i2"
            elif width > 9:
                recformat = "i8"
        elif format == "A":
            recformat += str(width)

        return recformat


def _parse_tdisp_format(tdisp):
    tdisp = tdisp.strip()
    fmt_key = (
        tdisp[0]
        if tdisp[0] != "E" or (len(tdisp) > 1 and tdisp[1] not in "NS")
        else tdisp[:2]
    )
    try:
        tdisp_re = TDISP_RE_DICT[fmt_key]
    except KeyError:
        raise VerifyError(f"Format {tdisp} is not recognized.")

    match = tdisp_re.match(tdisp.strip())
    if not match or match.group("formatc") is None:
        raise VerifyError(f"Format {tdisp} is not recognized.")

    formatc = match.group("formatc")
    width = match.group("width")
    precision = None
    exponential = None

    if tdisp[0] in ("I", "B", "O", "Z", "F", "E", "G", "D"):
        precision = match.group("precision")
        if precision is None:
            precision = 1
    if tdisp[0] in ("E", "D", "G") and tdisp[1] not in ("N", "S"):
        exponential = match.group("exponential")
        if exponential is None:
            exponential = 1

    return formatc, width, precision, exponential


def _fortran_to_python_format(tdisp):
    format_type, width, precision, exponential = _parse_tdisp_format(tdisp)

    try:
        fmt = TDISP_FMT_DICT[format_type]
        return fmt.format(width=width, precision=precision)

    except KeyError:
        raise VerifyError(f"Format {format_type} is not recognized.")


def python_to_tdisp(format_string, logical_dtype=False):
    fmt_to_tdisp = {
        "a": "A",
        "s": "A",
        "d": "I",
        "b": "B",
        "o": "O",
        "x": "Z",
        "X": "Z",
        "f": "F",
        "F": "F",
        "g": "G",
        "G": "G",
        "e": "E",
        "E": "E",
    }

    if format_string in [None, "", "{}"]:
        return None

    if format_string[0] == "{" and format_string != "{}":
        fmt_str = format_string.lstrip("{:").rstrip("}")
    elif format_string[0] == "%":
        fmt_str = format_string.lstrip("%")
    else:
        fmt_str = format_string

    precision, sep = "", ""

    if fmt_str[-1].isdigit() and fmt_str[0] == ">" and fmt_str[1] != "0":
        ftype = fmt_to_tdisp["a"]
        width = fmt_str[1:]

    elif fmt_str[-1] == "s" and fmt_str != "s":
        ftype = fmt_to_tdisp["a"]
        width = fmt_str[:-1].lstrip("0")

    elif fmt_str[-1].isalpha() and len(fmt_str) > 1 and fmt_str[0] != "0":
        ftype = fmt_to_tdisp[fmt_str[-1]]
        fmt_str = fmt_str[:-1]

        if "." in fmt_str:
            width, precision = fmt_str.split(".")
            sep = "."
            if width == "":
                key = ftype if ftype != "G" else "F"
                width = str(
                    int(precision)
                    + (ASCII_DEFAULT_WIDTHS[key][0] - ASCII_DEFAULT_WIDTHS[key][1])
                )
        else:
            width = fmt_str

    else:
        warnings.warn(
            f"Format {format_string} cannot be mapped to the accepted TDISPn "
            "keyword values.  Format will not be moved into TDISPn keyword.",
            AstropyUserWarning,
        )
        return None

    if logical_dtype:
        ftype = "L"

    return ftype + width + sep + precision
