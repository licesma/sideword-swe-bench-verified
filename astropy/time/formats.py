import datetime
import fnmatch
import re
import time
import warnings
from collections import OrderedDict, defaultdict
from decimal import Decimal

import erfa
import numpy as np

import astropy.units as u
from astropy.utils.decorators import classproperty, lazyproperty
from astropy.utils.exceptions import AstropyDeprecationWarning, AstropyUserWarning

from . import _parse_times, conf, utils
from .utils import day_frac, quantity_day_frac, two_product, two_sum

__all__ = [
    "AstropyDatetimeLeapSecondWarning",
    "TimeFormat",
    "TimeJD",
    "TimeMJD",
    "TimeFromEpoch",
    "TimeUnix",
    "TimeUnixTai",
    "TimeCxcSec",
    "TimeGPS",
    "TimeDecimalYear",
    "TimePlotDate",
    "TimeUnique",
    "TimeDatetime",
    "TimeString",
    "TimeISO",
    "TimeISOT",
    "TimeFITS",
    "TimeYearDayTime",
    "TimeEpochDate",
    "TimeBesselianEpoch",
    "TimeJulianEpoch",
    "TimeDeltaFormat",
    "TimeDeltaSec",
    "TimeDeltaJD",
    "TimeEpochDateString",
    "TimeBesselianEpochString",
    "TimeJulianEpochString",
    "TIME_FORMATS",
    "TIME_DELTA_FORMATS",
    "TimezoneInfo",
    "TimeDeltaDatetime",
    "TimeDatetime64",
    "TimeYMDHMS",
    "TimeNumeric",
    "TimeDeltaNumeric",
]

__doctest_skip__ = ["TimePlotDate"]

TIME_FORMATS = OrderedDict()
TIME_DELTA_FORMATS = OrderedDict()

FITS_DEPRECATED_SCALES = {
    "TDT": "tt",
    "ET": "tt",
    "GMT": "utc",
    "UT": "utc",
    "IAT": "tai",
}


class AstropyDatetimeLeapSecondWarning(AstropyUserWarning):
    pass


def _regexify_subfmts(subfmts):
    new_subfmts = []
    for subfmt_tuple in subfmts:
        subfmt_in = subfmt_tuple[1]
        if isinstance(subfmt_in, str):
            for strptime_code, regex in (
                ("%Y", r"(?P<year>\d\d\d\d)"),
                ("%m", r"(?P<mon>\d{1,2})"),
                ("%d", r"(?P<mday>\d{1,2})"),
                ("%H", r"(?P<hour>\d{1,2})"),
                ("%M", r"(?P<min>\d{1,2})"),
                ("%S", r"(?P<sec>\d{1,2})"),
            ):
                subfmt_in = subfmt_in.replace(strptime_code, regex)

            if "%" not in subfmt_in:
                subfmt_tuple = (
                    subfmt_tuple[0],
                    re.compile(subfmt_in + "$"),
                    subfmt_tuple[2],
                )
        new_subfmts.append(subfmt_tuple)

    return tuple(new_subfmts)


class TimeFormat:

    _default_scale = "utc"
    subfmts = ()
    _registry = TIME_FORMATS

    def __init__(
        self, val1, val2, scale, precision, in_subfmt, out_subfmt, from_jd=False
    ):
        self.scale = scale
        self.precision = precision
        self.in_subfmt = in_subfmt
        self.out_subfmt = out_subfmt

        self._jd1, self._jd2 = None, None

        if from_jd:
            self.jd1 = val1
            self.jd2 = val2
        else:
            val1, val2 = self._check_val_type(val1, val2)
            self.set_jds(val1, val2)

    def __init_subclass__(cls, **kwargs):
        if "name" in cls.__dict__ and cls.name != "astropy_time":
            if "value" in cls.__dict__ and not hasattr(cls.value, "fget"):
                raise ValueError("If defined, 'value' must be a property")

            cls._registry[cls.name] = cls

        if "subfmts" in cls.__dict__:
            cls.subfmts = _regexify_subfmts(cls.subfmts)

        return super().__init_subclass__(**kwargs)

    @classmethod
    def _get_allowed_subfmt(cls, subfmt):
        try:
            cls._select_subfmts(subfmt)
        except ValueError:
            subfmt = "*"
        return subfmt

    @property
    def in_subfmt(self):
        return self._in_subfmt

    @in_subfmt.setter
    def in_subfmt(self, subfmt):
        self._select_subfmts(subfmt)
        self._in_subfmt = subfmt

    @property
    def out_subfmt(self):
        return self._out_subfmt

    @out_subfmt.setter
    def out_subfmt(self, subfmt):
        self._select_subfmts(subfmt)
        self._out_subfmt = subfmt

    @property
    def jd1(self):
        return self._jd1

    @jd1.setter
    def jd1(self, jd1):
        self._jd1 = _validate_jd_for_storage(jd1)
        if self._jd2 is not None:
            self._jd1, self._jd2 = _broadcast_writeable(self._jd1, self._jd2)

    @property
    def jd2(self):
        return self._jd2

    @jd2.setter
    def jd2(self, jd2):
        self._jd2 = _validate_jd_for_storage(jd2)
        if self._jd1 is not None:
            self._jd1, self._jd2 = _broadcast_writeable(self._jd1, self._jd2)

    def __len__(self):
        return len(self.jd1)

    @property
    def scale(self):
        self._scale = self._check_scale(self._scale)
        return self._scale

    @scale.setter
    def scale(self, val):
        self._scale = val

    def mask_if_needed(self, value):
        if self.masked:
            value = np.ma.array(value, mask=self.mask, copy=False)
        return value

    @property
    def mask(self):
        if "mask" not in self.cache:
            self.cache["mask"] = np.isnan(self.jd2)
            if self.cache["mask"].shape:
                self.cache["mask"].flags.writeable = False
        return self.cache["mask"]

    @property
    def masked(self):
        if "masked" not in self.cache:
            self.cache["masked"] = bool(np.any(self.mask))
        return self.cache["masked"]

    @property
    def jd2_filled(self):
        return np.nan_to_num(self.jd2) if self.masked else self.jd2

    @property
    def precision(self):
        return self._precision

    @precision.setter
    def precision(self, val):
        if not isinstance(val, int) or val < 0 or val > 9:
            raise ValueError("precision attribute must be an int between 0 and 9")
        self._precision = val

    @lazyproperty
    def cache(self):
        return defaultdict(dict)

    def _check_val_type(self, val1, val2):
        isfinite1 = np.isfinite(val1)
        if val1.size > 1:
            isfinite1 = (
                isfinite1.all()
            )
        elif val1.size == 0:
            isfinite1 = False
        ok1 = (
            val1.dtype.kind == "f"
            and val1.dtype.itemsize >= 8
            and isfinite1
            or val1.size == 0
        )
        ok2 = (
            val2 is None
            or (
                val2.dtype.kind == "f"
                and val2.dtype.itemsize >= 8
                and not np.any(np.isinf(val2))
            )
            or val2.size == 0
        )
        if not (ok1 and ok2):
            raise TypeError(
                f"Input values for {self.name} class must be finite doubles"
            )

        if getattr(val1, "unit", None) is not None:
            val1 = u.Quantity(val1, copy=False)
            if val2 is not None:
                val2 = u.Quantity(val2, copy=False)

            try:
                val1, val2 = quantity_day_frac(val1, val2)
            except u.UnitsError:
                raise u.UnitConversionError(
                    "only quantities with time units can be "
                    "used to instantiate Time instances."
                )
            factor = 1.0 / getattr(self, "unit", 1.0)
            if factor != 1.0:
                val1, carry = two_product(val1, factor)
                carry += val2 * factor
                val1, val2 = two_sum(val1, carry)

        elif getattr(val2, "unit", None) is not None:
            raise TypeError("Cannot mix float and Quantity inputs")

        if val2 is None:
            val2 = np.array(0, dtype=val1.dtype)

        def asarray_or_scalar(val):
            return np.asarray(val) if isinstance(val, np.ndarray) else val

        return asarray_or_scalar(val1), asarray_or_scalar(val2)

    def _check_scale(self, scale):
        if scale is None:
            scale = self._default_scale

        if scale not in TIME_SCALES:
            raise ScaleValueError(
                f"Scale value '{scale}' not in allowed values {TIME_SCALES}"
            )

        return scale

    def set_jds(self, val1, val2):
        raise NotImplementedError

    def to_value(self, parent=None, out_subfmt=None):
        if out_subfmt is not None:
            out_subfmt_orig = self.out_subfmt
            try:
                self.out_subfmt = out_subfmt
                value = self.value
            finally:
                self.out_subfmt = out_subfmt_orig
        else:
            value = self.value

        return self.mask_if_needed(value)

    @property
    def value(self):
        raise NotImplementedError

    @classmethod
    def _select_subfmts(cls, pattern):
        if not isinstance(pattern, str):
            raise ValueError("subfmt attribute must be a string")
        elif pattern == "*":
            return cls.subfmts

        subfmts = [x for x in cls.subfmts if fnmatch.fnmatchcase(x[0], pattern)]
        if len(subfmts) == 0:
            if len(cls.subfmts) == 0:
                raise ValueError(f"subformat not allowed for format {cls.name}")
            else:
                subfmt_names = [x[0] for x in cls.subfmts]
                raise ValueError(
                    f"subformat {pattern!r} must match one of "
                    f"{subfmt_names} for format {cls.name}"
                )

        return subfmts


