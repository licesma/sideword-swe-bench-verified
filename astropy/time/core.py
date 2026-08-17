
import copy
import enum
import operator
import os
import threading
from datetime import date, datetime, timedelta
from time import strftime
from warnings import warn

import erfa
import numpy as np

from astropy import constants as const
from astropy import units as u
from astropy.extern import _strptime
from astropy.units import UnitConversionError
from astropy.utils import ShapedLikeNDArray
from astropy.utils.data_info import MixinInfo, data_info_factory
from astropy.utils.exceptions import AstropyDeprecationWarning, AstropyWarning

from .formats import TimeFromEpoch  # noqa: F401
from .formats import (
    TIME_DELTA_FORMATS,
    TIME_FORMATS,
    TimeAstropyTime,
    TimeDatetime,
    TimeJD,
    TimeUnique,
)
from .time_helper.function_helpers import CUSTOM_FUNCTIONS, UNSUPPORTED_FUNCTIONS
from .utils import day_frac

__all__ = [
    "TimeBase",
    "Time",
    "TimeDelta",
    "TimeInfo",
    "TimeInfoBase",
    "update_leap_seconds",
    "TIME_SCALES",
    "STANDARD_TIME_SCALES",
    "TIME_DELTA_SCALES",
    "ScaleValueError",
    "OperandTypeError",
    "TimeDeltaMissingUnitWarning",
]


STANDARD_TIME_SCALES = ("tai", "tcb", "tcg", "tdb", "tt", "ut1", "utc")
LOCAL_SCALES = ("local",)
TIME_TYPES = {
    scale: scales for scales in (STANDARD_TIME_SCALES, LOCAL_SCALES) for scale in scales
}
TIME_SCALES = STANDARD_TIME_SCALES + LOCAL_SCALES
MULTI_HOPS = {
    ("tai", "tcb"): ("tt", "tdb"),
    ("tai", "tcg"): ("tt",),
    ("tai", "ut1"): ("utc",),
    ("tai", "tdb"): ("tt",),
    ("tcb", "tcg"): ("tdb", "tt"),
    ("tcb", "tt"): ("tdb",),
    ("tcb", "ut1"): ("tdb", "tt", "tai", "utc"),
    ("tcb", "utc"): ("tdb", "tt", "tai"),
    ("tcg", "tdb"): ("tt",),
    ("tcg", "ut1"): ("tt", "tai", "utc"),
    ("tcg", "utc"): ("tt", "tai"),
    ("tdb", "ut1"): ("tt", "tai", "utc"),
    ("tdb", "utc"): ("tt", "tai"),
    ("tt", "ut1"): ("tai", "utc"),
    ("tt", "utc"): ("tai",),
}
GEOCENTRIC_SCALES = ("tai", "tt", "tcg")
BARYCENTRIC_SCALES = ("tcb", "tdb")
ROTATIONAL_SCALES = ("ut1",)
TIME_DELTA_TYPES = {
    scale: scales
    for scales in (
        GEOCENTRIC_SCALES,
        BARYCENTRIC_SCALES,
        ROTATIONAL_SCALES,
        LOCAL_SCALES,
    )
    for scale in scales
}
TIME_DELTA_SCALES = (
    GEOCENTRIC_SCALES + BARYCENTRIC_SCALES + ROTATIONAL_SCALES + LOCAL_SCALES
)
SCALE_OFFSETS = {
    ("tt", "tai"): None,
    ("tai", "tt"): None,
    ("tcg", "tt"): -erfa.ELG,
    ("tt", "tcg"): erfa.ELG / (1.0 - erfa.ELG),
    ("tcg", "tai"): -erfa.ELG,
    ("tai", "tcg"): erfa.ELG / (1.0 - erfa.ELG),
    ("tcb", "tdb"): -erfa.ELB,
    ("tdb", "tcb"): erfa.ELB / (1.0 - erfa.ELB),
}

SIDEREAL_TIME_MODELS = {
    "mean": {
        "IAU2006": {"function": erfa.gmst06, "scales": ("ut1", "tt")},
        "IAU2000": {"function": erfa.gmst00, "scales": ("ut1", "tt")},
        "IAU1982": {"function": erfa.gmst82, "scales": ("ut1",), "include_tio": False},
    },
    "apparent": {
        "IAU2006A": {"function": erfa.gst06a, "scales": ("ut1", "tt")},
        "IAU2000A": {"function": erfa.gst00a, "scales": ("ut1", "tt")},
        "IAU2000B": {"function": erfa.gst00b, "scales": ("ut1",)},
        "IAU1994": {"function": erfa.gst94, "scales": ("ut1",), "include_tio": False},
    },
}


class _LeapSecondsCheck(enum.Enum):
    NOT_STARTED = 0
    RUNNING = 1
    DONE = 2


_LEAP_SECONDS_CHECK = _LeapSecondsCheck.NOT_STARTED
_LEAP_SECONDS_LOCK = threading.RLock()


def _compress_array_dims(arr):
    idxs = []
    edgeitems = np.get_printoptions()["edgeitems"]

    for dim in range(arr.ndim):
        if arr.shape[dim] > 2 * edgeitems:
            idxs.append(
                np.concatenate(
                    [np.arange(edgeitems), [edgeitems], np.arange(-edgeitems, 0)]
                )
            )
        else:
            idxs.append(np.arange(arr.shape[dim]))

    idxs_ix = np.ix_(*idxs)
    out = arr[idxs_ix]
    return out


class TimeInfoBase(MixinInfo):

    attr_names = MixinInfo.attr_names | {"serialize_method"}
    _supports_indexing = True

    _represent_as_dict_extra_attrs = (
        "format",
        "scale",
        "precision",
        "in_subfmt",
        "out_subfmt",
        "location",
        "_delta_ut1_utc",
        "_delta_tdb_tt",
    )

    _represent_as_dict_primary_data = "value"

    mask_val = np.ma.masked

    @property
    def _represent_as_dict_attrs(self):
        method = self.serialize_method[self._serialize_context]

        if method == "formatted_value":
            out = ("value",)
        elif method == "jd1_jd2":
            out = ("jd1", "jd2")
        else:
            raise ValueError("serialize method must be 'formatted_value' or 'jd1_jd2'")

        return out + self._represent_as_dict_extra_attrs

    def __init__(self, bound=False):
        super().__init__(bound)

        if bound:
            self.serialize_method = {
                "fits": "jd1_jd2",
                "ecsv": "formatted_value",
                "hdf5": "jd1_jd2",
                "yaml": "jd1_jd2",
                "parquet": "jd1_jd2",
                None: "jd1_jd2",
            }

    def get_sortable_arrays(self):
        parent = self._parent
        jd_approx = parent.jd
        jd_remainder = (parent - parent.__class__(jd_approx, format="jd")).jd
        return [jd_approx, jd_remainder]

    @property
    def unit(self):
        return None

    info_summary_stats = staticmethod(
        data_info_factory(
            names=MixinInfo._stats,
            funcs=[getattr(np, stat) for stat in MixinInfo._stats],
        )
    )

    def _construct_from_dict(self, map):
        if "jd1" in map and "jd2" in map:
            format = map.pop("format")
            out_subfmt = map.pop("out_subfmt", None)
            map["format"] = "jd"
            map["val"] = map.pop("jd1")
            map["val2"] = map.pop("jd2")
            out = self._parent_cls(**map)
            out.format = format
            if out_subfmt is not None:
                out.out_subfmt = out_subfmt

        else:
            map["val"] = map.pop("value")
            out = self._parent_cls(**map)

        return out

    def new_like(self, cols, length, metadata_conflicts="warn", name=None):
        attrs = self.merge_cols_attributes(
            cols, metadata_conflicts, name, ("meta", "description")
        )
        attrs.pop("dtype")
        col0 = cols[0]

        for col in cols[1:]:
            try:
                col0._make_value_equivalent(slice(None), col)
            except ValueError:
                raise ValueError("input columns have inconsistent locations")

        shape = (length,) + attrs.pop("shape")
        jd2000 = 2451544.5
        jd1 = np.full(shape, jd2000, dtype="f8")
        jd2 = np.zeros(shape, dtype="f8")
        tm_attrs = {
            attr: getattr(col0, attr) for attr in ("scale", "location", "precision")
        }
        out = self._parent_cls(jd1, jd2, format="jd", **tm_attrs)
        out.format = col0.format
        out.out_subfmt = col0.out_subfmt
        out.in_subfmt = col0.in_subfmt

        for attr, value in attrs.items():
            setattr(out.info, attr, value)

        return out


