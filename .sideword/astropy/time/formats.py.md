---
style: numpy
---

## <module>#import:datetime {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TIME_FORMATS {lead}
These both get filled in at end after TimeFormat subclasses defined.
Use an OrderedDict to fix the order in which formats are tried.
This ensures, e.g., that 'isot' gets tried before 'fits'.

## FITS_DEPRECATED_SCALES {lead}
Translations between deprecated FITS timescales defined by
Rots et al. 2015, A&A 574:A36, and timescales used here.

## AstropyDatetimeLeapSecondWarning {doc}
Warning for leap second when converting to datetime.datetime object.

## _regexify_subfmts {doc}

    Iterate through each of the sub-formats and try substituting simple
    regular expressions for the strptime codes for year, month, day-of-month,
    hour, minute, second.  If no % characters remain then turn the final string
    into a compiled regex.  This assumes time formats do not have a % in them.

    This is done both to speed up parsing of strings and to allow mixed formats
    where strptime does not quite work well enough.
    

## TimeFormat {doc}

    Base class for time representations.

    Parameters
    ----------
    val1 : numpy ndarray, list, number, str, or bytes
        Values to initialize the time or times.  Bytes are decoded as ascii.
        Quantities with time units are allowed for formats where the
        interpretation is unambiguous.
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
    

## TimeFormat._default_scale {trail}
As of astropy 0.4

## TimeFormat.__init__#assign:self.scale {trail}
validation of scale done later with _check_scale

## TimeFormat.__init_subclass__#if:"name" in cls.__dict__ and cls.name != "astropy_time" {lead}
Register time formats that define a name, but leave out astropy_time since
it is not a user-accessible format and is only used for initialization into
a different format.

## TimeFormat.__init_subclass__#if:"name" in cls.__dict__ and cls.name != "astropy_time"/if:"value" in cls.__dict__ and not hasattr(cls.value, "fget") {lead}
FIXME: check here that we're not introducing a collision with
an existing method or attribute; problem is it could be either
astropy.time.Time or astropy.time.TimeDelta, and at the point
where this is run neither of those classes have necessarily been
constructed yet.

## TimeFormat.__init_subclass__#if:"subfmts" in cls.__dict__ {lead}
If this class defines its own subfmts, preprocess the definitions.

## TimeFormat._get_allowed_subfmt {doc}
Get an allowed subfmt for this class, either the input ``subfmt``
        if this is valid or '*' as a default.  This method gets used in situations
        where the format of an existing Time object is changing and so the
        out_ or in_subfmt may need to be coerced to the default '*' if that
        ``subfmt`` is no longer valid.
        

## TimeFormat.in_subfmt~2#call:self._select_subfmts {lead}
Validate subfmt value for this class, raises ValueError if not.

## TimeFormat.out_subfmt~2#call:self._select_subfmts {lead}
Validate subfmt value for this class, raises ValueError if not.

## TimeFormat.scale~1 {doc}
Time scale.

## TimeFormat.precision~2#if:not isinstance(val, int) or val < 0 or val > 9 {lead}
Verify precision is 0-9 (inclusive)

## TimeFormat.cache {doc}

        Return the cache associated with this instance.
        

## TimeFormat._check_val_type {doc}
Input value validation, typically overridden by derived classes.

## TimeFormat._check_val_type#assign:isfinite1 {lead}
val1 cannot contain nan, but val2 can contain nan

## TimeFormat._check_val_type#if:val1.size > 1 {trail}
Calling .all() on a scalar is surprisingly slow

## TimeFormat._check_val_type#if:val1.size > 1/assign:isfinite1 {trail}
Note: arr.all() about 3x faster than np.all(arr)

## TimeFormat._check_val_type#if:getattr(val1, "unit", None) is not None/assign:val1 {lead}
Convert any quantity-likes to days first, attempting to be
careful with the conversion, so that, e.g., large numbers of
seconds get converted without losing precision because
1/86400 is not exactly representable as a float.

## TimeFormat._check_val_type#if:getattr(val1, "unit", None) is not None/assign:factor {lead}
We now have days, but the format may expect another unit.
On purpose, multiply with 1./day_unit because typically it is
1./erfa.DAYSEC, and inverting it recovers the integer.
(This conversion will get undone in format's set_jds, hence
there may be room for optimizing this.)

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
        

## TimeFormat.set_jds {doc}

        Set internal jd1 and jd2 from val1 and val2.  Must be provided
        by derived classes.
        