class TimeNumeric(TimeFormat):
    subfmts = (
        ("float", np.float64, None, np.add),
        ("long", np.longdouble, utils.longdouble_to_twoval, utils.twoval_to_longdouble),
        ("decimal", np.object_, utils.decimal_to_twoval, utils.twoval_to_decimal),
        ("str", np.str_, utils.decimal_to_twoval, utils.twoval_to_string),
        ("bytes", np.bytes_, utils.bytes_to_twoval, utils.twoval_to_bytes),
    )

    def _check_val_type(self, val1, val2):
        orig_val2_is_none = val2 is None

        if val1.dtype.kind == "f":
            val1, val2 = super()._check_val_type(val1, val2)
        elif not orig_val2_is_none or not (
            val1.dtype.kind in "US"
            or (
                val1.dtype.kind == "O"
                and all(isinstance(v, Decimal) for v in val1.flat)
            )
        ):
            raise TypeError(
                f"for {self.name} class, input should be doubles, string, or Decimal, "
                "and second values are only allowed for doubles."
            )

        val_dtype = (
            val1.dtype if orig_val2_is_none else np.result_type(val1.dtype, val2.dtype)
        )
        subfmts = self._select_subfmts(self.in_subfmt)
        for subfmt, dtype, convert, _ in subfmts:
            if np.issubdtype(val_dtype, dtype):
                break
        else:
            raise ValueError("input type not among selected sub-formats.")

        if convert is not None:
            try:
                val1, val2 = convert(val1, val2)
            except Exception:
                raise TypeError(
                    f"for {self.name} class, input should be (long) doubles, string, "
                    "or Decimal, and second values are only allowed for "
                    "(long) doubles."
                )

        return val1, val2

    def to_value(self, jd1=None, jd2=None, parent=None, out_subfmt=None):
        if self.__class__.value.fget is not self.__class__.to_value:
            return self.value

        if jd1 is None:
            jd1 = self.jd1
        if jd2 is None:
            jd2 = self.jd2
        if out_subfmt is None:
            out_subfmt = self.out_subfmt
        subfmt = self._select_subfmts(out_subfmt)[0]
        kwargs = {}
        if subfmt[0] in ("str", "bytes"):
            unit = getattr(self, "unit", 1)
            digits = int(np.ceil(np.log10(unit / np.finfo(float).eps)))
            kwargs["fmt"] = f".{digits}f"
        value = subfmt[3](jd1, jd2, **kwargs)
        return self.mask_if_needed(value)

    value = property(to_value)


class TimeJD(TimeNumeric):

    name = "jd"

    def set_jds(self, val1, val2):
        self._check_scale(self._scale)
        self.jd1, self.jd2 = day_frac(val1, val2)


class TimeMJD(TimeNumeric):

    name = "mjd"

    def set_jds(self, val1, val2):
        self._check_scale(self._scale)
        jd1, jd2 = day_frac(val1, val2)
        jd1 += erfa.DJM0
        self.jd1, self.jd2 = day_frac(jd1, jd2)

    def to_value(self, **kwargs):
        jd1 = self.jd1 - erfa.DJM0
        jd2 = self.jd2
        return super().to_value(jd1=jd1, jd2=jd2, **kwargs)

    value = property(to_value)


def _check_val_type_not_quantity(format_name, val1, val2):
    if hasattr(val1, "to") and getattr(val1, "unit", None) is not None:
        raise ValueError(
            f"cannot use Quantities for {format_name!r} format, as the unit of year "
            "is defined as 365.25 days, while the length of year is variable "
            "in this format. Use float instead."
        )