class TimeInfo(TimeInfoBase):

    def _represent_as_dict(self, attrs=None):
        map = super()._represent_as_dict(attrs=attrs)


        if (
            self._serialize_context == "ecsv"
            and map["format"] == "datetime64"
            and "value" in map
        ):
            map["value"] = map["value"].astype("U")

        if map["format"] == "datetime" and "value" in map:
            map["value"] = np.vectorize(lambda x: x.isoformat())(map["value"])

        return map

    def _construct_from_dict(self, map):
        if (
            map["format"] == "datetime64"
            and "value" in map
            and map["value"].dtype.kind == "U"
        ):
            map["value"] = map["value"].astype("datetime64")

        if map["format"] == "datetime" and "value" in map:
            from datetime import datetime

            map["value"] = np.vectorize(datetime.fromisoformat)(map["value"])

        delta_ut1_utc = map.pop("_delta_ut1_utc", None)
        delta_tdb_tt = map.pop("_delta_tdb_tt", None)

        out = super()._construct_from_dict(map)

        if delta_ut1_utc is not None:
            out._delta_ut1_utc = delta_ut1_utc
        if delta_tdb_tt is not None:
            out._delta_tdb_tt = delta_tdb_tt

        return out


class TimeDeltaInfo(TimeInfoBase):

    _represent_as_dict_extra_attrs = ("format", "scale")

    def new_like(self, cols, length, metadata_conflicts="warn", name=None):
        attrs = self.merge_cols_attributes(
            cols, metadata_conflicts, name, ("meta", "description")
        )
        attrs.pop("dtype")
        col0 = cols[0]

        shape = (length,) + attrs.pop("shape")
        jd1 = np.zeros(shape, dtype="f8")
        jd2 = np.zeros(shape, dtype="f8")
        out = self._parent_cls(jd1, jd2, format="jd", scale=col0.scale)
        out.format = col0.format

        for attr, value in attrs.items():
            setattr(out.info, attr, value)

        return out


