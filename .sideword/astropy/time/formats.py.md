---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TIME_FORMATS {lead}
These both get filled in at end after TimeFormat subclasses defined.
Use an OrderedDict to fix the order in which formats are tried.
This ensures, e.g., that 'isot' gets tried before 'fits'.

## FITS_DEPRECATED_SCALES {lead}
Translations between deprecated FITS timescales defined by
Rots et al. 2015, A&A 574:A36, and timescales used here.

## _regexify_subfmts {doc}

    Iterate through each of the sub-formats and try substituting simple
    regular expressions for the strptime codes for year, month, day-of-month,
    hour, minute, second.  If no % characters remain then turn the final string
    into a compiled regex.  This assumes time formats do not have a % in them.

    This is done both to speed up parsing of strings and to allow mixed formats
    where strptime does not quite work well enough.
    

## TimeFormatMeta {doc}

    Metaclass that adds `TimeFormat` and `TimeDeltaFormat` to the
    `TIME_FORMATS` and `TIME_DELTA_FORMATS` registries, respectively.
    

## TimeFormatMeta.__new__#if:'name' in members and cls.name != 'astropy_time' {lead}
Register time formats that have a name, but leave out astropy_time since
it is not a user-accessible format and is only used for initialization into
a different format.

## TimeFormat {doc}

    Base class for time representations.

    Parameters
    ----------
    val1 : numpy ndarray, list, number, str, or bytes
        Values to initialize the time or times.  Bytes are decoded as ascii.
    val2 : numpy ndarray, list, or number; optional
        Value(s) to initialize the time or times.  Only used for numerical
        input, to help preserve precision.
    scale : str
        Time scale of input value(s)
    precision : int
        Precision for seconds as floating point
    in_subfmt : str
        Select subformat for inputting string times
    out_subfmt : str
        Select subformat for outputting string times
    from_jd : bool
        If true then val1, val2 are jd1, jd2
    

## TimeFormat.__init__#assign:self.scale {trail}
validation of scale done later with _check_scale

## TimeFormat.scale~1 {doc}
Time scale

## TimeFormat.cache {doc}

        Return the cache associated with this instance.
        

## TimeFormat._check_val_type {doc}
Input value validation, typically overridden by derived classes

## TimeFormat._check_val_type#assign:ok1 {lead}
val1 cannot contain nan, but val2 can contain nan

## TimeFormat._check_val_type#if:getattr(val1, 'unit', None) is not None/assign:_unit {lead}
Possibly scaled unit any quantity-likes should be converted to

## TimeFormat._check_val_type.asarray_or_scalar {doc}

            Remove ndarray subclasses since for jd1/jd2 we want a pure ndarray
            or a Python or numpy scalar.
            

## TimeFormat._check_scale {doc}

        Return a validated scale value.

        If there is a class attribute 'scale' then that defines the default /
        required time scale for this format.  In this case if a scale value was
        provided that needs to match the class default, otherwise return
        the class default.

        Otherwise just make sure that scale is in the allowed list of
        scales.  Provide a different error message if `None` (no value) was
        supplied.
        

## TimeFormat._check_scale#if:scale is None/assign:scale {trail}
Default scale as of astropy 0.4

## TimeFormat.set_jds {doc}

        Set internal jd1 and jd2 from val1 and val2.  Must be provided
        by derived classes.
        

## TimeFormat.to_value {doc}

        Return time representation from internal jd1 and jd2.  This is
        the base method that ignores ``parent`` and requires that
        subclasses implement the ``value`` property.  Subclasses that
        require ``parent`` or have other optional args for ``to_value``
        should compute and return the value directly.
        

## TimeJD {doc}

    Julian Date time format.
    This represents the number of days since the beginning of
    the Julian Period.
    For example, 2451544.5 in JD is midnight on January 1, 2000.
    

## TimeJD.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeMJD {doc}

    Modified Julian Date time format.
    This represents the number of days since midnight on November 17, 1858.
    For example, 51544.0 in MJD is midnight on January 1, 2000.
    

## TimeMJD.set_jds#call:self._check_scale {lead}
TODO - this routine and vals should be Cythonized to follow the ERFA
convention of preserving precision by adding to the larger of the two
values in a vectorized operation.  But in most practical cases the
first one is probably biggest.

## TimeMJD.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeMJD.set_jds#assign:jd1 {trail}
erfa.DJM0=2400000.5 (from erfam.h)