class TimeDecimalYear(TimeNumeric):

    name = "decimalyear"

    def _check_val_type(self, val1, val2):
        _check_val_type_not_quantity(self.name, val1, val2)
        return super()._check_val_type(val1, val2)

    def set_jds(self, val1, val2):
        self._check_scale(self._scale)

        sum12, err12 = two_sum(val1, val2)
        iy_start = np.trunc(sum12).astype(int)
        extra, y_frac = two_sum(sum12, -iy_start)
        y_frac += extra + err12

        val = (val1 + val2).astype(np.double)
        iy_start = np.trunc(val).astype(int)

        imon = np.ones_like(iy_start)
        iday = np.ones_like(iy_start)
        ihr = np.zeros_like(iy_start)
        imin = np.zeros_like(iy_start)
        isec = np.zeros_like(y_frac)

        scale = self.scale.upper().encode("ascii")
        jd1_start, jd2_start = erfa.dtf2d(scale, iy_start, imon, iday, ihr, imin, isec)
        jd1_end, jd2_end = erfa.dtf2d(scale, iy_start + 1, imon, iday, ihr, imin, isec)

        t_start = Time(jd1_start, jd2_start, scale=self.scale, format="jd")
        t_end = Time(jd1_end, jd2_end, scale=self.scale, format="jd")
        t_frac = t_start + (t_end - t_start) * y_frac

        self.jd1, self.jd2 = day_frac(t_frac.jd1, t_frac.jd2)

    def to_value(self, **kwargs):
        scale = self.scale.upper().encode("ascii")
        iy_start, ims, ids, ihmsfs = erfa.d2dtf(
            scale, 0, self.jd1, self.jd2_filled
        )
        imon = np.ones_like(iy_start)
        iday = np.ones_like(iy_start)
        ihr = np.zeros_like(iy_start)
        imin = np.zeros_like(iy_start)
        isec = np.zeros_like(self.jd1)

        scale = self.scale.upper().encode("ascii")
        jd1_start, jd2_start = erfa.dtf2d(scale, iy_start, imon, iday, ihr, imin, isec)
        jd1_end, jd2_end = erfa.dtf2d(scale, iy_start + 1, imon, iday, ihr, imin, isec)
        dt = (self.jd1 - jd1_start) + (self.jd2 - jd2_start)
        dt_end = (jd1_end - jd1_start) + (jd2_end - jd2_start)
        decimalyear = iy_start + dt / dt_end

        return super().to_value(jd1=decimalyear, jd2=np.float64(0.0), **kwargs)

    value = property(to_value)


class TimeFromEpoch(TimeNumeric):

    @classproperty(lazy=True)
    def _epoch(cls):
        return Time(
            cls.epoch_val,
            cls.epoch_val2,
            scale=cls.epoch_scale,
            format=cls.epoch_format,
        )

    @property
    def epoch(self):
        return self._epoch

    def set_jds(self, val1, val2):

        day, frac = day_frac(val1, val2, divisor=1.0 / self.unit)

        jd1 = self.epoch.jd1 + day
        jd2 = self.epoch.jd2 + frac

        if self.epoch.scale == self.scale:
            jd1_extra = np.round(jd2) if jd2.shape else round(jd2.item())
            jd1 += jd1_extra
            jd2 -= jd1_extra

            self.jd1, self.jd2 = jd1, jd2
            return

        try:
            tm = getattr(
                Time(jd1, jd2, scale=self.epoch_scale, format="jd"), self.scale
            )
        except Exception as err:
            raise ScaleValueError(
                f"Cannot convert from '{self.name}' epoch scale '{self.epoch_scale}' "
                f"to specified scale '{self.scale}', got error:\n{err}"
            ) from err

        self.jd1, self.jd2 = day_frac(tm._time.jd1, tm._time.jd2)

    def to_value(self, parent=None, **kwargs):
        if self.scale != self.epoch_scale:
            if parent is None:
                raise ValueError("cannot compute value without parent Time object")
            try:
                tm = getattr(parent, self.epoch_scale)
            except Exception as err:
                raise ScaleValueError(
                    f"Cannot convert from '{self.name}' epoch scale "
                    f"'{self.epoch_scale}' to specified scale '{self.scale}', "
                    f"got error:\n{err}"
                ) from err

            jd1, jd2 = tm._time.jd1, tm._time.jd2
        else:
            jd1, jd2 = self.jd1, self.jd2

        factor = 1.0 / self.unit
        time_from_epoch1 = (jd1 - self.epoch.jd1) * factor
        time_from_epoch2 = (jd2 - self.epoch.jd2) * factor

        return super().to_value(jd1=time_from_epoch1, jd2=time_from_epoch2, **kwargs)

    value = property(to_value)

    @property
    def _default_scale(self):
        return self.epoch_scale


class TimeUnix(TimeFromEpoch):

    name = "unix"
    unit = 1.0 / erfa.DAYSEC
    epoch_val = "1970-01-01 00:00:00"
    epoch_val2 = None
    epoch_scale = "utc"
    epoch_format = "iso"


class TimeUnixTai(TimeUnix):
    """
    Unix time (TAI): SI seconds elapsed since 1970-01-01 00:00:00 TAI (see caveats).

    This will generally differ from standard (UTC) Unix time by the cumulative
    integral number of leap seconds introduced into UTC since 1972-01-01 UTC
    plus the initial offset of 10 seconds at that date.

    This convention matches the definition of linux CLOCK_TAI
    (https://www.cl.cam.ac.uk/~mgk25/posix-clocks.html),
    and the Precision Time Protocol
    (https://en.wikipedia.org/wiki/Precision_Time_Protocol), which
    is also used by the White Rabbit protocol in High Energy Physics:
    https://white-rabbit.web.cern.ch.

    Caveats:

    - Before 1972, fractional adjustments to UTC were made, so the difference
      between ``unix`` and ``unix_tai`` time is no longer an integer.
    - Because of the fractional adjustments, to be very precise, ``unix_tai``
      is the number of seconds since ``1970-01-01 00:00:00 TAI`` or equivalently
      ``1969-12-31 23:59:51.999918 UTC``.  The difference between TAI and UTC
      at that epoch was 8.000082 sec.
    - On the day of a positive leap second the difference between ``unix`` and
      ``unix_tai`` times increases linearly through the day by 1.0. See also the
      documentation for the `~astropy.time.TimeUnix` class.
    - Negative leap seconds are possible, though none have been needed to date.

    Examples
    --------
      >>> # get the current offset between TAI and UTC
      >>> from astropy.time import Time
      >>> t = Time('2020-01-01', scale='utc')
      >>> t.unix_tai - t.unix
      37.0

      >>> # Before 1972, the offset between TAI and UTC was not integer
      >>> t = Time('1970-01-01', scale='utc')
      >>> t.unix_tai - t.unix  # doctest: +FLOAT_CMP
      8.000082

      >>> # Initial offset of 10 seconds in 1972
      >>> t = Time('1972-01-01', scale='utc')
      >>> t.unix_tai - t.unix
      10.0
    """

    name = "unix_tai"
    epoch_val = "1970-01-01 00:00:00"
    epoch_scale = "tai"