class TimeBase(ShapedLikeNDArray):

    __array_priority__ = 20000

    _astropy_column_attrs = None

    def __getnewargs__(self):
        return (self._time,)

    def _init_from_vals(
        self,
        val,
        val2,
        format,
        scale,
        copy,
        precision=None,
        in_subfmt=None,
        out_subfmt=None,
    ):
        if precision is None:
            precision = 3
        if in_subfmt is None:
            in_subfmt = "*"
        if out_subfmt is None:
            out_subfmt = "*"

        val = _make_array(val, copy)

        if val2 is not None:
            val2 = _make_array(val2, copy)
            try:
                np.broadcast(val, val2)
            except ValueError:
                raise ValueError(
                    "Input val and val2 have inconsistent shape; "
                    "they cannot be broadcast together."
                )

        if scale is not None:
            if not (isinstance(scale, str) and scale.lower() in self.SCALES):
                raise ScaleValueError(
                    f"Scale {scale!r} is not in the allowed scales "
                    f"{sorted(self.SCALES)}"
                )

        mask, val, val2 = _check_for_masked_and_fill(val, val2)

        self._time = self._get_time_fmt(
            val, val2, format, scale, precision, in_subfmt, out_subfmt
        )
        self._format = self._time.name

        if hasattr(self._time, "_location"):
            self.location = self._time._location
            del self._time._location

        if mask is not False:
            mask = np.broadcast_to(mask, self._time.jd2.shape)
            self._time.jd1[mask] = 2451544.5
            self._time.jd2[mask] = np.nan

    def _get_time_fmt(self, val, val2, format, scale, precision, in_subfmt, out_subfmt):
        if format is None and (
            val.dtype.kind in ("S", "U", "O", "M") or val.dtype.names
        ):
            formats = [
                (name, cls)
                for name, cls in self.FORMATS.items()
                if issubclass(cls, TimeUnique)
            ]

            formats.append(("astropy_time", TimeAstropyTime))

        elif not (isinstance(format, str) and format.lower() in self.FORMATS):
            if format is None:
                raise ValueError(
                    "No time format was given, and the input is not unique"
                )
            else:
                raise ValueError(
                    f"Format {format!r} is not one of the allowed formats "
                    f"{sorted(self.FORMATS)}"
                )
        else:
            formats = [(format, self.FORMATS[format])]

        assert formats
        problems = {}
        for name, cls in formats:
            try:
                return cls(val, val2, scale, precision, in_subfmt, out_subfmt)
            except UnitConversionError:
                raise
            except (ValueError, TypeError) as err:
                if len(formats) == 1:
                    raise ValueError(
                        f"Input values did not match the format class {format}:"
                        + os.linesep
                        + f"{err.__class__.__name__}: {err}"
                    ) from err
                else:
                    problems[name] = err
        else:
            raise ValueError(
                "Input values did not match any of the formats where the format "
                f"keyword is optional: {problems}"
            ) from problems[formats[0][0]]

    @property
    def writeable(self):
        return self._time.jd1.flags.writeable & self._time.jd2.flags.writeable

    @writeable.setter
    def writeable(self, value):
        self._time.jd1.flags.writeable = value
        self._time.jd2.flags.writeable = value

    @property
    def format(self):
        """
        Get or set time format.

        The format defines the way times are represented when accessed via the
        ``.value`` attribute.  By default it is the same as the format used for
        initializing the `Time` instance, but it can be set to any other value
        that could be used for initialization.  These can be listed with::

          >>> list(Time.FORMATS)
          ['jd', 'mjd', 'decimalyear', 'unix', 'unix_tai', 'cxcsec', 'gps', 'plot_date',
           'stardate', 'datetime', 'ymdhms', 'iso', 'isot', 'yday', 'datetime64',
           'fits', 'byear', 'jyear', 'byear_str', 'jyear_str']
        """
        return self._format

    @format.setter
    def format(self, format):
        if format not in self.FORMATS:
            raise ValueError(f"format must be one of {list(self.FORMATS)}")
        format_cls = self.FORMATS[format]

        self._time = format_cls(
            self._time.jd1,
            self._time.jd2,
            self._time._scale,
            self.precision,
            in_subfmt=format_cls._get_allowed_subfmt(self.in_subfmt),
            out_subfmt=format_cls._get_allowed_subfmt(self.out_subfmt),
            from_jd=True,
        )

        self._format = format

    def to_string(self):
        npo = np.get_printoptions()
        if self.size < npo["threshold"]:
            out = str(self.value)
        else:
            tm = _compress_array_dims(self)
            with np.printoptions(threshold=0):
                out = str(tm.value)
        return out

    def __repr__(self):
        return "<{} object: scale='{}' format='{}' value={}>".format(
            self.__class__.__name__, self.scale, self.format, self.to_string()
        )

    def __str__(self):
        return self.to_string()

    def __hash__(self):
        try:
            loc = getattr(self, "location", None)
            if loc is not None:
                loc = loc.x.to_value(u.m), loc.y.to_value(u.m), loc.z.to_value(u.m)

            return hash((self.jd1, self.jd2, self.scale, loc))

        except TypeError:
            if self.ndim != 0:
                reason = "(must be scalar)"
            elif self.masked:
                reason = "(value is masked)"
            else:
                raise

            raise TypeError(f"unhashable type: '{self.__class__.__name__}' {reason}")

    @property
    def scale(self):
        return self._time.scale

    def _set_scale(self, scale):
        if scale == self.scale:
            return
        if scale not in self.SCALES:
            raise ValueError(
                f"Scale {scale!r} is not in the allowed scales {sorted(self.SCALES)}"
            )

        if scale == "utc" or self.scale == "utc":
            _check_leapsec()

        xform = (self.scale, scale)
        xform_sort = tuple(sorted(xform))
        multi = MULTI_HOPS.get(xform_sort, ())
        xforms = xform_sort[:1] + multi + xform_sort[-1:]
        if xform_sort != xform:
            xforms = tuple(reversed(xforms))

        jd1, jd2 = self._time.jd1, self._time.jd2_filled
        for sys1, sys2 in zip(xforms[:-1], xforms[1:]):
            args = [jd1, jd2]
            for sys12 in ((sys1, sys2), (sys2, sys1)):
                dt_method = "_get_delta_{}_{}".format(*sys12)
                try:
                    get_dt = getattr(self, dt_method)
                except AttributeError:
                    pass
                else:
                    args.append(get_dt(jd1, jd2))
                    break

            conv_func = getattr(erfa, sys1 + sys2)
            jd1, jd2 = conv_func(*args)

        jd1, jd2 = day_frac(jd1, jd2)
        if self.masked:
            jd2[self.mask] = np.nan

        self._time = self.FORMATS[self.format](
            jd1,
            jd2,
            scale,
            self.precision,
            self.in_subfmt,
            self.out_subfmt,
            from_jd=True,
        )

    @property
    def precision(self):
        return self._time.precision

    @precision.setter
    def precision(self, val):
        del self.cache
        self._time.precision = val

    @property
    def in_subfmt(self):
        return self._time.in_subfmt

    @in_subfmt.setter
    def in_subfmt(self, val):
        self._time.in_subfmt = val
        del self.cache

    @property
    def out_subfmt(self):
        return self._time.out_subfmt

    @out_subfmt.setter
    def out_subfmt(self, val):
        self._time.out_subfmt = val
        del self.cache

    @property
    def shape(self):
        return self._time.jd1.shape

    @shape.setter
    def shape(self, shape):
        del self.cache

        reshaped = []
        oldshape = self.shape

        for obj, attr in (
            (self._time, "jd1"),
            (self._time, "jd2"),
            (self, "_delta_ut1_utc"),
            (self, "_delta_tdb_tt"),
            (self, "location"),
        ):
            val = getattr(obj, attr, None)
            if val is not None and val.size > 1:
                try:
                    val.shape = shape
                except Exception:
                    for val2 in reshaped:
                        val2.shape = oldshape
                    raise
                else:
                    reshaped.append(val)

    def _shaped_like_input(self, value):
        if self._time.jd1.shape:
            if isinstance(value, np.ndarray):
                return value
            else:
                raise TypeError(
                    f"JD is an array ({self._time.jd1!r}) but value is not ({value!r})"
                )
        else:
            if (
                isinstance(value, np.ndarray)
                and not value.shape
                and not np.ma.is_masked(value)
            ):
                if value.dtype.kind == "M":
                    return value[()]
                elif value.dtype.fields:
                    return value[()]
                else:
                    return value.item()
            else:
                return value

    @property
    def jd1(self):
        jd1 = self._time.mask_if_needed(self._time.jd1)
        return self._shaped_like_input(jd1)

    @property
    def jd2(self):
        jd2 = self._time.mask_if_needed(self._time.jd2)
        return self._shaped_like_input(jd2)

    def to_value(self, format, subfmt="*"):
        if format not in self.FORMATS:
            raise ValueError(f"format must be one of {list(self.FORMATS)}")

        cache = self.cache["format"]
        key = format if subfmt is None else (format, subfmt)
        if key not in cache:
            if format == self.format:
                tm = self
            else:
                tm = self.replicate(format=format)

            kwargs = {}
            if subfmt is not None and subfmt != tm.out_subfmt:
                kwargs["out_subfmt"] = subfmt
            try:
                value = tm._time.to_value(parent=tm, **kwargs)
            except TypeError as exc:
                tm._time._select_subfmts(subfmt)

                if "unexpected keyword argument 'out_subfmt'" in str(exc):
                    raise ValueError(
                        f"to_value() method for format {format!r} does not "
                        "support passing a 'subfmt' argument"
                    ) from None
                else:
                    raise

            value = tm._shaped_like_input(value)
            cache[key] = value
        return cache[key]

    @property
    def value(self):
        return self.to_value(self.format, None)

    @property
    def masked(self):
        return self._time.masked

    @property
    def mask(self):
        return self._time.mask

    def insert(self, obj, values, axis=0):
        try:
            idx0 = operator.index(obj)
        except TypeError:
            raise TypeError("obj arg must be an integer")

        if axis != 0:
            raise ValueError("axis must be 0")

        if not self.shape:
            raise TypeError(
                f"cannot insert into scalar {self.__class__.__name__} object"
            )

        if abs(idx0) > len(self):
            raise IndexError(
                f"index {idx0} is out of bounds for axis 0 with size {len(self)}"
            )

        if idx0 < 0:
            idx0 = len(self) + idx0

        if not isinstance(values, self.__class__):
            values = np.asarray(values)
        n_values = len(values) if values.shape else 1

        out = self.__class__.info.new_like(
            [self], len(self) + n_values, name=self.info.name
        )

        out._time.jd1[:idx0] = self._time.jd1[:idx0]
        out._time.jd2[:idx0] = self._time.jd2[:idx0]

        out[idx0 : idx0 + n_values] = values

        out._time.jd1[idx0 + n_values :] = self._time.jd1[idx0:]
        out._time.jd2[idx0 + n_values :] = self._time.jd2[idx0:]

        return out

    def __setitem__(self, item, value):
        if not self.writeable:
            if self.shape:
                raise ValueError(
                    f"{self.__class__.__name__} object is read-only. Make a "
                    'copy() or set "writeable" attribute to True.'
                )
            else:
                raise ValueError(
                    f"scalar {self.__class__.__name__} object is read-only."
                )

        del self.cache

        for attr in ("_delta_tdb_tt", "_delta_ut1_utc"):
            if hasattr(self, attr):
                delattr(self, attr)

        if value is np.ma.masked or value is np.nan:
            self._time.jd2[item] = np.nan
            return

        value = self._make_value_equivalent(item, value)

        if self.scale is not None:
            value = getattr(value, self.scale)
        self._time.jd1[item] = value._time.jd1
        self._time.jd2[item] = value._time.jd2

    def isclose(self, other, atol=None):
        if atol is None:
            atol = 2 * np.finfo(float).eps * u.day

        if not isinstance(atol, (u.Quantity, TimeDelta)):
            raise TypeError(
                "'atol' argument must be a Quantity or TimeDelta instance, got "
                f"{atol.__class__.__name__} instead"
            )

        try:
            dt = self - other
            dt = abs(dt)
            out = dt <= atol
        except Exception as err:
            raise TypeError(
                "'other' argument must support subtraction with Time "
                "and return a value that supports comparison with "
                f"{atol.__class__.__name__}: {err}"
            )

        return out

    def copy(self, format=None):
        return self._apply("copy", format=format)

    def replicate(self, format=None, copy=False, cls=None):
        return self._apply("copy" if copy else "replicate", format=format, cls=cls)

    def _apply(self, method, *args, format=None, cls=None, **kwargs):
        new_format = self.format if format is None else format

        if callable(method):
            apply_method = lambda array: method(array, *args, **kwargs)

        else:
            if method == "replicate":
                apply_method = None
            else:
                apply_method = operator.methodcaller(method, *args, **kwargs)

        jd1, jd2 = self._time.jd1, self._time.jd2
        if apply_method:
            jd1 = apply_method(jd1)
            jd2 = apply_method(jd2)

        tm = super().__new__(cls or self.__class__)
        tm._time = TimeJD(
            jd1,
            jd2,
            self.scale,
            precision=0,
            in_subfmt="*",
            out_subfmt="*",
            from_jd=True,
        )

        for attr in ("_delta_ut1_utc", "_delta_tdb_tt", "location"):
            try:
                val = getattr(self, attr)
            except AttributeError:
                continue

            if apply_method:
                if getattr(val, "shape", ()):
                    val = apply_method(val)
                elif method == "copy" or method == "flatten":
                    val = copy.copy(val)

            setattr(tm, attr, val)

        if "info" in self.__dict__:
            tm.info = self.info

        if new_format not in tm.FORMATS:
            raise ValueError(f"format must be one of {list(tm.FORMATS)}")

        NewFormat = tm.FORMATS[new_format]

        tm._time = NewFormat(
            tm._time.jd1,
            tm._time.jd2,
            tm._time._scale,
            precision=self.precision,
            in_subfmt=NewFormat._get_allowed_subfmt(self.in_subfmt),
            out_subfmt=NewFormat._get_allowed_subfmt(self.out_subfmt),
            from_jd=True,
        )
        tm._format = new_format
        tm.SCALES = self.SCALES

        return tm

    def __copy__(self):
        return self.replicate()

    def __deepcopy__(self, memo):
        return self.copy()

    def _advanced_index(self, indices, axis=None, keepdims=False):
        if axis is None:
            return np.unravel_index(indices, self.shape)

        ndim = self.ndim
        if axis < 0:
            axis = axis + ndim

        if keepdims and indices.ndim < self.ndim:
            indices = np.expand_dims(indices, axis)

        index = [
            indices
            if i == axis
            else np.arange(s).reshape(
                (1,) * (i if keepdims or i < axis else i - 1)
                + (s,)
                + (1,) * (ndim - i - (1 if keepdims or i > axis else 2))
            )
            for i, s in enumerate(self.shape)
        ]

        return tuple(index)

    def argmin(self, axis=None, out=None):
        jd1, jd2 = self.jd1, self.jd2
        approx = np.min(jd1 + jd2, axis, keepdims=True)

        dt = (jd1 - approx) + jd2

        return dt.argmin(axis, out)

    def argmax(self, axis=None, out=None):
        jd1, jd2 = self.jd1, self.jd2
        approx = np.max(jd1 + jd2, axis, keepdims=True)

        dt = (jd1 - approx) + jd2

        return dt.argmax(axis, out)

    def argsort(self, axis=-1):
        jd1, jd2 = self.jd1, self.jd2
        approx = jd1 + jd2
        remainder = (jd1 - approx) + jd2

        if axis is None:
            return np.lexsort((remainder.ravel(), approx.ravel()))
        else:
            return np.lexsort(keys=(remainder, approx), axis=axis)

    def min(self, axis=None, out=None, keepdims=False):
        if out is not None:
            raise ValueError(
                "Since `Time` instances are immutable, ``out`` "
                "cannot be set to anything but ``None``."
            )
        return self[self._advanced_index(self.argmin(axis), axis, keepdims)]

    def max(self, axis=None, out=None, keepdims=False):
        if out is not None:
            raise ValueError(
                "Since `Time` instances are immutable, ``out`` "
                "cannot be set to anything but ``None``."
            )
        return self[self._advanced_index(self.argmax(axis), axis, keepdims)]

    def ptp(self, axis=None, out=None, keepdims=False):
        if out is not None:
            raise ValueError(
                "Since `Time` instances are immutable, ``out`` "
                "cannot be set to anything but ``None``."
            )
        return self.max(axis, keepdims=keepdims) - self.min(axis, keepdims=keepdims)

    def sort(self, axis=-1):
        return self[self._advanced_index(self.argsort(axis), axis, keepdims=True)]

    def mean(self, axis=None, dtype=None, out=None, keepdims=False, *, where=True):
        if dtype is not None:
            raise ValueError("Cannot set ``dtype`` on `Time` instances")
        if out is not None:
            raise ValueError(
                "Since `Time` instances are immutable, ``out`` "
                "cannot be set to anything but ``None``."
            )

        where = where & ~self.mask
        where_broadcasted = np.broadcast_to(where, self.shape)

        kwargs = dict(
            axis=axis,
            keepdims=keepdims,
            where=where,
        )

        divisor = np.sum(where_broadcasted, axis=axis, keepdims=keepdims)
        if np.any(divisor == 0):
            raise ValueError(
                "Mean over zero elements is not supported as it would give an undefined"
                " time;see issue https://github.com/astropy/astropy/issues/6509"
            )

        jd1, jd2 = day_frac(
            val1=np.sum(np.ma.getdata(self.jd1), **kwargs),
            val2=np.sum(np.ma.getdata(self.jd2), **kwargs),
            divisor=divisor,
        )

        result = type(self)(
            val=jd1,
            val2=jd2,
            format="jd",
            scale=self.scale,
            copy=False,
        )
        result.format = self.format
        return result

    @property
    def cache(self):
        return self._time.cache

    @cache.deleter
    def cache(self):
        del self._time.cache

    def __getattr__(self, attr):
        if attr in self.SCALES and self.scale is not None:
            cache = self.cache["scale"]
            if attr not in cache:
                if attr == self.scale:
                    tm = self
                else:
                    tm = self.replicate()
                    tm._set_scale(attr)
                    if tm.shape:
                        tm.writeable = False
                cache[attr] = tm
            return cache[attr]

        elif attr in self.FORMATS:
            return self.to_value(attr, subfmt=None)

        elif attr in TIME_SCALES:
            if self.scale is None:
                raise ScaleValueError(
                    "Cannot convert TimeDelta with "
                    "undefined scale to any defined scale."
                )
            else:
                raise ScaleValueError(
                    f"Cannot convert {self.__class__.__name__} with scale "
                    f"'{self.scale}' to scale '{attr}'"
                )

        else:
            return self.__getattribute__(attr)

    def __dir__(self):
        return sorted(set(super().__dir__()) | set(self.SCALES) | set(self.FORMATS))

    def _match_shape(self, val):
        val = _make_array(val, copy=True)
        if val.size > 1 and val.shape != self.shape:
            try:
                val = np.broadcast_to(val, self.shape, subok=True)
            except Exception:
                raise ValueError(
                    "Attribute shape must match or be broadcastable to that of "
                    "Time object. Typically, give either a single value or "
                    "one for each time."
                )

        return val

    def _time_comparison(self, other, op):
        if other.__class__ is not self.__class__:
            try:
                other = self.__class__(other, scale=self.scale)
            except Exception:
                return NotImplemented

        if (
            self.scale is not None
            and self.scale not in other.SCALES
            or other.scale is not None
            and other.scale not in self.SCALES
        ):
            raise TypeError(
                f"Cannot compare {self.__class__.__name__} instances with "
                f"scales '{self.scale}' and '{other.scale}'"
            )

        if self.scale is not None and other.scale is not None:
            other = getattr(other, self.scale)

        return op((self.jd1 - other.jd1) + (self.jd2 - other.jd2), 0.0)

    def __lt__(self, other):
        return self._time_comparison(other, operator.lt)

    def __le__(self, other):
        return self._time_comparison(other, operator.le)

    def __eq__(self, other):
        return self._time_comparison(other, operator.eq)

    def __ne__(self, other):
        return self._time_comparison(other, operator.ne)

    def __gt__(self, other):
        return self._time_comparison(other, operator.gt)

    def __ge__(self, other):
        return self._time_comparison(other, operator.ge)