## TimeFormat.to_value {doc}

        Return time representation from internal jd1 and jd2 in specified
        ``out_subfmt``.

        This is the base method that ignores ``parent`` and uses the ``value``
        property to compute the output. This is done by temporarily setting
        ``self.out_subfmt`` and calling ``self.value``. This is required for
        legacy Format subclasses prior to astropy 4.0  New code should instead
        implement the value functionality in ``to_value()`` and then make the
        ``value`` property be a simple call to ``self.to_value()``.

        Parameters
        ----------
        parent : object
            Parent `~astropy.time.Time` object associated with this
            `~astropy.time.TimeFormat` object
        out_subfmt : str or None
            Output subformt (use existing self.out_subfmt if `None`)

        Returns
        -------
        value : numpy.array, numpy.ma.array
            Array or masked array of formatted time representation values
        

## TimeFormat.to_value#if:out_subfmt is not None {lead}
Get value via ``value`` property, overriding out_subfmt temporarily if needed.

## TimeFormat._select_subfmts {doc}

        Return a list of subformats where name matches ``pattern`` using
        fnmatch.

        If no subformat matches pattern then a ValueError is raised.  A special
        case is a format with no allowed subformats, i.e. subfmts=(), and
        pattern='*'.  This is OK and happens when this method is used for
        validation of an out_subfmt.
        

## TimeNumeric._check_val_type {doc}
Input value validation, typically overridden by derived classes.

## TimeNumeric._check_val_type#assign:orig_val2_is_none {lead}
Save original state of val2 because the super()._check_val_type below
may change val2 from None to np.array(0). The value is saved in order
to prevent a useless and slow call to np.result_type() below in the
most common use-case of providing only val1.

## TimeNumeric.to_value {doc}

        Return time representation from internal jd1 and jd2.
        Subclasses that require ``parent`` or to adjust the jds should
        override this method.
        

## TimeNumeric.to_value#if:self.__class__.value.fget is not self.__class__.to_value {lead}
TODO: do this in __init_subclass__?

## TimeNumeric.to_value#if:subfmt[0] in ("str", "bytes")/assign:kwargs["fmt"] {lead}
TODO: allow a way to override the format.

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
    

## TimeMJD.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeMJD.set_jds#assign:jd1 {trail}
erfa.DJM0=2400000.5 (from erfam.h).

## TimeMJD.to_value#assign:jd1 {trail}
This cannot lose precision.

## _check_val_type_not_quantity#if:hasattr(val1, "to") and getattr(val1, "unit", None) is not None {lead}
If val2 is a Quantity, the super() call that follows this check
will raise a TypeError.

## TimeDecimalYear {doc}

    Time as a decimal year, with integer values corresponding to midnight
    of the first day of each year.

    For example 2000.5 corresponds to the ISO time '2000-07-02 00:00:00'.

    Since for this format the length of the year varies between 365 and
    366 days, it is not possible to use Quantity input, in which a year
    is always 365.25 days.
    

## TimeDecimalYear._check_val_type#return {lead}
if val2 is a Quantity, super() will raise a TypeError.

## TimeDecimalYear.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeDecimalYear.set_jds#assign:scale {lead}
Possible enhancement: use np.unique to only compute start, stop
for unique values of iy_start.

## TimeDecimalYear.to_value#assign:iy_start, ims, ids, ihmsfs/arg:scale {trail}
precision=0

## TimeDecimalYear.to_value#assign:scale~2 {lead}
Possible enhancement: use np.unique to only compute start, stop
for unique values of iy_start.

## TimeDecimalYear.to_value#assign:dt {lead}
Trying to be precise, but more than float64 not useful.

## TimeFromEpoch {doc}

    Base class for times that represent the interval from a particular
    epoch as a numerical multiple of a unit time interval (e.g. seconds
    or days).
    

## TimeFromEpoch._epoch#return {lead}
Ideally we would use `def epoch(cls)` here and not have the instance
property below. However, this breaks the sphinx API docs generation
in a way that was not resolved. See #10406 for details.

## TimeFromEpoch.epoch {doc}
Reference epoch time from which the time interval is measured.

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