class TimeCxcSec(TimeFromEpoch):

    name = "cxcsec"
    unit = 1.0 / erfa.DAYSEC
    epoch_val = "1998-01-01 00:00:00"
    epoch_val2 = None
    epoch_scale = "tt"
    epoch_format = "iso"


class TimeGPS(TimeFromEpoch):

    name = "gps"
    unit = 1.0 / erfa.DAYSEC
    epoch_val = "1980-01-06 00:00:19"
    epoch_val2 = None
    epoch_scale = "tai"
    epoch_format = "iso"


class TimePlotDate(TimeFromEpoch):
    """
    Matplotlib `~matplotlib.pyplot.plot_date` input:
    1 + number of days from 0001-01-01 00:00:00 UTC.

    This can be used directly in the matplotlib `~matplotlib.pyplot.plot_date`
    function::

      >>> import matplotlib.pyplot as plt
      >>> jyear = np.linspace(2000, 2001, 20)
      >>> t = Time(jyear, format='jyear', scale='utc')
      >>> plt.plot_date(t.plot_date, jyear)
      >>> plt.gcf().autofmt_xdate()  # orient date labels at a slant
      >>> plt.draw()

    For example, 730120.0003703703 is midnight on January 1, 2000.
    """

    name = "plot_date"
    unit = 1.0
    epoch_val = 1721424.5
    epoch_val2 = None
    epoch_scale = "utc"
    epoch_format = "jd"

    @lazyproperty
    def epoch(self):
        try:
            from matplotlib.dates import get_epoch
        except ImportError:
            _epoch = self._epoch
        else:
            epoch_utc = get_epoch()
            from erfa import ErfaWarning

            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=ErfaWarning)
                _epoch = Time(epoch_utc, scale="utc", format="isot")
            _epoch.format = "jd"

        return _epoch


class TimeStardate(TimeFromEpoch):

    name = "stardate"
    unit = 0.397766856
    epoch_val = "2318-07-05 11:00:00"
    epoch_val2 = None
    epoch_scale = "tai"
    epoch_format = "iso"


class TimeUnique(TimeFormat):
    pass


class TimeAstropyTime(TimeUnique):

    name = "astropy_time"

    def __new__(
        cls, val1, val2, scale, precision, in_subfmt, out_subfmt, from_jd=False
    ):
        val1_0 = val1.flat[0]
        if not (
            isinstance(val1_0, Time)
            and all(type(val) is type(val1_0) for val in val1.flat)
        ):
            raise TypeError(
                f"Input values for {cls.name} class must all be the same "
                "astropy Time type."
            )

        if scale is None:
            scale = val1_0.scale

        if val1.shape:
            vals = [getattr(val, scale)._time for val in val1]
            jd1 = np.concatenate([np.atleast_1d(val.jd1) for val in vals])
            jd2 = np.concatenate([np.atleast_1d(val.jd2) for val in vals])

            if any(tm.location is not None for tm in val1):
                if any(tm.location is None for tm in val1):
                    raise ValueError(
                        "cannot concatenate times unless all locations "
                        "are set or no locations are set"
                    )
                locations = []
                for tm in val1:
                    location = np.broadcast_to(
                        tm.location, tm._time.jd1.shape, subok=True
                    )
                    locations.append(np.atleast_1d(location))

                location = np.concatenate(locations)

            else:
                location = None
        else:
            val = getattr(val1_0, scale)._time
            jd1, jd2 = val.jd1, val.jd2
            location = val1_0.location

        OutTimeFormat = val1_0._time.__class__
        self = OutTimeFormat(
            jd1, jd2, scale, precision, in_subfmt, out_subfmt, from_jd=True
        )

        self._location = location

        return self


class TimeDatetime(TimeUnique):
    """
    Represent date as Python standard library `~datetime.datetime` object.

    Example::

      >>> from astropy.time import Time
      >>> from datetime import datetime
      >>> t = Time(datetime(2000, 1, 2, 12, 0, 0), scale='utc')
      >>> t.iso
      '2000-01-02 12:00:00.000'
      >>> t.tt.datetime
      datetime.datetime(2000, 1, 2, 12, 1, 4, 184000)
    """

    name = "datetime"

    def _check_val_type(self, val1, val2):
        if not all(isinstance(val, datetime.datetime) for val in val1.flat):
            raise TypeError(
                f"Input values for {self.name} class must be datetime objects"
            )
        if val2 is not None:
            raise ValueError(
                f"{self.name} objects do not accept a val2 but you provided {val2}"
            )
        return val1, None

    def set_jds(self, val1, val2):
        iterator = np.nditer(
            [val1, None, None, None, None, None, None],
            flags=["refs_ok", "zerosize_ok"],
            op_dtypes=[None] + 5 * [np.intc] + [np.double],
        )
        for val, iy, im, id, ihr, imin, dsec in iterator:
            dt = val.item()

            if dt.tzinfo is not None:
                dt = (dt - dt.utcoffset()).replace(tzinfo=None)

            iy[...] = dt.year
            im[...] = dt.month
            id[...] = dt.day
            ihr[...] = dt.hour
            imin[...] = dt.minute
            dsec[...] = dt.second + dt.microsecond / 1e6

        jd1, jd2 = erfa.dtf2d(
            self.scale.upper().encode("ascii"), *iterator.operands[1:]
        )
        self.jd1, self.jd2 = day_frac(jd1, jd2)

    def to_value(
        self, timezone=None, leap_second_strict="raise", parent=None, out_subfmt=None
    ):
        """
        Convert to (potentially timezone-aware) `~datetime.datetime` object.

        If ``timezone`` is not ``None``, return a timezone-aware datetime object.

        Since the `~datetime.datetime` class does not natively handle leap seconds, the
        behavior when converting a time within a leap second is controlled by the
        ``leap_second_strict`` argument. For example::

          >>> from astropy.time import Time
          >>> t = Time("2015-06-30 23:59:60.500")
          >>> print(t.to_datetime(leap_second_strict='silent'))
          2015-07-01 00:00:00.500000

        Parameters
        ----------
        timezone : {`~datetime.tzinfo`, None}, optional
            If not `None`, return timezone-aware datetime.
        leap_second_strict : str, optional
            If ``raise`` (default), raise an exception if the time is within a leap
            second. If ``warn`` then issue a warning. If ``silent`` then silently
            handle the leap second.

        Returns
        -------
        `~datetime.datetime`
            If ``timezone`` is not ``None``, output will be timezone-aware.
        """
        if out_subfmt is not None:
            self._select_subfmts(out_subfmt)

        if timezone is not None:
            if self._scale != "utc":
                raise ScaleValueError(
                    f"scale is {self._scale}, must be 'utc' when timezone is supplied."
                )

        scale = self.scale.upper().encode("ascii")
        iys, ims, ids, ihmsfs = erfa.d2dtf(
            scale, 6, self.jd1, self.jd2_filled
        )
        ihrs = ihmsfs["h"]
        imins = ihmsfs["m"]
        isecs = ihmsfs["s"]
        ifracs = ihmsfs["f"]
        iterator = np.nditer(
            [iys, ims, ids, ihrs, imins, isecs, ifracs, None],
            flags=["refs_ok", "zerosize_ok"],
            op_dtypes=7 * [None] + [object],
        )

        for iy, im, id, ihr, imin, isec, ifracsec, out in iterator:
            if isec >= 60:
                isec = isec - 1
                in_leap_second = True
            else:
                in_leap_second = False

            if timezone is not None:
                dt = datetime.datetime(
                    iy, im, id, ihr, imin, isec, ifracsec, tzinfo=TimezoneInfo()
                ).astimezone(timezone)
            else:
                dt = datetime.datetime(iy, im, id, ihr, imin, isec, ifracsec)

            if in_leap_second:
                dt += datetime.timedelta(seconds=1)
                msg = (
                    f"Time {dt} is within a leap second but `datetime` does not "
                    "support leap seconds. Use the `leap_second_strict` argument "
                    "of the `Time.to_datetime()` method with value of 'raise', 'warn', "
                    "or 'silent' to control how leap seconds are handled."
                )
                if leap_second_strict == "raise":
                    raise ValueError(msg)
                elif leap_second_strict == "warn":
                    warnings.warn(msg, AstropyDatetimeLeapSecondWarning)
                elif leap_second_strict != "silent":
                    raise ValueError(
                        f"leap_second_strict must be 'raise', 'warn', or 'silent', "
                        f"not '{leap_second_strict}'"
                    )

            out[...] = dt

        return self.mask_if_needed(iterator.operands[-1])

    value = property(to_value)