## TimeDecimalYear {doc}

    Time as a decimal year, with integer values corresponding to midnight
    of the first day of each year.  For example 2000.5 corresponds to the
    ISO time '2000-07-02 00:00:00'.
    

## TimeDecimalYear.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeDecimalYear.set_jds#assign:scale {lead}
Possible enhancement: use np.unique to only compute start, stop
for unique values of iy_start.

## TimeDecimalYear.value#assign:iy_start, ims, ids, ihmsfs/arg:scale {trail}
precision=0

## TimeDecimalYear.value#assign:scale~2 {lead}
Possible enhancement: use np.unique to only compute start, stop
for unique values of iy_start.

## TimeFromEpoch {doc}

    Base class for times that represent the interval from a particular
    epoch as a floating point multiple of a unit time interval (e.g. seconds
    or days).
    

## TimeFromEpoch.__init__#assign:epoch {lead}
Initialize the reference epoch (a single time defined in subclasses)

## TimeFromEpoch.__init__#call:super().__init__ {lead}
Now create the TimeFormat object as normal

## TimeFromEpoch.set_jds {doc}

        Initialize the internal jd1 and jd2 attributes given val1 and val2.
        For an TimeFromEpoch subclass like TimeUnix these will be floats giving
        the effective seconds since an epoch time (e.g. 1970-01-01 00:00:00).
        

## TimeFromEpoch.set_jds#param:self {post}
Form new JDs based on epoch time + time from epoch (converted to JD).
One subtlety that might not be obvious is that 1.000 Julian days in
UTC can be 86400 or 86401 seconds.  For the TimeUnix format the
assumption is that every day is exactly 86400 seconds, so this is, in
principle, doing the math incorrectly, *except* that it matches the
definition of Unix time which does not include leap seconds.

## TimeFromEpoch.set_jds#assign:day, frac {lead}
note: use divisor=1./self.unit, since this is either 1 or 1/86400,
and 1/86400 is not exactly representable as a float64, so multiplying
by that will cause rounding errors. (But inverting it as a float64
recovers the exact number)

## TimeFromEpoch.set_jds#try {lead}
Create a temporary Time object corresponding to the new (jd1, jd2) in
the epoch scale (e.g. UTC for TimeUnix) then convert that to the
desired time scale for this object.

A known limitation is that the transform from self.epoch_scale to
self.scale cannot involve any metadata like lat or lon.

## TimeFromEpoch.to_value#if:self.scale != self.epoch_scale {lead}
Make sure that scale is the same as epoch scale so we can just
subtract the epoch and convert

## TimeUnix {doc}

    Unix time: seconds from 1970-01-01 00:00:00 UTC.
    For example, 946684800.0 in Unix time is midnight on January 1, 2000.

    NOTE: this quantity is not exactly unix time and differs from the strict
    POSIX definition by up to 1 second on days with a leap second.  POSIX
    unix time actually jumps backward by 1 second at midnight on leap second
    days while this class value is monotonically increasing at 86400 seconds
    per UTC day.
    

## TimeUnix.unit {trail}
in days (1 day == 86400 seconds)

## TimeCxcSec {doc}

    Chandra X-ray Center seconds from 1998-01-01 00:00:00 TT.
    For example, 63072064.184 is midnight on January 1, 2000.
    

## TimeCxcSec.unit {trail}
in days (1 day == 86400 seconds)

## TimeGPS {doc}
GPS time: seconds from 1980-01-06 00:00:00 UTC
    For example, 630720013.0 is midnight on January 1, 2000.

    Notes
    =====
    This implementation is strictly a representation of the number of seconds
    (including leap seconds) since midnight UTC on 1980-01-06.  GPS can also be
    considered as a time scale which is ahead of TAI by a fixed offset
    (to within about 100 nanoseconds).

    For details, see http://tycho.usno.navy.mil/gpstt.html
    

## TimeGPS.unit {trail}
in days (1 day == 86400 seconds)

## TimeGPS.epoch_val2 {lead}
above epoch is the same as Time('1980-01-06 00:00:00', scale='utc').tai

## TimePlotDate.name {lead}
This corresponds to the zero reference time for matplotlib plot_date().
Note that TAI and UTC are equivalent at the reference time.

## TimePlotDate.epoch_val {trail}
Time('0001-01-01 00:00:00', scale='tai').jd - 1