class Time(TimeBase):
    """
    Represent and manipulate times and dates for astronomy.

    A `Time` object is initialized with one or more times in the ``val``
    argument.  The input times in ``val`` must conform to the specified
    ``format`` and must correspond to the specified time ``scale``.  The
    optional ``val2`` time input should be supplied only for numeric input
    formats (e.g. JD) where very high precision (better than 64-bit precision)
    is required.

    The allowed values for ``format`` can be listed with::

      >>> list(Time.FORMATS)
      ['jd', 'mjd', 'decimalyear', 'unix', 'unix_tai', 'cxcsec', 'gps', 'plot_date',
       'stardate', 'datetime', 'ymdhms', 'iso', 'isot', 'yday', 'datetime64',
       'fits', 'byear', 'jyear', 'byear_str', 'jyear_str']

    See also: http://docs.astropy.org/en/stable/time/

    Parameters
    ----------
    val : sequence, ndarray, number, str, bytes, or `~astropy.time.Time` object
        Value(s) to initialize the time or times.  Bytes are decoded as ascii.
    val2 : sequence, ndarray, or number; optional
        Value(s) to initialize the time or times.  Only used for numerical
        input, to help preserve precision.
    format : str, optional
        Format of input value(s)
    scale : str, optional
        Time scale of input value(s), must be one of the following:
        ('tai', 'tcb', 'tcg', 'tdb', 'tt', 'ut1', 'utc')
    precision : int, optional
        Digits of precision in string representation of time
    in_subfmt : str, optional
        Unix glob to select subformats for parsing input times
    out_subfmt : str, optional
        Unix glob to select subformat for outputting times
    location : `~astropy.coordinates.EarthLocation` or tuple, optional
        If given as an tuple, it should be able to initialize an
        an EarthLocation instance, i.e., either contain 3 items with units of
        length for geocentric coordinates, or contain a longitude, latitude,
        and an optional height for geodetic coordinates.
        Can be a single location, or one for each input time.
        If not given, assumed to be the center of the Earth for time scale
        transformations to and from the solar-system barycenter.
    copy : bool, optional
        Make a copy of the input values
    """

    SCALES = TIME_SCALES
    """List of time scales"""

    FORMATS = TIME_FORMATS
    """Dict of time formats"""

    def __new__(
        cls,
        val,
        val2=None,
        format=None,
        scale=None,
        precision=None,
        in_subfmt=None,
        out_subfmt=None,
        location=None,
        copy=False,
    ):
        if isinstance(val, Time):
            self = val.replicate(format=format, copy=copy, cls=cls)
        else:
            self = super().__new__(cls)

        return self

    def __init__(
        self,
        val,
        val2=None,
        format=None,
        scale=None,
        precision=None,
        in_subfmt=None,
        out_subfmt=None,
        location=None,
        copy=False,
    ):
        if location is not None:
            from astropy.coordinates import EarthLocation

            if isinstance(location, EarthLocation):
                self.location = location
            else:
                self.location = EarthLocation(*location)
            if self.location.size == 1:
                self.location = self.location.squeeze()
        else:
            if not hasattr(self, "location"):
                self.location = None

        if isinstance(val, Time):
            if precision is not None:
                self._time.precision = precision
            if in_subfmt is not None:
                self._time.in_subfmt = in_subfmt
            if out_subfmt is not None:
                self._time.out_subfmt = out_subfmt
            self.SCALES = TIME_TYPES[self.scale]
            if scale is not None:
                self._set_scale(scale)
        else:
            self._init_from_vals(
                val, val2, format, scale, copy, precision, in_subfmt, out_subfmt
            )
            self.SCALES = TIME_TYPES[self.scale]

        if self.location is not None and (
            self.location.size > 1 and self.location.shape != self.shape
        ):
            try:
                self.location = np.broadcast_to(self.location, self.shape, subok=True)
            except Exception as err:
                raise ValueError(
                    f"The location with shape {self.location.shape} cannot be "
                    f"broadcast against time with shape {self.shape}. "
                    "Typically, either give a single location or one for each time."
                ) from err

    def _make_value_equivalent(self, item, value):
        if self.location is not None and self.location.shape:
            self_location = np.broadcast_to(self.location, self.shape, subok=True)[item]
        else:
            self_location = self.location

        if isinstance(value, Time):
            if self_location is None and value.location is None:
                match = True
            elif (self_location is None and value.location is not None) or (
                self_location is not None and value.location is None
            ):
                match = False
            else:
                match = np.all(self_location == value.location)
            if not match:
                raise ValueError(
                    "cannot set to Time with different location: expected "
                    f"location={self_location} and got location={value.location}"
                )
        else:
            try:
                value = self.__class__(value, scale=self.scale, location=self_location)
            except Exception:
                try:
                    value = self.__class__(
                        value,
                        scale=self.scale,
                        format=self.format,
                        location=self_location,
                    )
                except Exception as err:
                    raise ValueError(
                        f"cannot convert value to a compatible Time object: {err}"
                    )
        return value

    @classmethod
    def now(cls):
        dtnow = datetime.utcnow()
        return cls(val=dtnow, format="datetime", scale="utc")

    info = TimeInfo()

    @classmethod
    def strptime(cls, time_string, format_string, **kwargs):
        """
        Parse a string to a Time according to a format specification.
        See `time.strptime` documentation for format specification.

        >>> Time.strptime('2012-Jun-30 23:59:60', '%Y-%b-%d %H:%M:%S')
        <Time object: scale='utc' format='isot' value=2012-06-30T23:59:60.000>

        Parameters
        ----------
        time_string : str, sequence, or ndarray
            Objects containing time data of type string
        format_string : str
            String specifying format of time_string.
        kwargs : dict
            Any keyword arguments for ``Time``.  If the ``format`` keyword
            argument is present, this will be used as the Time format.

        Returns
        -------
        time_obj : `~astropy.time.Time`
            A new `~astropy.time.Time` object corresponding to the input
            ``time_string``.

        """
        time_array = np.asarray(time_string)

        if time_array.dtype.kind not in ("U", "S"):
            raise TypeError(
                "Expected type is string, a bytes-like object or a sequence "
                f"of these. Got dtype '{time_array.dtype.kind}'"
            )

        to_string = (
            str
            if time_array.dtype.kind == "U"
            else lambda x: str(x.item(), encoding="ascii")
        )
        iterator = np.nditer([time_array, None], op_dtypes=[time_array.dtype, "U30"])

        for time, formatted in iterator:
            tt, fraction = _strptime._strptime(to_string(time), format_string)
            time_tuple = tt[:6] + (fraction,)
            formatted[...] = "{:04}-{:02}-{:02}T{:02}:{:02}:{:02}.{:06}".format(
                *time_tuple
            )

        format = kwargs.pop("format", None)
        out = cls(*iterator.operands[1:], format="isot", **kwargs)
        if format is not None:
            out.format = format

        return out

    def strftime(self, format_spec):
        formatted_strings = []
        for sk in self.replicate("iso")._time.str_kwargs():
            date_tuple = date(sk["year"], sk["mon"], sk["day"]).timetuple()
            datetime_tuple = (
                sk["year"],
                sk["mon"],
                sk["day"],
                sk["hour"],
                sk["min"],
                sk["sec"],
                date_tuple[6],
                date_tuple[7],
                -1,
            )
            fmtd_str = format_spec
            if "%f" in fmtd_str:
                fmtd_str = fmtd_str.replace(
                    "%f",
                    "{frac:0{precision}}".format(
                        frac=sk["fracsec"], precision=self.precision
                    ),
                )
            fmtd_str = strftime(fmtd_str, datetime_tuple)
            formatted_strings.append(fmtd_str)

        if self.isscalar:
            return formatted_strings[0]
        else:
            return np.array(formatted_strings).reshape(self.shape)

    def light_travel_time(
        self, skycoord, kind="barycentric", location=None, ephemeris=None
    ):
        if kind.lower() not in ("barycentric", "heliocentric"):
            raise ValueError(
                "'kind' parameter must be one of 'heliocentric' or 'barycentric'"
            )

        if location is None:
            if self.location is None:
                raise ValueError(
                    "An EarthLocation needs to be set or passed in to calculate bary- "
                    "or heliocentric corrections"
                )
            location = self.location

        from astropy.coordinates import (
            GCRS,
            HCRS,
            ICRS,
            CartesianRepresentation,
            UnitSphericalRepresentation,
            solar_system_ephemeris,
        )

        if not skycoord.is_transformable_to(ICRS()):
            raise ValueError("Given skycoord is not transformable to the ICRS")

        try:
            itrs = location.get_itrs(obstime=self)
        except Exception:
            raise ValueError(
                "Supplied location does not have a valid `get_itrs` method"
            )

        with solar_system_ephemeris.set(ephemeris):
            if kind.lower() == "heliocentric":
                cpos = itrs.transform_to(HCRS(obstime=self)).cartesian.xyz
            else:
                gcrs_coo = itrs.transform_to(GCRS(obstime=self))
                cpos = gcrs_coo.transform_to(ICRS()).cartesian.xyz

        spos = (
            skycoord.icrs.represent_as(UnitSphericalRepresentation)
            .represent_as(CartesianRepresentation)
            .xyz
        )

        cpos = np.rollaxis(cpos, 0, cpos.ndim)
        spos = np.rollaxis(spos, 0, spos.ndim)

        tcor_val = (spos * cpos).sum(axis=-1) / const.c
        return TimeDelta(tcor_val, scale="tdb")

    def earth_rotation_angle(self, longitude=None):
        if isinstance(longitude, str) and longitude == "tio":
            longitude = 0
            include_tio = False
        else:
            include_tio = True

        return self._sid_time_or_earth_rot_ang(
            longitude=longitude,
            function=erfa.era00,
            scales=("ut1",),
            include_tio=include_tio,
        )

    def sidereal_time(self, kind, longitude=None, model=None):
        if kind.lower() not in SIDEREAL_TIME_MODELS:
            raise ValueError(
                "The kind of sidereal time has to be "
                + " or ".join(sorted(SIDEREAL_TIME_MODELS))
            )

        available_models = SIDEREAL_TIME_MODELS[kind.lower()]

        if model is None:
            model = sorted(available_models)[-1]
        elif model.upper() not in available_models:
            raise ValueError(
                f"Model {model} not implemented for {kind} sidereal time; "
                f"available models are {sorted(available_models)}"
            )

        model_kwargs = available_models[model.upper()]

        if isinstance(longitude, str) and longitude in ("tio", "greenwich"):
            longitude = 0
            model_kwargs = model_kwargs.copy()
            model_kwargs["include_tio"] = False

        return self._sid_time_or_earth_rot_ang(longitude=longitude, **model_kwargs)

    if isinstance(sidereal_time.__doc__, str):
        sidereal_time.__doc__ = sidereal_time.__doc__.format(
            "apparent",
            sorted(SIDEREAL_TIME_MODELS["apparent"]),
            "mean",
            sorted(SIDEREAL_TIME_MODELS["mean"]),
        )

    def _sid_time_or_earth_rot_ang(self, longitude, function, scales, include_tio=True):
        from astropy.coordinates import EarthLocation, Longitude
        from astropy.coordinates.builtin_frames.utils import get_polar_motion
        from astropy.coordinates.matrix_utilities import rotation_matrix

        if longitude is None:
            if self.location is None:
                raise ValueError(
                    "No longitude is given but the location for "
                    "the Time object is not set."
                )
            longitude = self.location.lon
        elif isinstance(longitude, EarthLocation):
            longitude = longitude.lon
        else:
            longitude = Longitude(longitude, u.degree, copy=False)

        theta = self._call_erfa(function, scales)

        if include_tio:
            sp = self._call_erfa(erfa.sp00, ("tt",))
            xp, yp = get_polar_motion(self)
            r = (
                rotation_matrix(longitude, "z")
                @ rotation_matrix(-yp, "x", unit=u.radian)
                @ rotation_matrix(-xp, "y", unit=u.radian)
                @ rotation_matrix(theta + sp, "z", unit=u.radian)
            )
            angle = np.arctan2(r[..., 0, 1], r[..., 0, 0]) << u.radian

        else:
            angle = longitude + (theta << u.radian)

        return Longitude(angle, u.hourangle)

    def _call_erfa(self, function, scales):
        erfa_parameters = [
            getattr(getattr(self, scale)._time, jd_part)
            for scale in scales
            for jd_part in ("jd1", "jd2_filled")
        ]

        result = function(*erfa_parameters)

        if self.masked:
            result[self.mask] = np.nan

        return result

    def get_delta_ut1_utc(self, iers_table=None, return_status=False):
        """Find UT1 - UTC differences by interpolating in IERS Table.

        Parameters
        ----------
        iers_table : `~astropy.utils.iers.IERS`, optional
            Table containing UT1-UTC differences from IERS Bulletins A
            and/or B.  Default: `~astropy.utils.iers.earth_orientation_table`
            (which in turn defaults to the combined version provided by
            `~astropy.utils.iers.IERS_Auto`).
        return_status : bool
            Whether to return status values.  If `False` (default), iers
            raises `IndexError` if any time is out of the range
            covered by the IERS table.

        Returns
        -------
        ut1_utc : float or float array
            UT1-UTC, interpolated in IERS Table
        status : int or int array
            Status values (if ``return_status=`True```)::
            ``astropy.utils.iers.FROM_IERS_B``
            ``astropy.utils.iers.FROM_IERS_A``
            ``astropy.utils.iers.FROM_IERS_A_PREDICTION``
            ``astropy.utils.iers.TIME_BEFORE_IERS_RANGE``
            ``astropy.utils.iers.TIME_BEYOND_IERS_RANGE``

        Notes
        -----
        In normal usage, UT1-UTC differences are calculated automatically
        on the first instance ut1 is needed.

        Examples
        --------
        To check in code whether any times are before the IERS table range::

            >>> from astropy.utils.iers import TIME_BEFORE_IERS_RANGE
            >>> t = Time(['1961-01-01', '2000-01-01'], scale='utc')
            >>> delta, status = t.get_delta_ut1_utc(return_status=True)  # doctest: +REMOTE_DATA
            >>> status == TIME_BEFORE_IERS_RANGE  # doctest: +REMOTE_DATA
            array([ True, False]...)
        """
        if iers_table is None:
            from astropy.utils.iers import earth_orientation_table

            iers_table = earth_orientation_table.get()

        return iers_table.ut1_utc(self.utc, return_status=return_status)

    def _get_delta_ut1_utc(self, jd1=None, jd2=None):
        if not hasattr(self, "_delta_ut1_utc"):
            from astropy.utils.iers import earth_orientation_table

            iers_table = earth_orientation_table.get()
            if jd1 is None:
                self_utc = self.utc
                jd1, jd2 = self_utc._time.jd1, self_utc._time.jd2_filled
                scale = "utc"
            else:
                scale = self.scale
            delta = iers_table.ut1_utc(jd1, jd2)
            if scale == "ut1":
                jd1_utc, jd2_utc = erfa.ut1utc(jd1, jd2, delta.to_value(u.s))
                delta = iers_table.ut1_utc(jd1_utc, jd2_utc)

            self._set_delta_ut1_utc(delta)

        return self._delta_ut1_utc

    def _set_delta_ut1_utc(self, val):
        del self.cache
        if hasattr(val, "to"):
            val = val.to(u.second).value
        val = self._match_shape(val)
        self._delta_ut1_utc = val

    delta_ut1_utc = property(_get_delta_ut1_utc, _set_delta_ut1_utc)
    """UT1 - UTC time scale offset"""

    def _get_delta_tdb_tt(self, jd1=None, jd2=None):
        if not hasattr(self, "_delta_tdb_tt"):
            if jd1 is None or jd2 is None:
                if self.scale not in ("tt", "tdb"):
                    raise ValueError(
                        "Accessing the delta_tdb_tt attribute is only "
                        "possible for TT or TDB time scales"
                    )
                else:
                    jd1 = self._time.jd1
                    jd2 = self._time.jd2_filled

            njd1, njd2 = erfa.tttai(jd1, jd2)
            njd1, njd2 = erfa.taiutc(njd1, njd2)
            ut = day_frac(njd1 - 0.5, njd2)[1]

            if self.location is None:
                self._delta_tdb_tt = erfa.dtdb(jd1, jd2, ut, 0.0, 0.0, 0.0)
            else:
                location = self.location
                lon = location.lon
                rxy = np.hypot(location.x, location.y)
                z = location.z
                self._delta_tdb_tt = erfa.dtdb(
                    jd1,
                    jd2,
                    ut,
                    lon.to_value(u.radian),
                    rxy.to_value(u.km),
                    z.to_value(u.km),
                )

        return self._delta_tdb_tt

    def _set_delta_tdb_tt(self, val):
        del self.cache
        if hasattr(val, "to"):
            val = val.to(u.second).value
        val = self._match_shape(val)
        self._delta_tdb_tt = val

    delta_tdb_tt = property(_get_delta_tdb_tt, _set_delta_tdb_tt)
    """TDB - TT time scale offset"""

    def __sub__(self, other):
        other_is_delta = not isinstance(other, Time)
        if other_is_delta:
            if not isinstance(other, TimeDelta):
                try:
                    other = TimeDelta(other)
                except Exception:
                    return NotImplemented

            out = self.replicate()
            if self.scale in other.SCALES:
                if other.scale not in (out.scale, None):
                    other = getattr(other, out.scale)
            else:
                if other.scale is None:
                    out._set_scale("tai")
                else:
                    if self.scale not in TIME_TYPES[other.scale]:
                        raise TypeError(
                            "Cannot subtract Time and TimeDelta instances "
                            f"with scales '{self.scale}' and '{other.scale}'"
                        )
                    out._set_scale(other.scale)
            for attr in ("_delta_ut1_utc", "_delta_tdb_tt"):
                if hasattr(out, attr):
                    delattr(out, attr)

        else:
            if other.scale not in self.SCALES:
                raise TypeError(
                    "Cannot subtract Time instances "
                    f"with scales '{self.scale}' and '{other.scale}'"
                )
            self_time = (
                self._time if self.scale in TIME_DELTA_SCALES else self.tai._time
            )
            out = TimeDelta(
                self_time.jd1, self_time.jd2, format="jd", scale=self_time.scale
            )

            if other.scale != out.scale:
                other = getattr(other, out.scale)

        jd1 = out._time.jd1 - other._time.jd1
        jd2 = out._time.jd2 - other._time.jd2

        out._time.jd1, out._time.jd2 = day_frac(jd1, jd2)

        if other_is_delta:
            out._set_scale(self.scale)

        return out

    def __add__(self, other):
        if isinstance(other, Time):
            raise OperandTypeError(self, other, "+")

        if not isinstance(other, TimeDelta):
            try:
                other = TimeDelta(other)
            except Exception:
                return NotImplemented

        out = self.replicate()
        if self.scale in other.SCALES:
            if other.scale not in (out.scale, None):
                other = getattr(other, out.scale)
        else:
            if other.scale is None:
                out._set_scale("tai")
            else:
                if self.scale not in TIME_TYPES[other.scale]:
                    raise TypeError(
                        "Cannot add Time and TimeDelta instances "
                        f"with scales '{self.scale}' and '{other.scale}'"
                    )
                out._set_scale(other.scale)
        for attr in ("_delta_ut1_utc", "_delta_tdb_tt"):
            if hasattr(out, attr):
                delattr(out, attr)

        jd1 = out._time.jd1 + other._time.jd1
        jd2 = out._time.jd2 + other._time.jd2

        out._time.jd1, out._time.jd2 = day_frac(jd1, jd2)

        out._set_scale(self.scale)

        return out

    def __radd__(self, other):
        return self.__add__(other)

    def mean(self, axis=None, dtype=None, out=None, keepdims=False, *, where=True):
        scale = self.scale
        if scale == "utc":
            self = self.tai
        result = super().mean(
            axis=axis, dtype=dtype, out=out, keepdims=keepdims, where=where
        )
        if scale == "utc":
            result = result.utc

        result.out_subfmt = self.out_subfmt

        location = self.location
        if self.location is not None:
            if self.location.shape:
                if axis is None:
                    axis_normalized = tuple(range(self.ndim))
                elif isinstance(axis, int):
                    axis_normalized = (axis,)
                else:
                    axis_normalized = axis

                sl = [slice(None)] * self.location.ndim
                for a in axis_normalized:
                    sl[a] = slice(0, 1)

                if np.any(self.location != self.location[tuple(sl)]):
                    raise ValueError(
                        "`location` must be constant over the reduction axes."
                    )

                if not keepdims:
                    for a in axis_normalized:
                        sl[a] = 0

                location = self.location[tuple(sl)]

        result.location = location
        return result

    def __array_function__(self, function, types, args, kwargs):
        if function in CUSTOM_FUNCTIONS:
            f = CUSTOM_FUNCTIONS[function]
            return f(*args, **kwargs)
        elif function in UNSUPPORTED_FUNCTIONS:
            return NotImplemented
        else:
            return super().__array_function__(function, types, args, kwargs)

    def to_datetime(self, timezone=None, leap_second_strict="raise"):
        tm = self.replicate(format="datetime")
        return tm._shaped_like_input(
            tm._time.to_value(timezone, leap_second_strict=leap_second_strict)
        )

    to_datetime.__doc__ = TimeDatetime.to_value.__doc__