class TimeYMDHMS(TimeUnique):
    """
    ymdhms: A Time format to represent Time as year, month, day, hour,
    minute, second (thus the name ymdhms).

    Acceptable inputs must have keys or column names in the "YMDHMS" set of
    ``year``, ``month``, ``day`` ``hour``, ``minute``, ``second``:

    - Dict with keys in the YMDHMS set
    - NumPy structured array, record array or astropy Table, or single row
      of those types, with column names in the YMDHMS set

    One can supply a subset of the YMDHMS values, for instance only 'year',
    'month', and 'day'.  Inputs have the following defaults::

      'month': 1, 'day': 1, 'hour': 0, 'minute': 0, 'second': 0

    When the input is supplied as a ``dict`` then each value can be either a
    scalar value or an array.  The values will be broadcast to a common shape.

    Example::

      >>> from astropy.time import Time
      >>> t = Time({'year': 2015, 'month': 2, 'day': 3,
      ...           'hour': 12, 'minute': 13, 'second': 14.567},
      ...           scale='utc')
      >>> t.iso
      '2015-02-03 12:13:14.567'
      >>> t.ymdhms.year
      2015
    """

    name = "ymdhms"

    def _check_val_type(self, val1, val2):
        if val2 is not None:
            raise ValueError("val2 must be None for ymdhms format")

        ymdhms = ["year", "month", "day", "hour", "minute", "second"]

        if val1.dtype.names:
            val1_as_dict = {name: val1[name] for name in val1.dtype.names}

        elif val1.shape == (0,):
            return None, None

        elif (
            val1.dtype.kind == "O"
            and val1.shape == ()
            and isinstance(val1.item(), dict)
        ):

            names = val1.item().keys()
            values = val1.item().values()
            val1_as_dict = {
                name: value for name, value in zip(names, np.broadcast_arrays(*values))
            }

        else:
            raise ValueError("input must be dict or table-like")

        names = val1_as_dict.keys()
        required_names = ymdhms[: len(names)]

        def comma_repr(vals):
            return ", ".join(repr(val) for val in vals)

        bad_names = set(names) - set(ymdhms)
        if bad_names:
            raise ValueError(
                f"{comma_repr(bad_names)} not allowed as YMDHMS key name(s)"
            )

        if set(names) != set(required_names):
            raise ValueError(
                f"for {len(names)} input key names "
                f"you must supply {comma_repr(required_names)}"
            )

        return val1_as_dict, val2

    def set_jds(self, val1, val2):
        if val1 is None:
            jd1 = np.array([], dtype=np.float64)
            jd2 = np.array([], dtype=np.float64)

        else:
            jd1, jd2 = erfa.dtf2d(
                self.scale.upper().encode("ascii"),
                val1["year"],
                val1.get("month", 1),
                val1.get("day", 1),
                val1.get("hour", 0),
                val1.get("minute", 0),
                val1.get("second", 0),
            )

        self.jd1, self.jd2 = day_frac(jd1, jd2)

    @property
    def value(self):
        scale = self.scale.upper().encode("ascii")
        iys, ims, ids, ihmsfs = erfa.d2dtf(scale, 9, self.jd1, self.jd2_filled)

        out = np.empty(
            self.jd1.shape,
            dtype=[
                ("year", "i4"),
                ("month", "i4"),
                ("day", "i4"),
                ("hour", "i4"),
                ("minute", "i4"),
                ("second", "f8"),
            ],
        )
        out["year"] = iys
        out["month"] = ims
        out["day"] = ids
        out["hour"] = ihmsfs["h"]
        out["minute"] = ihmsfs["m"]
        out["second"] = ihmsfs["s"] + ihmsfs["f"] * 10 ** (-9)
        out = out.view(np.recarray)

        return self.mask_if_needed(out)


class TimezoneInfo(datetime.tzinfo):

    @u.quantity_input(utc_offset=u.day, dst=u.day)
    def __init__(self, utc_offset=0 * u.day, dst=0 * u.day, tzname=None):
        """
        Parameters
        ----------
        utc_offset : `~astropy.units.Quantity`, optional
            Offset from UTC in days. Defaults to zero.
        dst : `~astropy.units.Quantity`, optional
            Daylight Savings Time offset in days. Defaults to zero
            (no daylight savings).
        tzname : str or None, optional
            Name of timezone

        Examples
        --------
        >>> from datetime import datetime
        >>> from astropy.time import TimezoneInfo  # Specifies a timezone
        >>> import astropy.units as u
        >>> utc = TimezoneInfo()    # Defaults to UTC
        >>> utc_plus_one_hour = TimezoneInfo(utc_offset=1*u.hour)  # UTC+1
        >>> dt_aware = datetime(2000, 1, 1, 0, 0, 0, tzinfo=utc_plus_one_hour)
        >>> print(dt_aware)
        2000-01-01 00:00:00+01:00
        >>> print(dt_aware.astimezone(utc))
        1999-12-31 23:00:00+00:00
        """
        if utc_offset == 0 and dst == 0 and tzname is None:
            tzname = "UTC"
        self._utcoffset = datetime.timedelta(utc_offset.to_value(u.day))
        self._tzname = tzname
        self._dst = datetime.timedelta(dst.to_value(u.day))

    def utcoffset(self, dt):
        return self._utcoffset

    def tzname(self, dt):
        return str(self._tzname)

    def dst(self, dt):
        return self._dst