## TimeUnique {doc}

    Base class for time formats that can uniquely create a time object
    without requiring an explicit format specifier.  This class does
    nothing but provide inheritance to identify a class as unique.
    

## TimeAstropyTime {doc}

    Instantiate date from an Astropy Time object (or list thereof).

    This is purely for instantiating from a Time object.  The output
    format is the same as the first time instance.
    

## TimeAstropyTime.__new__ {doc}

        Use __new__ instead of __init__ to output a class instance that
        is the same as the class of the first Time object in the list.
        

## TimeDatetime._check_val_type#if:not all(isinstance(val, datetime.datetime) for val in val1.flat) {lead}
Note: don't care about val2 for this class

## TimeDatetime.set_jds {doc}
Convert datetime object contained in val1 to jd1, jd2

## TimeDatetime.set_jds#assign:iterator {lead}
Iterate through the datetime objects, getting year, month, etc.

## TimeDatetime.to_value {doc}

        Convert to (potentially timezone-aware) `~datetime.datetime` object.

        If ``timezone`` is not ``None``, return a timezone-aware datetime
        object.

        Parameters
        ----------
        timezone : {`~datetime.tzinfo`, None} (optional)
            If not `None`, return timezone-aware datetime.

        Returns
        -------
        `~datetime.datetime`
            If ``timezone`` is not ``None``, output will be timezone-aware.
        

## TimeDatetime.to_value#assign:scale {lead}
Rather than define a value property directly, we have a function,
since we want to be able to pass in timezone information.

## TimeDatetime.to_value#assign:iys, ims, ids, ihmsfs/arg:scale {trail}
6 for microsec

## TimezoneInfo {doc}

    Subclass of the `~datetime.tzinfo` object, used in the
    to_datetime method to specify timezones.

    It may be safer in most cases to use a timezone database package like
    pytz rather than defining your own timezones - this class is mainly
    a workaround for users without pytz.
    

## TimeString {doc}

    Base class for string-like time representations.

    This class assumes that anything following the last decimal point to the
    right is a fraction of a second.

    This is a reference implementation can be made much faster with effort.
    

## TimeString._check_val_type#if:val1.dtype.kind not in ('S', 'U') {lead}
Note: don't care about val2 for these classes

## TimeString.parse_string {doc}
Read time from a single string, using a set of possible formats.

## TimeString.parse_string#assign:components {lead}
Datetime components required for conversion to JD by ERFA, along
with the default values.

## TimeString.parse_string#try {lead}
Assume that anything following "." on the right side is a
floating fraction of a second.

## TimeString.parse_string#for:_, strptime_fmt_or_regex, _ in subfmts/assign:vals[-1] {lead}
Add fractional seconds

## TimeString.set_jds {doc}
Parse the time strings contained in val1 and set jd1, jd2

## TimeString.set_jds#assign:subfmts {lead}
Select subformats based on current self.in_subfmt

## TimeString.set_jds#assign:to_string {lead}
Be liberal in what we accept: convert bytes to ascii.
Here .item() is needed for arrays with entries of unequal length,
to strip trailing 0 bytes.

## TimeString.str_kwargs {doc}

        Generator that yields a dict of values corresponding to the
        calendar date and time for the internal JD values.
        

## TimeString.str_kwargs#assign:_, _, str_fmt {lead}
Get the str_fmt element of the first allowed output subformat

## TimeString.format_string {doc}
Write time to a string using a given format.

        By default, just interprets str_fmt as a format string,
        but subclasses can add to this.
        

## TimeString.value#assign:subfmts {lead}
Select the first available subformat based on current
self.out_subfmt

## TimeString.value#if:self.precision > 0 and str_fmt.endswith('{sec:02d}') {lead}
TODO: fix this ugly hack

## TimeString.value#assign:outs {lead}
Try to optimize this later.  Can't pre-allocate because length of
output could change, e.g. year rolls from 999 to 1000.

## TimeString._select_subfmts {doc}

        Return a list of subformats where name matches ``pattern`` using
        fnmatch.
        

## TimeISO {doc}

    ISO 8601 compliant date-time format "YYYY-MM-DD HH:MM:SS.sss...".
    For example, 2000-01-01 00:00:00.000 is midnight on January 1, 2000.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date_hm': date + hours, mins
    - 'date': date
    

## TimeISO.subfmts#item:('date_hms', '%Y-%m-%d %H:%M:%S', '{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}:{sec:02d}')/item:'{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}:{sec:02d}' {lead}
XXX To Do - use strftime for output ??