class TimeDeltaMissingUnitWarning(AstropyDeprecationWarning):

    pass


class TimeDelta(TimeBase):
    """
    Represent the time difference between two times.

    A TimeDelta object is initialized with one or more times in the ``val``
    argument.  The input times in ``val`` must conform to the specified
    ``format``.  The optional ``val2`` time input should be supplied only for
    numeric input formats (e.g. JD) where very high precision (better than
    64-bit precision) is required.

    The allowed values for ``format`` can be listed with::

      >>> list(TimeDelta.FORMATS)
      ['sec', 'jd', 'datetime']

    Note that for time differences, the scale can be among three groups:
    geocentric ('tai', 'tt', 'tcg'), barycentric ('tcb', 'tdb'), and rotational
    ('ut1'). Within each of these, the scales for time differences are the
    same. Conversion between geocentric and barycentric is possible, as there
    is only a scale factor change, but one cannot convert to or from 'ut1', as
    this requires knowledge of the actual times, not just their difference. For
    a similar reason, 'utc' is not a valid scale for a time difference: a UTC
    day is not always 86400 seconds.

    For more information see:

    - https://docs.astropy.org/en/stable/time/
    - https://docs.astropy.org/en/stable/time/index.html#time-deltas

    Parameters
    ----------
    val : sequence, ndarray, number, `~astropy.units.Quantity` or `~astropy.time.TimeDelta` object
        Value(s) to initialize the time difference(s). Any quantities will
        be converted appropriately (with care taken to avoid rounding
        errors for regular time units).
    val2 : sequence, ndarray, number, or `~astropy.units.Quantity`; optional
        Additional values, as needed to preserve precision.
    format : str, optional
        Format of input value(s). For numerical inputs without units,
        "jd" is assumed and values are interpreted as days.
        A deprecation warning is raised in this case. To avoid the warning,
        either specify the format or add units to the input values.
    scale : str, optional
        Time scale of input value(s), must be one of the following values:
        ('tdb', 'tt', 'ut1', 'tcg', 'tcb', 'tai'). If not given (or
        ``None``), the scale is arbitrary; when added or subtracted from a
        ``Time`` instance, it will be used without conversion.
    copy : bool, optional
        Make a copy of the input values
    """

    SCALES = TIME_DELTA_SCALES
    """List of time delta scales."""

    FORMATS = TIME_DELTA_FORMATS
    """Dict of time delta formats."""

    info = TimeDeltaInfo()

    def __new__(
        cls,
        val,
        val2=None,
        format=None,
        scale=None,
        precision=None,
        in_subfmt=None,
        out_subfmt=None,
        location=None,
        copy=False,
    ):
        if isinstance(val, TimeDelta):
            self = val.replicate(format=format, copy=copy, cls=cls)
        else:
            self = super().__new__(cls)

        return self

    def __init__(self, val, val2=None, format=None, scale=None, copy=False):
        if isinstance(val, TimeDelta):
            if scale is not None:
                self._set_scale(scale)
        else:
            format = format or self._get_format(val)
            self._init_from_vals(val, val2, format, scale, copy)

            if scale is not None:
                self.SCALES = TIME_DELTA_TYPES[scale]

    @staticmethod
    def _get_format(val):
        if isinstance(val, timedelta):
            return "datetime"

        if getattr(val, "unit", None) is None:
            warn(
                "Numerical value without unit or explicit format passed to"
                " TimeDelta, assuming days",
                TimeDeltaMissingUnitWarning,
            )

        return "jd"

    def replicate(self, *args, **kwargs):
        out = super().replicate(*args, **kwargs)
        out.SCALES = self.SCALES
        return out

    def to_datetime(self):
        tm = self.replicate(format="datetime")
        return tm._shaped_like_input(tm._time.value)

    def _set_scale(self, scale):
        if scale == self.scale:
            return
        if scale not in self.SCALES:
            raise ValueError(
                "Scale {scale!r} is not in the allowed scales {sorted(self.SCALES)}"
            )

        scale_offset = SCALE_OFFSETS[(self.scale, scale)]
        if scale_offset is None:
            self._time.scale = scale
        else:
            jd1, jd2 = self._time.jd1, self._time.jd2
            offset1, offset2 = day_frac(jd1, jd2, factor=scale_offset)
            self._time = self.FORMATS[self.format](
                jd1 + offset1,
                jd2 + offset2,
                scale,
                self.precision,
                self.in_subfmt,
                self.out_subfmt,
                from_jd=True,
            )

    def _add_sub(self, other, op):
        if not isinstance(other, TimeDelta):
            try:
                other = TimeDelta(other)
            except Exception:
                return NotImplemented

        if (
            self.scale is not None
            and self.scale not in other.SCALES
            or other.scale is not None
            and other.scale not in self.SCALES
        ):
            raise TypeError(
                "Cannot add TimeDelta instances with scales '{}' and '{}'".format(
                    self.scale, other.scale
                )
            )

        if self.scale is not None or other.scale is None:
            out = self.replicate()
            if other.scale is not None:
                other = getattr(other, self.scale)
        else:
            out = other.replicate()

        jd1 = op(self._time.jd1, other._time.jd1)
        jd2 = op(self._time.jd2, other._time.jd2)

        out._time.jd1, out._time.jd2 = day_frac(jd1, jd2)

        return out

    def __add__(self, other):
        if isinstance(other, Time):
            return other.__add__(self)

        return self._add_sub(other, operator.add)

    def __sub__(self, other):
        if isinstance(other, Time):
            raise OperandTypeError(self, other, "-")

        return self._add_sub(other, operator.sub)

    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        out = self.__sub__(other)
        return -out

    def __neg__(self):
        new = self.copy()
        new._time.jd1 = -self._time.jd1
        new._time.jd2 = -self._time.jd2
        return new

    def __abs__(self):
        jd1, jd2 = self._time.jd1, self._time.jd2
        negative = jd1 + jd2 < 0
        new = self.copy()
        new._time.jd1 = np.where(negative, -jd1, jd1)
        new._time.jd2 = np.where(negative, -jd2, jd2)
        return new

    def __mul__(self, other):
        if isinstance(other, Time):
            raise OperandTypeError(self, other, "*")
        elif (isinstance(other, u.UnitBase) and other == u.dimensionless_unscaled) or (
            isinstance(other, str) and other == ""
        ):
            return self.copy()

        try:
            other = u.Quantity(other, u.dimensionless_unscaled, copy=False)
        except Exception:
            try:
                return self.to(u.day) * other
            except Exception:
                return NotImplemented

        jd1, jd2 = day_frac(self.jd1, self.jd2, factor=other.value)
        out = TimeDelta(jd1, jd2, format="jd", scale=self.scale)

        if self.format != "jd":
            out = out.replicate(format=self.format)
        return out

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if (isinstance(other, u.UnitBase) and other == u.dimensionless_unscaled) or (
            isinstance(other, str) and other == ""
        ):
            return self.copy()

        try:
            other = u.Quantity(other, u.dimensionless_unscaled, copy=False)
        except Exception:
            try:
                return self.to(u.day) / other
            except Exception:
                return NotImplemented

        jd1, jd2 = day_frac(self.jd1, self.jd2, divisor=other.value)
        out = TimeDelta(jd1, jd2, format="jd", scale=self.scale)

        if self.format != "jd":
            out = out.replicate(format=self.format)
        return out

    def __rtruediv__(self, other):
        return other / self.to(u.day)

    def to(self, unit, equivalencies=[]):
        return u.Quantity(self._time.jd1 + self._time.jd2, u.day).to(
            unit, equivalencies=equivalencies
        )

    def to_value(self, *args, **kwargs):
        if not (args or kwargs):
            raise TypeError("to_value() missing required format or unit argument")

        if "format" in kwargs or (
            args != () and (args[0] is None or args[0] in self.FORMATS)
        ):
            return super().to_value(*args, **kwargs)

        if args:
            try:
                unit = u.Unit(args[0])
            except ValueError as exc:
                raise ValueError(
                    "first argument is not one of the known "
                    f"formats ({list(self.FORMATS)}) and failed to parse as a unit."
                ) from exc
            args = (unit,) + args[1:]

        return u.Quantity(self._time.jd1 + self._time.jd2, u.day).to_value(
            *args, **kwargs
        )

    def _make_value_equivalent(self, item, value):
        if not isinstance(value, TimeDelta):
            try:
                value = self.__class__(value, scale=self.scale, format=self.format)
            except Exception as err:
                raise ValueError(
                    f"cannot convert value to a compatible TimeDelta object: {err}"
                )
        return value

    def isclose(self, other, atol=None, rtol=0.0):
        try:
            other_day = other.to_value(u.day)
        except Exception as err:
            raise TypeError(f"'other' argument must support conversion to days: {err}")

        if atol is None:
            atol = np.finfo(float).eps * u.day

        if not isinstance(atol, (u.Quantity, TimeDelta)):
            raise TypeError(
                "'atol' argument must be a Quantity or TimeDelta instance, got "
                f"{atol.__class__.__name__} instead"
            )

        return np.isclose(
            self.to_value(u.day), other_day, rtol=rtol, atol=atol.to_value(u.day)
        )