class TimeString(TimeUnique):

    def __init_subclass__(cls, **kwargs):
        if "fast_parser_pars" in cls.__dict__:
            fpp = cls.fast_parser_pars
            fpp = np.array(
                list(
                    zip(
                        map(chr, fpp["delims"]),
                        fpp["starts"],
                        fpp["stops"],
                        fpp["break_allowed"],
                    )
                ),
                _parse_times.dt_pars,
            )
            if cls.fast_parser_pars["has_day_of_year"]:
                fpp["start"][1] = fpp["stop"][1] = -1
            cls._fast_parser = _parse_times.create_parser(fpp)

        super().__init_subclass__(**kwargs)

    def _check_val_type(self, val1, val2):
        if val1.dtype.kind not in ("S", "U") and val1.size:
            raise TypeError(f"Input values for {self.name} class must be strings")
        if val2 is not None:
            raise ValueError(
                f"{self.name} objects do not accept a val2 but you provided {val2}"
            )
        return val1, None

    def parse_string(self, timestr, subfmts):
        components = ("year", "mon", "mday", "hour", "min", "sec")
        defaults = (None, 1, 1, 0, 0, 0)
        try:
            idot = timestr.rindex(".")
        except Exception:
            timestr_has_fractional_digits = False
        else:
            timestr, fracsec = timestr[:idot], timestr[idot:]
            fracsec = float(fracsec)
            timestr_has_fractional_digits = True

        for _, strptime_fmt_or_regex, _ in subfmts:
            if isinstance(strptime_fmt_or_regex, str):
                subfmt_has_sec = "%S" in strptime_fmt_or_regex
                try:
                    tm = time.strptime(timestr, strptime_fmt_or_regex)
                except ValueError:
                    continue
                else:
                    vals = [getattr(tm, "tm_" + component) for component in components]

            else:
                tm = re.match(strptime_fmt_or_regex, timestr)
                if tm is None:
                    continue
                tm = tm.groupdict()
                vals = [
                    int(tm.get(component, default))
                    for component, default in zip(components, defaults)
                ]
                subfmt_has_sec = "sec" in tm

            if timestr_has_fractional_digits:
                if subfmt_has_sec:
                    vals[-1] = vals[-1] + fracsec
                else:
                    continue

            return vals
        else:
            raise ValueError(f"Time {timestr} does not match {self.name} format")

    def set_jds(self, val1, val2):
        if (
            self.in_subfmt != "*"
            or "_fast_parser" not in self.__class__.__dict__
            or conf.use_fast_parser == "False"
        ):
            jd1, jd2 = self.get_jds_python(val1, val2)
        else:
            try:
                jd1, jd2 = self.get_jds_fast(val1, val2)
            except Exception:
                if conf.use_fast_parser == "force":
                    raise
                else:
                    jd1, jd2 = self.get_jds_python(val1, val2)

        self.jd1 = jd1
        self.jd2 = jd2

    def get_jds_python(self, val1, val2):
        subfmts = self._select_subfmts(self.in_subfmt)
        to_string = (
            str if val1.dtype.kind == "U" else lambda x: str(x.item(), encoding="ascii")
        )
        iterator = np.nditer(
            [val1, None, None, None, None, None, None],
            flags=["zerosize_ok"],
            op_dtypes=[None] + 5 * [np.intc] + [np.double],
        )
        for val, iy, im, id, ihr, imin, dsec in iterator:
            val = to_string(val)
            (
                iy[...],
                im[...],
                id[...],
                ihr[...],
                imin[...],
                dsec[...],
            ) = self.parse_string(val, subfmts)

        jd1, jd2 = erfa.dtf2d(
            self.scale.upper().encode("ascii"), *iterator.operands[1:]
        )
        jd1, jd2 = day_frac(jd1, jd2)

        return jd1, jd2

    def get_jds_fast(self, val1, val2):
        if val1.dtype.kind == "U":
            val1_uint32 = val1.view((np.uint32, val1.dtype.itemsize // 4))
            if np.any(val1_uint32 > 127):
                raise ValueError("input is not pure ASCII")

            chars = val1_uint32.astype(_parse_times.dt_u1)

        else:
            chars = val1.view((_parse_times.dt_u1, val1.dtype.itemsize))

        time_struct = self._fast_parser(chars)
        jd1, jd2 = erfa.dtf2d(
            self.scale.upper().encode("ascii"),
            time_struct["year"],
            time_struct["month"],
            time_struct["day"],
            time_struct["hour"],
            time_struct["minute"],
            time_struct["second"],
        )
        return day_frac(jd1, jd2)

    def str_kwargs(self):
        scale = (self.scale.upper().encode("ascii"),)
        iys, ims, ids, ihmsfs = erfa.d2dtf(
            scale, self.precision, self.jd1, self.jd2_filled
        )

        _, _, str_fmt = self._select_subfmts(self.out_subfmt)[0]

        yday = None
        has_yday = "{yday:" in str_fmt

        ihrs = ihmsfs["h"]
        imins = ihmsfs["m"]
        isecs = ihmsfs["s"]
        ifracs = ihmsfs["f"]
        for iy, im, id, ihr, imin, isec, ifracsec in np.nditer(
            [iys, ims, ids, ihrs, imins, isecs, ifracs], flags=["zerosize_ok"]
        ):
            if has_yday:
                yday = datetime.datetime(iy, im, id).timetuple().tm_yday

            yield {
                "year": int(iy),
                "mon": int(im),
                "day": int(id),
                "hour": int(ihr),
                "min": int(imin),
                "sec": int(isec),
                "fracsec": int(ifracsec),
                "yday": yday,
            }

    def format_string(self, str_fmt, **kwargs):
        return str_fmt.format(**kwargs)

    @property
    def value(self):
        subfmts = self._select_subfmts(self.out_subfmt)
        _, _, str_fmt = subfmts[0]

        if self.precision > 0 and str_fmt.endswith("{sec:02d}"):
            str_fmt += ".{fracsec:0" + str(self.precision) + "d}"

        outs = []
        for kwargs in self.str_kwargs():
            outs.append(str(self.format_string(str_fmt, **kwargs)))

        return np.array(outs).reshape(self.jd1.shape)


class TimeISO(TimeString):

    name = "iso"
    subfmts = (
        (
            "date_hms",
            "%Y-%m-%d %H:%M:%S",
            "{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}:{sec:02d}",
        ),
        (
            "date_hm",
            "%Y-%m-%d %H:%M",
            "{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}",
        ),
        ("date", "%Y-%m-%d", "{year:d}-{mon:02d}-{day:02d}"),
    )

    fast_parser_pars = dict(
        delims=(0, ord("-"), ord("-"), ord(" "), ord(":"), ord(":"), ord(".")),
        starts=(0, 4, 7, 10, 13, 16, 19),
        stops=(3, 6, 9, 12, 15, 18, -1),
        break_allowed=(0, 0, 0, 1, 0, 1, 1),
        has_day_of_year=0,
    )

    def parse_string(self, timestr, subfmts):
        if timestr.endswith("Z"):
            if self.scale != "utc":
                raise ValueError("Time input terminating in 'Z' must have scale='UTC'")
            timestr = timestr[:-1]
        return super().parse_string(timestr, subfmts)


class TimeISOT(TimeISO):

    name = "isot"
    subfmts = (
        (
            "date_hms",
            "%Y-%m-%dT%H:%M:%S",
            "{year:d}-{mon:02d}-{day:02d}T{hour:02d}:{min:02d}:{sec:02d}",
        ),
        (
            "date_hm",
            "%Y-%m-%dT%H:%M",
            "{year:d}-{mon:02d}-{day:02d}T{hour:02d}:{min:02d}",
        ),
        ("date", "%Y-%m-%d", "{year:d}-{mon:02d}-{day:02d}"),
    )

    fast_parser_pars = dict(
        delims=(0, ord("-"), ord("-"), ord("T"), ord(":"), ord(":"), ord(".")),
        starts=(0, 4, 7, 10, 13, 16, 19),
        stops=(3, 6, 9, 12, 15, 18, -1),
        break_allowed=(0, 0, 0, 1, 0, 1, 1),
        has_day_of_year=0,
    )


class TimeYearDayTime(TimeISO):

    name = "yday"
    subfmts = (
        (
            "date_hms",
            "%Y:%j:%H:%M:%S",
            "{year:d}:{yday:03d}:{hour:02d}:{min:02d}:{sec:02d}",
        ),
        ("date_hm", "%Y:%j:%H:%M", "{year:d}:{yday:03d}:{hour:02d}:{min:02d}"),
        ("date", "%Y:%j", "{year:d}:{yday:03d}"),
    )


    fast_parser_pars = dict(
        delims=(0, 0, ord(":"), ord(":"), ord(":"), ord(":"), ord(".")),
        starts=(0, -1, 4, 8, 11, 14, 17),
        stops=(3, -1, 7, 10, 13, 16, -1),
        break_allowed=(0, 0, 0, 1, 0, 1, 1),
        has_day_of_year=1,
    )


class TimeDatetime64(TimeISOT):
    name = "datetime64"

    def _check_val_type(self, val1, val2):
        if not val1.dtype.kind == "M":
            if val1.size > 0:
                raise TypeError(
                    f"Input values for {self.name} class must be datetime64 objects"
                )
            else:
                val1 = np.array([], "datetime64[D]")
        if val2 is not None:
            raise ValueError(
                f"{self.name} objects do not accept a val2 but you provided {val2}"
            )

        return val1, None

    def set_jds(self, val1, val2):
        mask = np.isnat(val1)
        masked = np.any(mask)
        if masked:
            val1 = val1.copy()
            val1[mask] = "2000"

        if val1.dtype.name in ["datetime64[M]", "datetime64[Y]"]:
            val1 = val1.astype("datetime64[D]")
        val1 = val1.astype("S")

        super().set_jds(val1, val2)

        if masked:
            self.jd2[mask] = np.nan

    @property
    def value(self):
        precision = self.precision
        self.precision = 9
        ret = super().value
        self.precision = precision
        return ret.astype("datetime64")


class TimeFITS(TimeString):

    name = "fits"
    subfmts = (
        (
            "date_hms",
            (
                r"(?P<year>\d{4})-(?P<mon>\d\d)-(?P<mday>\d\d)T"
                r"(?P<hour>\d\d):(?P<min>\d\d):(?P<sec>\d\d(\.\d*)?)"
            ),
            "{year:04d}-{mon:02d}-{day:02d}T{hour:02d}:{min:02d}:{sec:02d}",
        ),
        (
            "date",
            r"(?P<year>\d{4})-(?P<mon>\d\d)-(?P<mday>\d\d)",
            "{year:04d}-{mon:02d}-{day:02d}",
        ),
        (
            "longdate_hms",
            (
                r"(?P<year>[+-]\d{5})-(?P<mon>\d\d)-(?P<mday>\d\d)T"
                r"(?P<hour>\d\d):(?P<min>\d\d):(?P<sec>\d\d(\.\d*)?)"
            ),
            "{year:+06d}-{mon:02d}-{day:02d}T{hour:02d}:{min:02d}:{sec:02d}",
        ),
        (
            "longdate",
            r"(?P<year>[+-]\d{5})-(?P<mon>\d\d)-(?P<mday>\d\d)",
            "{year:+06d}-{mon:02d}-{day:02d}",
        ),
    )
    subfmts = tuple(
        (
            subfmt[0],
            subfmt[1] + r"(\((?P<scale>\w+)(\((?P<realization>\w+)\))?\))?",
            subfmt[2],
        )
        for subfmt in subfmts
    )

    def parse_string(self, timestr, subfmts):
        for _, regex, _ in subfmts:
            tm = re.match(regex, timestr)
            if tm:
                break
        else:
            raise ValueError(f"Time {timestr} does not match {self.name} format")
        tm = tm.groupdict()
        if tm["scale"] is not None:
            warnings.warn(
                "FITS time strings should no longer have embedded time scale.",
                AstropyDeprecationWarning,
            )
            fits_scale = tm["scale"].upper()
            scale = FITS_DEPRECATED_SCALES.get(fits_scale, fits_scale.lower())
            if scale not in TIME_SCALES:
                raise ValueError(
                    f"Scale {scale!r} is not in the allowed scales "
                    f"{sorted(TIME_SCALES)}"
                )
            if self._scale is None:
                self._scale = scale
            if scale != self.scale:
                raise ValueError(
                    f"Input strings for {self.name} class must all "
                    "have consistent time scales."
                )
        return [
            int(tm["year"]),
            int(tm["mon"]),
            int(tm["mday"]),
            int(tm.get("hour", 0)),
            int(tm.get("min", 0)),
            float(tm.get("sec", 0.0)),
        ]

    @property
    def value(self):
        if "long" not in self.out_subfmt:
            jd = self.jd1 + self.jd2
            if jd.size and (jd.min() < 1721425.5 or jd.max() >= 5373484.5):
                self.out_subfmt = "long" + self.out_subfmt
        return super().value


class TimeEpochDate(TimeNumeric):

    _default_scale = "tt"

    def set_jds(self, val1, val2):
        self._check_scale(self._scale)
        epoch_to_jd = getattr(erfa, self.epoch_to_jd)
        jd1, jd2 = epoch_to_jd(val1 + val2)
        self.jd1, self.jd2 = day_frac(jd1, jd2)

    def to_value(self, **kwargs):
        jd_to_epoch = getattr(erfa, self.jd_to_epoch)
        value = jd_to_epoch(self.jd1, self.jd2)
        return super().to_value(jd1=value, jd2=np.float64(0.0), **kwargs)

    value = property(to_value)


class TimeBesselianEpoch(TimeEpochDate):

    name = "byear"
    epoch_to_jd = "epb2jd"
    jd_to_epoch = "epb"

    def _check_val_type(self, val1, val2):
        _check_val_type_not_quantity(self.name, val1, val2)
        return super()._check_val_type(val1, val2)


class TimeJulianEpoch(TimeEpochDate):

    name = "jyear"
    unit = erfa.DJY
    epoch_to_jd = "epj2jd"
    jd_to_epoch = "epj"


class TimeEpochDateString(TimeString):

    _default_scale = "tt"

    def set_jds(self, val1, val2):
        epoch_prefix = self.epoch_prefix
        to_string = (
            str if val1.dtype.kind == "U" else lambda x: str(x.item(), encoding="ascii")
        )
        iterator = np.nditer(
            [val1, None], op_dtypes=[val1.dtype, np.double], flags=["zerosize_ok"]
        )
        for val, years in iterator:
            try:
                time_str = to_string(val)
                epoch_type, year_str = time_str[0], time_str[1:]
                year = float(year_str)
                if epoch_type.upper() != epoch_prefix:
                    raise ValueError
            except (IndexError, ValueError, UnicodeEncodeError):
                raise ValueError(f"Time {val} does not match {self.name} format")
            else:
                years[...] = year

        self._check_scale(self._scale)
        epoch_to_jd = getattr(erfa, self.epoch_to_jd)
        jd1, jd2 = epoch_to_jd(iterator.operands[-1])
        self.jd1, self.jd2 = day_frac(jd1, jd2)

    @property
    def value(self):
        jd_to_epoch = getattr(erfa, self.jd_to_epoch)
        years = jd_to_epoch(self.jd1, self.jd2)
        str_fmt = self.epoch_prefix + "%." + str(self.precision) + "f"
        outs = [str_fmt % year for year in years.flat]
        return np.array(outs).reshape(self.jd1.shape)


class TimeBesselianEpochString(TimeEpochDateString):

    name = "byear_str"
    epoch_to_jd = "epb2jd"
    jd_to_epoch = "epb"
    epoch_prefix = "B"


class TimeJulianEpochString(TimeEpochDateString):

    name = "jyear_str"
    epoch_to_jd = "epj2jd"
    jd_to_epoch = "epj"
    epoch_prefix = "J"


class TimeDeltaFormat(TimeFormat):

    _registry = TIME_DELTA_FORMATS

    def _check_scale(self, scale):
        if scale is not None and scale not in TIME_DELTA_SCALES:
            raise ScaleValueError(
                f"Scale value '{scale}' not in allowed values {TIME_DELTA_SCALES}"
            )

        return scale


class TimeDeltaNumeric(TimeDeltaFormat, TimeNumeric):
    def set_jds(self, val1, val2):
        self._check_scale(self._scale)
        self.jd1, self.jd2 = day_frac(val1, val2, divisor=1.0 / self.unit)

    def to_value(self, **kwargs):
        factor = 1.0 / self.unit
        jd1 = self.jd1 * factor
        jd2 = self.jd2 * factor
        return super().to_value(jd1=jd1, jd2=jd2, **kwargs)

    value = property(to_value)


class TimeDeltaSec(TimeDeltaNumeric):

    name = "sec"
    unit = 1.0 / erfa.DAYSEC


class TimeDeltaJD(TimeDeltaNumeric):

    name = "jd"
    unit = 1.0


class TimeDeltaDatetime(TimeDeltaFormat, TimeUnique):

    name = "datetime"

    def _check_val_type(self, val1, val2):
        if not all(isinstance(val, datetime.timedelta) for val in val1.flat):
            raise TypeError(
                f"Input values for {self.name} class must be datetime.timedelta objects"
            )
        if val2 is not None:
            raise ValueError(
                f"{self.name} objects do not accept a val2 but you provided {val2}"
            )
        return val1, None

    def set_jds(self, val1, val2):
        self._check_scale(self._scale)
        iterator = np.nditer(
            [val1, None, None],
            flags=["refs_ok", "zerosize_ok"],
            op_dtypes=[None, np.double, np.double],
        )

        day = datetime.timedelta(days=1)
        for val, jd1, jd2 in iterator:
            jd1[...], other = divmod(val.item(), day)
            jd2[...] = other / day

        self.jd1, self.jd2 = day_frac(iterator.operands[-2], iterator.operands[-1])

    @property
    def value(self):
        iterator = np.nditer(
            [self.jd1, self.jd2, None],
            flags=["refs_ok", "zerosize_ok"],
            op_dtypes=[None, None, object],
        )

        for jd1, jd2, out in iterator:
            jd1_, jd2_ = day_frac(jd1, jd2)
            out[...] = datetime.timedelta(days=jd1_, microseconds=jd2_ * 86400 * 1e6)

        return self.mask_if_needed(iterator.operands[-1])


def _validate_jd_for_storage(jd):
    if isinstance(jd, (float, int)):
        return np.array(jd, dtype=np.float_)
    if isinstance(jd, np.generic) and (
        jd.dtype.kind == "f" and jd.dtype.itemsize <= 8 or jd.dtype.kind in "iu"
    ):
        return np.array(jd, dtype=np.float_)
    elif isinstance(jd, np.ndarray) and jd.dtype.kind == "f" and jd.dtype.itemsize == 8:
        return jd
    else:
        raise TypeError(
            "JD values must be arrays (possibly zero-dimensional) "
            f"of floats but we got {jd!r} of type {type(jd)}"
        )


def _broadcast_writeable(jd1, jd2):
    if jd1.shape == jd2.shape:
        return jd1, jd2
    shape = np.broadcast(jd1, jd2).shape
    if jd1.shape == shape:
        s_jd1 = jd1
    else:
        s_jd1 = np.require(np.broadcast_to(jd1, shape), requirements=["C", "W"])
    if jd2.shape == shape:
        s_jd2 = jd2
    else:
        s_jd2 = np.require(np.broadcast_to(jd2, shape), requirements=["C", "W"])
    return s_jd1, s_jd2


from .core import TIME_DELTA_SCALES, TIME_SCALES, ScaleValueError, Time  # noqa: E402