## TimeFromEpoch.set_jds#if:self.epoch.scale == self.scale {lead}
For the usual case that scale is the same as epoch_scale, we only need
to ensure that abs(jd2) <= 0.5. Since abs(self.epoch.jd2) <= 0.5 and
abs(frac) <= 0.5, we can do simple (fast) checks and arithmetic here
without another call to day_frac(). Note also that `round(jd2.item())`
is about 10x faster than `np.round(jd2)`` for a scalar.

## TimeFromEpoch.set_jds#try {lead}
Create a temporary Time object corresponding to the new (jd1, jd2) in
the epoch scale (e.g. UTC for TimeUnix) then convert that to the
desired time scale for this object.

A known limitation is that the transform from self.epoch_scale to
self.scale cannot involve any metadata like lat or lon.

## TimeFromEpoch.to_value#if:self.scale != self.epoch_scale {lead}
Make sure that scale is the same as epoch scale so we can just
subtract the epoch and convert

## TimeFromEpoch.to_value#assign:factor {lead}
This factor is guaranteed to be exactly representable, which
means time_from_epoch1 is calculated exactly.

## TimeUnix {doc}

    Unix time (UTC): seconds from 1970-01-01 00:00:00 UTC, ignoring leap seconds.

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
    -----
    This implementation is strictly a representation of the number of seconds
    (including leap seconds) since midnight UTC on 1980-01-06.  GPS can also be
    considered as a time scale which is ahead of TAI by a fixed offset
    (to within about 100 nanoseconds).

    For details, see https://www.usno.navy.mil/USNO/time/gps/usno-gps-time-transfer
    

## TimeGPS.unit {trail}
in days (1 day == 86400 seconds)

## TimeGPS.epoch_val2 {lead}
above epoch is the same as Time('1980-01-06 00:00:00', scale='utc').tai

## TimePlotDate.name {lead}
This corresponds to the zero reference time for matplotlib plot_date().
Note that TAI and UTC are equivalent at the reference time.

## TimePlotDate.epoch_val {trail}
Time('0001-01-01 00:00:00', scale='tai').jd - 1

## TimePlotDate.epoch {doc}
Reference epoch time from which the time interval is measured.

## TimePlotDate.epoch#try/import:matplotlib.dates {lead}
Matplotlib >= 3.3 has a get_epoch() function

## TimePlotDate.epoch#try/except:ImportError/assign:_epoch {lead}
If no get_epoch() then the epoch is '0001-01-01'

## TimePlotDate.epoch#try/else/assign:epoch_utc {lead}
Get the matplotlib date epoch as an ISOT string in UTC

## TimePlotDate.epoch#try/else/with:warnings.catch_warnings()/call:warnings.filterwarnings {lead}
Catch possible dubious year warnings from erfa

## TimeStardate {doc}

    Stardate: date units from 2318-07-05 12:00:00 UTC.
    For example, stardate 41153.7 is 00:52 on April 30, 2363.
    See http://trekguide.com/Stardates.htm#TNG for calculations and reference points.
    

## TimeStardate.unit {trail}
Stardate units per day

## TimeStardate.epoch_val {trail}
Date and time of stardate 00000.00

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
        

## TimeAstropyTime.__new__#if:val1.shape/if:any(tm.location is not None for tm in val1) {lead}
Collect individual location values and merge into a single location.

## TimeAstropyTime._location {lead}
Make a temporary hidden attribute to transfer location back to the
parent Time object where it needs to live.

## TimeDatetime.set_jds {doc}
Convert datetime object contained in val1 to jd1, jd2.

## TimeDatetime.set_jds#assign:iterator {lead}
Iterate through the datetime objects, getting year, month, etc.

## TimeDatetime.to_value#if:out_subfmt is not None/call:self._select_subfmts {lead}
Out_subfmt not allowed for this format, so raise the standard
exception by trying to validate the value.

## TimeDatetime.to_value#assign:scale {lead}
Rather than define a value property directly, we have a function,
since we want to be able to pass in timezone information.

## TimeDatetime.to_value#assign:iys, ims, ids, ihmsfs/arg:scale {trail}
6 for microsec

## TimeYMDHMS._check_val_type {doc}

        This checks inputs for the YMDHMS format.

        It is bit more complex than most format checkers because of the flexible
        input that is allowed.  Also, it actually coerces ``val1`` into an appropriate
        dict of ndarrays that can be used easily by ``set_jds()``.  This is useful
        because it makes it easy to get default values in that routine.

        Parameters
        ----------
        val1 : ndarray or None
        val2 : ndarray or None

        Returns
        -------
        val1_as_dict, val2 : val1 as dict or None, val2 is always None

        

## TimeYMDHMS._check_val_type#if:val1.dtype.names/assign:val1_as_dict {lead}
Convert to a dict of ndarray

## TimeYMDHMS._check_val_type#if:val1.dtype.names/elif:val1.shape == (0,)/return {lead}
Input was empty list [], so set to None and set_jds will handle this

## TimeYMDHMS._check_val_type#if:val1.dtype.names/elif:val1.dtype.kind == "O" and val1.shape == () and isinstance(val1.item(), dict)/assign:names {lead~1}
Code gets here for input as a dict.  The dict input
can be either scalar values or N-d arrays.

## TimeYMDHMS._check_val_type#if:val1.dtype.names/elif:val1.dtype.kind == "O" and val1.shape == () and isinstance(val1.item(), dict)/assign:names {lead~2}
Extract the item (which is a dict) and broadcast values to the
same shape here.

## TimeYMDHMS._check_val_type#assign:names {lead}
Check that the key names now are good.

## TimeYMDHMS.set_jds#if:val1 is None/assign:jd1 {lead}
Input was empty list []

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

    **Fast C-based parser**

    Time format classes can take advantage of a fast C-based parser if the times
    are represented as fixed-format strings with year, month, day-of-month,
    hour, minute, second, OR year, day-of-year, hour, minute, second. This can
    be a factor of 20 or more faster than the pure Python parser.

    Fixed format means that the components always have the same number of
    characters. The Python parser will accept ``2001-9-2`` as a date, but the C
    parser would require ``2001-09-02``.

    A subclass in this case must define a class attribute ``fast_parser_pars``
    which is a `dict` with all of the keys below. An inherited attribute is not
    checked, only an attribute in the class ``__dict__``.

    - ``delims`` (tuple of int): ASCII code for character at corresponding
      ``starts`` position (0 => no character)

    - ``starts`` (tuple of int): position where component starts (including
      delimiter if present). Use -1 for the month component for format that use
      day of year.

    - ``stops`` (tuple of int): position where component ends. Use -1 to
      continue to end of string, or for the month component for formats that use
      day of year.

    - ``break_allowed`` (tuple of int): if true (1) then the time string can
          legally end just before the corresponding component (e.g. "2000-01-01"
          is a valid time but "2000-01-01 12" is not).

    - ``has_day_of_year`` (int): 0 if dates have year, month, day; 1 if year,
      day-of-year
    

## TimeString.parse_string {doc}
Read time from a single string, using a set of possible formats.

## TimeString.parse_string#assign:components {lead}
Datetime components required for conversion to JD by ERFA, along
with the default values.

## TimeString.parse_string#try {lead}
Assume that anything following "." on the right side is a
floating fraction of a second.

## TimeString.parse_string#for:_, strptime_fmt_or_regex, _ in subfmts/if:timestr_has_fractional_digits {lead}
Add fractional seconds if they were in the original time string
and the subformat has seconds. A time like "2022-08-01.123" will
never pass this for a format like ISO and will raise a parsing
exception.

## TimeString.set_jds {doc}
Parse the time strings contained in val1 and set jd1, jd2.

## TimeString.set_jds#if:self.in_subfmt != "*" or "_fast_parser" not in self.__class__.__dict__ or conf.use_fast_parser == "False" {lead}
If specific input subformat is required then use the Python parser.
Also do this if Time format class does not define `use_fast_parser` or
if the fast parser is entirely disabled. Note that `use_fast_parser`
is ignored for format classes that don't have a fast parser.

## TimeString.set_jds#if:self.in_subfmt != "*" or "_fast_parser" not in self.__class__.__dict__ or conf.use_fast_parser == "False"/else/try/except:Exception/if:conf.use_fast_parser == "force" {lead}
Fall through to the Python parser unless fast is forced.

## TimeString.get_jds_python {doc}
Parse the time strings contained in val1 and get jd1, jd2.

## TimeString.get_jds_python#assign:subfmts {lead}
Select subformats based on current self.in_subfmt

## TimeString.get_jds_python#assign:to_string {lead}
Be liberal in what we accept: convert bytes to ascii.
Here .item() is needed for arrays with entries of unequal length,
to strip trailing 0 bytes.

## TimeString.get_jds_fast {doc}
Use fast C parser to parse time strings in val1 and get jd1, jd2.

## TimeString.get_jds_fast#if:val1.dtype.kind == "U" {lead}
Handle bytes or str input and convert to uint8.  We need to the
dtype _parse_times.dt_u1 instead of uint8, since otherwise it is
not possible to create a gufunc with structured dtype output.
See note about ufunc type resolver in pyerfa/erfa/ufunc.c.templ.

## TimeString.get_jds_fast#if:val1.dtype.kind == "U"/assign:val1_uint32 {lead}
Note: val1.astype('S') is *very* slow, so we check ourselves
that the input is pure ASCII.

## TimeString.get_jds_fast#if:val1.dtype.kind == "U"/assign:chars {lead}
It might be possible to avoid making a copy via astype with
cleverness in parse_times.c but leave that for another day.

## TimeString.get_jds_fast#assign:time_struct {lead}
Call the fast parsing ufunc.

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

## TimeString.value#if:self.precision > 0 and str_fmt.endswith("{sec:02d}") {lead}
TODO: fix this ugly hack

## TimeString.value#assign:outs {lead}
Try to optimize this later.  Can't pre-allocate because length of
output could change, e.g. year rolls from 999 to 1000.

## TimeISO {doc}

    ISO 8601 compliant date-time format "YYYY-MM-DD HH:MM:SS.sss...".
    For example, 2000-01-01 00:00:00.000 is midnight on January 1, 2000.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date_hm': date + hours, mins
    - 'date': date
    

## TimeISO.subfmts#item:( "date_hms", "%Y-%m-%d %H:%M:%S", "{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}:{sec:02d}", )/item:"{year:d}-{mon:02d}-{day:02d} {hour:02d}:{min:02d}:{sec:02d}" {lead}
XXX To Do - use strftime for output ??

## TimeISO.fast_parser_pars {lead}
Define positions and starting delimiter for year, month, day, hour,
minute, seconds components of an ISO time. This is used by the fast
C-parser parse_ymdhms_times()

 "2000-01-12 13:14:15.678"
  01234567890123456789012
  yyyy-mm-dd hh:mm:ss.fff
Parsed as ('yyyy', '-mm', '-dd', ' hh', ':mm', ':ss', '.fff')

## TimeISO.fast_parser_pars#arg:break_allowed {lead}
Break allowed *before*
             y  m  d  h  m  s  f

## TimeISO.parse_string#if:timestr.endswith("Z") {lead}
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
    

## TimeISOT.fast_parser_pars {lead}
See TimeISO for explanation

## TimeISOT.fast_parser_pars#arg:break_allowed {lead}
Break allowed *before*
             y  m  d  h  m  s  f

## TimeYearDayTime {doc}

    Year, day-of-year and time as "YYYY:DOY:HH:MM:SS.sss...".
    The day-of-year (DOY) goes from 001 to 365 (366 in leap years).
    For example, 2000:001:00:00:00.000 is midnight on January 1, 2000.

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date_hm': date + hours, mins
    - 'date': date
    

## TimeYearDayTime.fast_parser_pars {lead}
Define positions and starting delimiter for year, month, day, hour,
minute, seconds components of an ISO time. This is used by the fast
C-parser parse_ymdhms_times()

 "2000:123:13:14:15.678"
  012345678901234567890
  yyyy:ddd:hh:mm:ss.fff
Parsed as ('yyyy', ':ddd', ':hh', ':mm', ':ss', '.fff')

delims: character at corresponding `starts` position (0 => no character)
starts: position where component starts (including delimiter if present)
stops: position where component ends (-1 => continue to end of string)

## TimeYearDayTime.fast_parser_pars#arg:break_allowed {lead}
Break allowed before:
             y  m  d  h  m  s  f

## TimeDatetime64.set_jds#assign:mask {lead}
If there are any masked values in the ``val1`` datetime64 array
('NaT') then stub them with a valid date so downstream parse_string
will work.  The value under the mask is arbitrary but a "modern" date
is good.

## TimeDatetime64.set_jds#if:val1.dtype.name in ["datetime64[M]", "datetime64[Y]"] {lead}
Make sure M(onth) and Y(ear) dates will parse and convert to bytestring

## TimeDatetime64.set_jds#call:super().set_jds {lead}
Standard ISO string parsing now

## TimeDatetime64.set_jds#if:masked~2 {lead}
Finally apply mask if necessary

## TimeFITS {doc}

    FITS format: "[±Y]YYYY-MM-DD[THH:MM:SS[.sss]]".

    ISOT but can give signed five-digit year (mostly for negative years);

    The allowed subformats are:

    - 'date_hms': date + hours, mins, secs (and optional fractional secs)
    - 'date': date
    - 'longdate_hms': as 'date_hms', but with signed 5-digit year
    - 'longdate': as 'date', but with signed 5-digit year

    See Rots et al., 2015, A&A 574:A36 (arXiv:1409.7583).
    

## TimeFITS#assign:subfmts~2 {lead}
Add the regex that parses the scale and possible realization.
Support for this is deprecated.  Read old style but no longer write
in this style.

## TimeFITS.parse_string {doc}
Read time and deprecated scale if present.

## TimeFITS.parse_string#for:_, regex, _ in subfmts {lead}
Try parsing with any of the allowed sub-formats.

## TimeFITS.parse_string#if:tm["scale"] is not None {lead}
Scale and realization are deprecated and strings in this form
are no longer created.  We issue a warning but still use the value.

## TimeFITS.parse_string#if:tm["scale"] is not None/assign:fits_scale {lead}
If a scale was given, translate from a possible deprecated
timescale identifier to the scale used by Time.

## TimeFITS.parse_string#if:tm["scale"] is not None/if:self._scale is None {lead}
If no scale was given in the initialiser, set the scale to
that given in the string.  Realization is ignored
and is only supported to allow old-style strings to be
parsed.

## TimeFITS.value {doc}
Convert times to strings, using signed 5 digit if necessary.

## TimeFITS.value#if:"long" not in self.out_subfmt/assign:jd {lead}
If we have times before year 0 or after year 9999, we can
output only in a "long" format, using signed 5-digit years.

## TimeEpochDate {doc}

    Base class for support of Besselian and Julian epoch dates.
    

## TimeEpochDate._default_scale {trail}
As of astropy 3.2, this is no longer 'utc'.

## TimeEpochDate.set_jds#call:self._check_scale/arg:self._scale {trail}
validate scale.

## TimeBesselianEpoch {doc}
Besselian Epoch year as value(s) like 1950.0.

    Since for this format the length of the year varies, input needs to
    be floating point; it is not possible to use Quantity input, for
    which a year always equals 365.25 days.
    

## TimeBesselianEpoch._check_val_type#return {lead}
FIXME: is val2 really okay here?

## TimeJulianEpoch {doc}
Julian Epoch year as value(s) like 2000.0.

## TimeJulianEpoch.unit {trail}
365.25, the Julian year, for conversion to quantities

## TimeEpochDateString {doc}

    Base class to support string Besselian and Julian epoch dates
    such as 'B1950.0' or 'J2000.0' respectively.
    

## TimeEpochDateString._default_scale {trail}
As of astropy 3.2, this is no longer 'utc'.

## TimeEpochDateString.set_jds#assign:to_string {lead}
Be liberal in what we accept: convert bytes to ascii.

## TimeEpochDateString.set_jds#call:self._check_scale/arg:self._scale {trail}
validate scale.

## TimeEpochDateString.value#assign:str_fmt {lead}
Use old-style format since it is a factor of 2 faster

## TimeBesselianEpochString {doc}
Besselian Epoch year as string value(s) like 'B1950.0'.

## TimeJulianEpochString {doc}
Julian Epoch year as string value(s) like 'J2000.0'.

## TimeDeltaFormat {doc}
Base class for time delta representations.

## TimeDeltaFormat._check_scale {doc}

        Check that the scale is in the allowed list of scales, or is `None`.
        

## TimeDeltaNumeric.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## TimeDeltaNumeric.to_value#assign:factor {lead}
Note that 1/unit is always exactly representable, so the
following multiplications are exact.

## TimeDeltaSec {doc}
Time delta in SI seconds.

## TimeDeltaSec.unit {trail}
for quantity input

## TimeDeltaJD {doc}
Time delta in Julian days (86400 SI seconds).

## TimeDeltaDatetime {doc}
Time delta in datetime.timedelta.

## TimeDeltaDatetime.set_jds#call:self._check_scale/arg:self._scale {trail}
Validate scale.

## _broadcast_writeable#assign:shape {lead}
When using broadcast_arrays, *both* are flagged with
warn-on-write, even the one that wasn't modified, and
require "C" only clears the flag if it actually copied
anything.

## <module>#import:.core {lead}
Import symbols from core.py that are used in this module. This succeeds
because __init__.py imports format.py just before core.py.