## TimeISO.parse_string#if:timestr.endswith('Z') {lead}
Handle trailing 'Z' for UTC time

## TimeISOT {doc}

    ISO 8601 compliant date-time format "YYYY-MM-DDTHH:MM:SS.sss...".
    This is the same as TimeISO except for a "T" instead of space between
    the date and time.
    For example, 2000-01-01T00:00:00.000 is midnight on January 1, 2000.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date_hm': date + hours, mins
    - 'date': date
    

## TimeYearDayTime {doc}

    Year, day-of-year and time as "YYYY:DOY:HH:MM:SS.sss...".
    The day-of-year (DOY) goes from 001 to 365 (366 in leap years).
    For example, 2000:001:00:00:00.000 is midnight on January 1, 2000.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date_hm': date + hours, mins
    - 'date': date
    

## TimeFITS {doc}

    FITS format: "[±Y]YYYY-MM-DD[THH:MM:SS[.sss]][(SCALE[(REALIZATION)])]".

    ISOT with two extensions:
    - Can give signed five-digit year (mostly for negative years);
    - A possible time scale (and realization) appended in parentheses.

    Note: FITS supports some deprecated names for timescales; these are
    translated to the formal names upon initialization.  Furthermore, any
    specific realization information is stored only as long as the time scale
    is not changed.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date': date
    - 'longdate_hms': as 'date_hms', but with signed 5-digit year
    - 'longdate': as 'date', but with signed 5-digit year

    See Rots et al., 2015, A&A 574:A36 (arXiv:1409.7583).
    

## TimeFITS#assign:subfmts~2 {lead}
Add the regex that parses the scale and possible realization.

## TimeFITS.parse_string {doc}
Read time and set scale according to trailing scale codes.

## TimeFITS.parse_string#for:_, regex, _ in subfmts {lead}
Try parsing with any of the allowed sub-formats.

## TimeFITS.parse_string#if:tm['scale'] is not None/assign:fits_scale {lead}
If a scale was given, translate from a possible deprecated
timescale identifier to the scale used by Time.

## TimeFITS.parse_string#if:tm['scale'] is not None/assign:fits_realization {lead}
If no scale was given in the initialiser, set the scale to
that given in the string.  Also store a possible realization,
so we can round-trip (as long as no scale changes are made).

## TimeFITS.format_string {doc}
Format time-string: append the scale to the normal ISOT format.

## TimeFITS.value {doc}
Convert times to strings, using signed 5 digit if necessary.

## TimeFITS.value#if:'long' not in self.out_subfmt/assign:jd {lead}
If we have times before year 0 or after year 9999, we can
output only in a "long" format, using signed 5-digit years.

## TimeEpochDate {doc}

    Base class for support floating point Besselian and Julian epoch dates
    

## TimeEpochDate.set_jds#call:self._check_scale/arg:self._scale {trail}
validate scale.

## TimeBesselianEpoch {doc}
Besselian Epoch year as floating point value(s) like 1950.0

## TimeBesselianEpoch._check_val_type {doc}
Input value validation, typically overridden by derived classes

## TimeJulianEpoch {doc}
Julian Epoch year as floating point value(s) like 2000.0

## TimeJulianEpoch.unit {trail}
365.25, the Julian year, for conversion to quantities

## TimeEpochDateString {doc}

    Base class to support string Besselian and Julian epoch dates
    such as 'B1950.0' or 'J2000.0' respectively.
    

## TimeEpochDateString.set_jds#assign:to_string {lead}
Be liberal in what we accept: convert bytes to ascii.

## TimeEpochDateString.set_jds#call:self._check_scale/arg:self._scale {trail}
validate scale.

## TimeEpochDateString.value#assign:str_fmt {lead}
Use old-style format since it is a factor of 2 faster

## TimeBesselianEpochString {doc}
Besselian Epoch year as string value(s) like 'B1950.0'

## TimeJulianEpochString {doc}
Julian Epoch year as string value(s) like 'J2000.0'

## TimeDeltaFormat {doc}
Base class for time delta representations

## TimeDeltaFormat._check_scale {doc}

        Check that the scale is in the allowed list of scales, or is `None`
        

## TimeDeltaFormat.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeDeltaSec {doc}
Time delta in SI seconds

## TimeDeltaSec.unit {trail}
for quantity input

## TimeDeltaJD {doc}
Time delta in Julian days (86400 SI seconds)