class ScaleValueError(Exception):
    pass


def _make_array(val, copy=False):
    if isinstance(val, (tuple, list)) and len(val) > 0 and isinstance(val[0], Time):
        dtype = object
    else:
        dtype = None

    val = np.array(val, copy=copy, subok=True, dtype=dtype)

    if val.dtype.kind == "f" and val.dtype.itemsize >= np.dtype(np.float64).itemsize:
        pass
    elif val.dtype.kind in "OSUMaV":
        pass
    else:
        val = np.asanyarray(val, dtype=np.float64)

    return val


def _check_for_masked_and_fill(val, val2):

    def get_as_filled_ndarray(mask, val):
        fill_value = None

        if np.any(val.mask):
            mask = mask | val.mask

            val_unmasked = val.compressed()
            if len(val_unmasked) > 0:
                fill_value = val_unmasked[0]

        val = val.filled(fill_value)

        return mask, val

    mask = False
    if isinstance(val, np.ma.MaskedArray):
        mask, val = get_as_filled_ndarray(mask, val)
    if isinstance(val2, np.ma.MaskedArray):
        mask, val2 = get_as_filled_ndarray(mask, val2)

    return mask, val, val2


class OperandTypeError(TypeError):
    def __init__(self, left, right, op=None):
        op_string = "" if op is None else f" for {op}"
        super().__init__(
            "Unsupported operand type(s){}: '{}' and '{}'".format(
                op_string, left.__class__.__name__, right.__class__.__name__
            )
        )


def _check_leapsec():
    global _LEAP_SECONDS_CHECK
    if _LEAP_SECONDS_CHECK != _LeapSecondsCheck.DONE:
        with _LEAP_SECONDS_LOCK:
            if _LEAP_SECONDS_CHECK == _LeapSecondsCheck.NOT_STARTED:
                _LEAP_SECONDS_CHECK = _LeapSecondsCheck.RUNNING
                update_leap_seconds()
                _LEAP_SECONDS_CHECK = _LeapSecondsCheck.DONE


def update_leap_seconds(files=None):
    try:
        from astropy.utils import iers

        table = iers.LeapSeconds.auto_open(files)
        return erfa.leap_seconds.update(table)

    except Exception as exc:
        warn(
            f"leap-second auto-update failed due to the following exception: {exc!r}",
            AstropyWarning,
        )
        return 0
