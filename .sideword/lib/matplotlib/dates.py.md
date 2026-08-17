---
style: numpy
---

## <module> {doc}

Matplotlib provides sophisticated date plotting capabilities, standing on the
shoulders of python :mod:`datetime` and the add-on module :mod:`dateutil`.


.. _date-format:

Matplotlib date format
----------------------
Matplotlib represents dates using floating point numbers specifying the number
of days since 0001-01-01 UTC, plus 1.  For example, 0001-01-01, 06:00 is 1.25,
not 0.25. Values < 1, i.e. dates before 0001-01-01 UTC are not supported.

There are a number of helper functions to convert between :mod:`datetime`
objects and Matplotlib dates:

.. currentmodule:: matplotlib.dates

.. autosummary::
   :nosignatures:

   datestr2num
   date2num
   num2date
   num2timedelta
   epoch2num
   num2epoch
   mx2num
   drange

.. note::

   Like Python's datetime, mpl uses the Gregorian calendar for all
   conversions between dates and floating point numbers. This practice
   is not universal, and calendar differences can cause confusing
   differences between what Python and mpl give as the number of days
   since 0001-01-01 and what other software and databases yield.  For
   example, the US Naval Observatory uses a calendar that switches
   from Julian to Gregorian in October, 1582.  Hence, using their
   calculator, the number of days between 0001-01-01 and 2006-04-01 is
   732403, whereas using the Gregorian calendar via the datetime
   module we find::

     In [1]: date(2006, 4, 1).toordinal() - date(1, 1, 1).toordinal()
     Out[1]: 732401

All the Matplotlib date converters, tickers and formatters are timezone aware.
If no explicit timezone is provided, the rcParam ``timezone`` is assumed.  If
you want to use a custom time zone, pass a :class:`datetime.tzinfo` instance
with the tz keyword argument to :func:`num2date`, :func:`.plot_date`, and any
custom date tickers or locators you create.

A wide range of specific and general purpose date tick locators and
formatters are provided in this module.  See
:mod:`matplotlib.ticker` for general information on tick locators
and formatters.  These are described below.

The dateutil_ module provides additional code to handle date ticking, making it
easy to place ticks on any kinds of dates.  See examples below.

.. _dateutil: https://dateutil.readthedocs.io

Date tickers
------------

Most of the date tickers can locate single or multiple values.  For
example::

    # import constants for the days of the week
    from matplotlib.dates import MO, TU, WE, TH, FR, SA, SU

    # tick on mondays every week
    loc = WeekdayLocator(byweekday=MO, tz=tz)

    # tick on mondays and saturdays
    loc = WeekdayLocator(byweekday=(MO, SA))

In addition, most of the constructors take an interval argument::

    # tick on mondays every second week
    loc = WeekdayLocator(byweekday=MO, interval=2)

The rrule locator allows completely general date ticking::

    # tick every 5th easter
    rule = rrulewrapper(YEARLY, byeaster=1, interval=5)
    loc = RRuleLocator(rule)

Here are all the date tickers:

    * :class:`MicrosecondLocator`: locate microseconds

    * :class:`SecondLocator`: locate seconds

    * :class:`MinuteLocator`: locate minutes

    * :class:`HourLocator`: locate hours

    * :class:`DayLocator`: locate specified days of the month

    * :class:`WeekdayLocator`: Locate days of the week, e.g., MO, TU

    * :class:`MonthLocator`: locate months, e.g., 7 for july

    * :class:`YearLocator`: locate years that are multiples of base

    * :class:`RRuleLocator`: locate using a `matplotlib.dates.rrulewrapper`.
      `.rrulewrapper` is a simple wrapper around dateutil_'s `dateutil.rrule`
      which allow almost arbitrary date tick specifications.  See :doc:`rrule
      example </gallery/ticks_and_spines/date_demo_rrule>`.

    * :class:`AutoDateLocator`: On autoscale, this class picks the best
      :class:`DateLocator` (e.g., :class:`RRuleLocator`)
      to set the view limits and the tick
      locations.  If called with ``interval_multiples=True`` it will
      make ticks line up with sensible multiples of the tick intervals.  E.g.
      if the interval is 4 hours, it will pick hours 0, 4, 8, etc as ticks.
      This behaviour is not guaranteed by default.

Date formatters
---------------

Here all all the date formatters:

    * :class:`AutoDateFormatter`: attempts to figure out the best format
      to use.  This is most useful when used with the :class:`AutoDateLocator`.

    * :class:`ConciseDateFormatter`: also attempts to figure out the best
      format to use, and to make the format as compact as possible while
      still having complete date information.  This is most useful when used
      with the :class:`AutoDateLocator`.

    * :class:`DateFormatter`: use :func:`strftime` format strings

    * :class:`IndexDateFormatter`: date plots with implicit *x*
      indexing.


## _get_rc_timezone {doc}
Retrieve the preferred timezone from the rcParams dictionary.

## JULIAN_OFFSET {trail}
Julian date at 0001-01-01

## _to_ordinalf {doc}

    Convert :mod:`datetime` or :mod:`date` to the Gregorian date as UTC float
    days, preserving hours, minutes, seconds and microseconds.  Return value
    is a :func:`float`.
    

## _to_ordinalf#assign:tzi {lead}
Convert to UTC

## _to_ordinalf#assign:cdate {lead}
If it's sufficiently datetime-like, it will have a `date()` method

## _to_ordinalf#if:cdate is not None/assign:midnight_time {lead}
Get a datetime object at midnight UTC

## _to_ordinalf#if:cdate is not None/assign:base {lead}
Append the seconds as a fraction of a day

## _to_ordinalf_np_vectorized {lead}
a version of _to_ordinalf that can operate on numpy arrays

## _dt64_to_ordinalf {doc}

    Convert `numpy.datetime64` or an ndarray of those types to Gregorian
    date as UTC float.  Roundoff is via float64 precision.  Practically:
    microseconds for dates between 290301 BC, 294241 AD, milliseconds for
    larger dates (see `numpy.datetime64`).  Nanoseconds aren't possible
    because we do times compared to ``0001-01-01T00:00:00`` (plus one day).
    

## _dt64_to_ordinalf#assign:extra {lead}
the "extra" ensures that we at least allow the dynamic range out to
seconds.  That should get out to +/-2e11 years.

## _from_ordinalf {doc}

    Convert Gregorian float of the date, preserving hours, minutes,
    seconds and microseconds.  Return value is a `.datetime`.

    The input date *x* is a float in ordinal days at UTC, and the output will
    be the specified `.datetime` object corresponding to that time in
    timezone *tz*, or if *tz* is ``None``, in the timezone specified in
    :rc:`timezone`.
    

## _from_ordinalf#assign:musec_prec {lead}
Since the input date `x` float is unable to preserve microsecond
precision of time representation in non-antique years, the
resulting datetime is rounded to the nearest multiple of
`musec_prec`. A value of 20 is appropriate for current dates.

## _from_ordinalf#if:x < 30 * 365 {lead}
For people trying to plot with full microsecond precision, enable
an early-year workaround

## _from_ordinalf#assign:dt~2 {lead}
add hours, minutes, seconds, microseconds

## _from_ordinalf_np_vectorized {lead}
a version of _from_ordinalf that can operate on numpy arrays

## strpdate2num {doc}

    Use this class to parse date strings to matplotlib datenums when
    you know the date format string of the date you are parsing.
    

## strpdate2num.__init__ {doc}
 fmt: any valid strptime format is supported 

## strpdate2num.__call__ {doc}
s : string to be converted
           return value: a date2num float
        

## bytespdate2num {doc}

    Use this class to parse date strings to matplotlib datenums when
    you know the date format string of the date you are parsing.  See
    :doc:`/gallery/misc/load_converter.py`.
    

## bytespdate2num.__init__ {doc}

        Args:
            fmt: any valid strptime format is supported
            encoding: encoding to use on byte input (default: 'utf-8')
        

## bytespdate2num.__call__ {doc}

        Args:
            b: byte input to be converted
        Returns:
            A date2num float
        

## _dateutil_parser_parse_np_vectorized {lead}
a version of dateutil.parser.parse that can operate on numpy arrays

## datestr2num {doc}

    Convert a date string to a datenum using :func:`dateutil.parser.parse`.

    Parameters
    ----------
    d : string or sequence of strings
        The dates to convert.

    default : datetime instance, optional
        The default date to use when fields are missing in *d*.
    

## date2num {doc}

    Convert datetime objects to Matplotlib dates.

    Parameters
    ----------
    d : `datetime.datetime` or `numpy.datetime64` or sequences of these

    Returns
    -------
    float or sequence of floats
        Number of days (fraction part represents hours, minutes, seconds, ms)
        since 0001-01-01 00:00:00 UTC, plus one.

    Notes
    -----
    The addition of one here is a historical artifact. Also, note that the
    Gregorian calendar is assumed; this is not universal practice.
    For details see the module docstring.
    

## date2num#if:hasattr(d, "values")/assign:d {lead}
this unpacks pandas series or dataframes...

## julian2num {doc}

    Convert a Julian date (or sequence) to a Matplotlib date (or sequence).

    Parameters
    ----------
    j : float or sequence of floats
        Julian date(s)

    Returns
    -------
    float or sequence of floats
        Matplotlib date(s)
    

## num2julian {doc}

    Convert a Matplotlib date (or sequence) to a Julian date (or sequence).

    Parameters
    ----------
    n : float or sequence of floats
        Matplotlib date(s)

    Returns
    -------
    float or sequence of floats
        Julian date(s)
    

## num2date {doc}

    Convert Matplotlib dates to `~datetime.datetime` objects.

    Parameters
    ----------
    x : float or sequence of floats
        Number of days (fraction part represents hours, minutes, seconds)
        since 0001-01-01 00:00:00 UTC, plus one.
    tz : string, optional
        Timezone of *x* (defaults to rcparams ``timezone``).

    Returns
    -------
    `~datetime.datetime` or sequence of `~datetime.datetime`
        Dates are returned in timezone *tz*.

        If *x* is a sequence, a sequence of :class:`datetime` objects will
        be returned.

    Notes
    -----
    The addition of one here is a historical artifact. Also, note that the
    Gregorian calendar is assumed; this is not universal practice.
    For details, see the module docstring.
    

## num2timedelta {doc}

    Convert number of days to a `~datetime.timedelta` object.

    If *x* is a sequence, a sequence of `~datetime.timedelta` objects will
    be returned.

    Parameters
    ----------
    x : float, sequence of floats
        Number of days. The fraction part represents hours, minutes, seconds.

    Returns
    -------
    `datetime.timedelta` or list[`datetime.timedelta`]

    

## drange {doc}

    Return a sequence of equally spaced Matplotlib dates.

    The dates start at *dstart* and reach up to, but not including *dend*.
    They are spaced by *delta*.

    Parameters
    ----------
    dstart, dend : `~datetime.datetime`
        The date limits.
    delta : `datetime.timedelta`
        Spacing of the dates.

    Returns
    -------
    drange : `numpy.array`
        A list floats representing Matplotlib dates.

    

## drange#assign:num {lead}
calculate the difference between dend and dstart in times of delta

## drange#assign:dinterval_end {lead}
calculate end of the interval which will be generated

## drange#if:dinterval_end >= dend {lead}
ensure, that an half open interval will be generated [dstart, dend)

## drange#if:dinterval_end >= dend/assign:dinterval_end {lead}
if the endpoint is greater than dend, just subtract one delta

## drange#assign:f2~2/arg:dinterval_end {trail}
new float-endpoint

## DateFormatter {lead}
\# date tickers and formatters ###

## DateFormatter {doc}

    Format a tick (in seconds since the epoch) with a `strftime` format string.
    

## DateFormatter.__init__ {doc}

        Parameters
        ----------
        fmt : str
            `strftime` format string
        tz : `tzinfo`
        

## DateFormatter._replace_common_substr {doc}
Helper function for replacing substrings sub1 and sub2
        located at the same indexes in strings s1 and s2 respectively,
        with the string replacement.  It is expected that sub1 and sub2
        have the same length.  Returns the pair s1, s2 after the
        substitutions.
        

## DateFormatter._replace_common_substr#assign:i {lead}
Find common indexes of substrings sub1 in s1 and sub2 in s2
and make substitutions inplace. Because this is inplace,
it is okay if len(replacement) != len(sub1), len(sub2).

## DateFormatter.strftime_pre_1900 {doc}
Call time.strftime for years before 1900 by rolling
        forward a multiple of 28 years.

        *fmt* is a :func:`strftime` format string.

        Dalke: I hope I did this math right.  Every 28 years the
        calendar repeats, except through century leap years excepting
        the 400 year leap years.  But only if you're using the Gregorian
        calendar.
        

## DateFormatter.strftime_pre_1900#assign:fmt {lead}
Since python's time module's strftime implementation does not
support %f microsecond (but the datetime module does), use a
regular expression substitution to replace instances of %f.
Note that this can be useful since python's floating-point
precision representation for datetime causes precision to be
more accurate closer to year 0 (around the year 2000, precision
can be at 10s of microseconds).

## DateFormatter.strftime_pre_1900#assign:delta {lead}
For every non-leap year century, advance by
6 years to get into the 28-year repeat cycle

## DateFormatter.strftime_pre_1900#assign:year1 {lead}
Move to between the years 1973 and 2000

## DateFormatter.strftime_pre_1900#assign:s1 {lead}
Generate timestamp string for year and year+28

## DateFormatter.strftime_pre_1900#assign:s1, s2~1 {lead}
Replace instances of respective years (both 2-digit and 4-digit)
that are located at the same indexes of s1, s2 with dt's year.
Note that C++'s strftime implementation does not use padded
zeros or padded whitespace for %y or %Y for years before 100, but
uses padded zeros for %x. (For example, try the runnable examples
with .tm_year in the interval [-1900, -1800] on
http://en.cppreference.com/w/c/chrono/strftime.) For ease of
implementation, we always use padded zeros for %y, %Y, and %x.

## DateFormatter.strftime {doc}

        Refer to documentation for :meth:`datetime.datetime.strftime`

        *fmt* is a :meth:`datetime.datetime.strftime` format string.

        Warning: For years before 1900, depending upon the current
        locale it is possible that the year displayed with %x might
        be incorrect. For years before 100, %y and %Y will yield
        zero-padded strings.
        

## DateFormatter.strftime#if:dt.year >= 1900/return {lead}
Note: in python 3.3 this is okay for years >= 1000,
refer to http://bugs.python.org/issue1777412

## IndexDateFormatter {doc}

    Use with :class:`~matplotlib.ticker.IndexLocator` to cycle format
    strings by index.
    

## IndexDateFormatter.__init__ {doc}

        *t* is a sequence of dates (floating point days).  *fmt* is a
        :func:`strftime` format string.
        

## IndexDateFormatter.__call__ {doc}
Return the label for time *x* at position *pos*

## ConciseDateFormatter.__init__ {doc}

        Autoformat the date labels.  The default format is used to form an
        initial string, and then redundant elements are removed.
        

## ConciseDateFormatter.__init__#if:formats {lead}
there are 6 levels with each level getting a specific format
0: mostly years,  1: months,  2: days,
3: hours, 4: minutes, 5: seconds

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%Y' {trail}
ticks are mostly years

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%b' {trail}
ticks are mostly months

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%d' {trail}
ticks are mostly days

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%H:%M'~1 {trail}
hrs

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%H:%M'~2 {trail}
min

## ConciseDateFormatter.__init__#if:formats/else/assign:self.formats/item:'%S.%f' {trail}
secs

## ConciseDateFormatter.__init__#if:zero_formats {lead}
fmt for zeros ticks at this level.  These are
ticks that should be labeled w/ info the level above.
like 1 Jan can just be labled "Jan".  02:02:00 can
just be labeled 02:02.

## ConciseDateFormatter.__init__#if:zero_formats/elif:formats/assign:self.zero_formats {lead}
use the users formats for the zero tick formats

## ConciseDateFormatter.__init__#if:zero_formats/else/assign:self.zero_formats {lead}
make the defaults a bit nicer:

## ConciseDateFormatter.format_ticks#assign:fmts {lead}
basic algorithm:
1) only display a part of the date if it changes over the ticks.
2) don't display the smaller part of the date if:
   it is always the same or if it is the start of the
   year, month, day etc.
fmt for most ticks at this level

## ConciseDateFormatter.format_ticks#assign:zerofmts {lead}
format beginnings of days, months, years, etc...

## ConciseDateFormatter.format_ticks#assign:offsetfmts {lead}
offset fmt are for the offset in the upper left of the
or lower right of the axis.

## ConciseDateFormatter.format_ticks#for:level in range(5, -1, -1) {lead}
determine the level we will label at:
mostly 0: years,  1: months,  2: days,
3: hours, 4: minutes, 5: seconds, 6: microseconds

## ConciseDateFormatter.format_ticks#assign:zerovals {lead}
level is the basic level we will label at.
now loop through and decide the actual ticklabels

## ConciseDateFormatter.format_ticks#for:nn in range(len(tickdate))/if:level < 5/else/if:tickdatetime[nn].second == tickdatetime[nn].microsecond == 0 {lead}
special handling for seconds + microseconds

## ConciseDateFormatter.format_ticks#if:level >= 5 {lead}
special handling of seconds and microseconds:
strip extra zeros and decimal if possible.
this is complicated by two factors.  1) we have some level-4 strings
here (i.e. 03:00, '0.50000', '1.000') 2) we would like to have the
same number of decimals for each string (i.e. 0.5 and 1.0).

## ConciseDateFormatter.format_ticks#if:self.show_offset/assign:self.offset_string {lead}
set the offset string:

## AutoDateFormatter.__init__ {lead~1}
This can be improved by providing some user-level direction on
how to choose the best format (precedence, etc...)

## AutoDateFormatter.__init__ {lead~2}
Perhaps a 'struct' that has a field for each time-type where a
zero would indicate "don't show" and a number would indicate
"show" with some sort of priority.  Same priorities could mean
show all with the same priority.

## AutoDateFormatter.__init__ {lead~3}
Or more simply, perhaps just a format string for each
possibility...

## AutoDateFormatter.__init__ {doc}

        Autoformat the date labels.  The default format is the one to use
        if none of the values in ``self.scaled`` are greater than the unit
        returned by ``locator._get_unit()``.
        

## AutoDateFormatter.__call__#assign:fmt {lead}
Pick the first scale which is greater than the locator unit.

## rrulewrapper._update_rrule#if:'dtstart' in kwargs {lead}
rrule does not play nicely with time zones - especially pytz time
zones, it's best to use naive zones and attach timezones once the
datetimes are returned

## rrulewrapper._attach_tzinfo#if:hasattr(tzinfo, 'localize') {lead}
pytz zones are attached by "localizing" the datetime

## rrulewrapper._aware_return_wrapper {doc}
Decorator function that allows rrule methods to handle tzinfo.

## rrulewrapper._aware_return_wrapper#if:self._tzinfo is None {lead}
This is only necessary if we're actually attaching a tzinfo

## rrulewrapper._aware_return_wrapper.normalize_arg {lead}
All datetime arguments must be naive. If they are not naive, they are
converted to the _tzinfo zone before dropping the zone.

## rrulewrapper._aware_return_wrapper#if:not returns_list {lead}
There are two kinds of functions we care about - ones that return
dates and ones that return lists of dates.

## DateLocator {doc}

    Determines the tick locations when plotting dates.

    This class is subclassed by other Locators and
    is not meant to be used on its own.
    

## DateLocator.__init__ {doc}

        *tz* is a :class:`tzinfo` instance.
        

## DateLocator.set_tzinfo {doc}

        Set time zone info.
        

## DateLocator.datalim_to_dt {doc}

        Convert axis data interval to datetime objects.
        

## DateLocator.viewlim_to_dt {doc}

        Converts the view interval to datetime objects.
        

## DateLocator._get_unit {doc}

        Return how many days a unit of the locator is; used for
        intelligent autoscaling.
        

## DateLocator._get_interval {doc}

        Return the number of units for each tick.
        

## DateLocator.nonsingular {doc}

        Given the proposed upper and lower extent, adjust the range
        if it is too close to being singular (i.e. a range of ~0).

        

## RRuleLocator.__init__ {lead}
use the dateutil rrule instance

## RRuleLocator.__call__#try {lead}
if no data have been set, this will tank with a ValueError

## RRuleLocator.tick_values#try~1 {lead}
We need to cap at the endpoints of valid datetime

## RRuleLocator.tick_values#try~2/except:(ValueError, OverflowError)/assign:stop {lead}
The magic number!

## RRuleLocator._get_unit {doc}

        Return how many days a unit of the locator is; used for
        intelligent autoscaling.
        

## RRuleLocator.get_unit_generic#if:freq == YEARLY/else/return {lead}
error

## RRuleLocator.get_unit_generic#if:freq == YEARLY/else/return {trail}
or should this just return '1'?

## RRuleLocator.autoscale {doc}

        Set the view limits to include the data range.
        

## RRuleLocator.autoscale#try~1 {lead}
We need to cap at the endpoints of valid datetime

## RRuleLocator.autoscale#try~2/except:ValueError/assign:stop {lead}
The magic number!

## AutoDateLocator {doc}

    On autoscale, this class picks the best
    :class:`DateLocator` to set the view limits and the tick
    locations.
    

## AutoDateLocator.__init__ {doc}

        *minticks* is the minimum number of ticks desired, which is used to
        select the type of ticking (yearly, monthly, etc.).

        *maxticks* is the maximum number of ticks desired, which controls
        any interval between ticks (ticking every other, every 3, etc.).
        For really fine-grained control, this can be a dictionary mapping
        individual rrule frequency constants (YEARLY, MONTHLY, etc.)
        to their own maximum number of ticks.  This can be used to keep
        the number of ticks appropriate to the format chosen in
        :class:`AutoDateFormatter`. Any frequency not specified in this
        dictionary is given a default value.

        *tz* is a :class:`tzinfo` instance.

        *interval_multiples* is a boolean that indicates whether ticks
        should be chosen to be multiple of the interval. This will lock
        ticks to 'nicer' locations. For example, this will force the
        ticks to be at hours 0,6,12,18 when hourly ticking is done at
        6 hour intervals.

        The AutoDateLocator has an interval dictionary that maps the
        frequency of the tick (a constant from dateutil.rrule) and a
        multiple allowed for that ticking.  The default looks like this::

          self.intervald = {
            YEARLY  : [1, 2, 4, 5, 10, 20, 40, 50, 100, 200, 400, 500,
                      1000, 2000, 4000, 5000, 10000],
            MONTHLY : [1, 2, 3, 4, 6],
            DAILY   : [1, 2, 3, 7, 14],
            HOURLY  : [1, 2, 3, 4, 6, 12],
            MINUTELY: [1, 5, 10, 15, 30],
            SECONDLY: [1, 5, 10, 15, 30],
            MICROSECONDLY: [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000,
                           5000, 10000, 20000, 50000, 100000, 200000, 500000,
                           1000000],
            }

        The interval is used to specify multiples that are appropriate for
        the frequency of ticking. For instance, every 7 days is sensible
        for daily ticks, but for minutes/seconds, 15 or 30 make sense.
        You can customize this dictionary by doing::

          locator = AutoDateLocator()
          locator.intervald[HOURLY] = [3] # only show every 3 hours
        

## AutoDateLocator.__init__#if:maxticks is not None/try/except:TypeError/assign:self.maxticks {lead}
Assume we were given an integer. Use this as the maximum
number of ticks for every frequency and create a
dictionary for this

## AutoDateLocator.__init__#if:interval_multiples/assign:self.intervald[DAILY] {lead}
Swap "3" for "4" in the DAILY list; If we use 3 we get bad
tick loc for months w/ 31 days: 1, 4,..., 28, 31, 1
If we use 4 then we get: 1, 5, ... 25, 29, 1

## AutoDateLocator.__call__ {doc}
Return the locations of the ticks

## AutoDateLocator.nonsingular#if:vmin == vmax {lead}
whatever is thrown at us, we can scale the unit.
But default nonsingular date plots at an ~4 year period.

## AutoDateLocator.refresh {doc}
Refresh internal information based on current limits.

## AutoDateLocator.autoscale {doc}
Try to choose the view limits intelligently.

## AutoDateLocator.get_locator {doc}
Pick the best locator based on a distance.

## AutoDateLocator.get_locator#if:dmin > dmax {lead}
take absolute difference

## AutoDateLocator.get_locator#assign:numYears {lead}
The following uses a mix of calls to relativedelta and timedelta
methods because there is incomplete overlap in the functionality of
these similar functions, and it's best to avoid doing our own math
whenever possible.

## AutoDateLocator.get_locator#assign:numDays {trail}
Avoids estimates of days/month, days/year

## AutoDateLocator.get_locator#assign:byranges {lead}
Default setting of bymonth, etc. to pass to rrule
[unused (for year), bymonth, bymonthday, byhour, byminute,
 bysecond, unused (for microseconds)]

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums)) {lead}
Loop over all the frequencies and try to find one that gives at
least a minticks tick positions.  Once this is found, look for
an interval from an list specific to that frequency that gives no
more than maxticks tick positions. Also, set up some ranges
(bymonth, etc.) as appropriate to be passed to rrulewrapper.

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/if:num < self.minticks {lead}
If this particular frequency doesn't give enough ticks, continue

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/if:num < self.minticks/assign:byranges[i] {lead}
Since we're not using this particular frequency, set
the corresponding by_ to None so the rrule can act as
appropriate

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/for:interval in self.intervald[freq] {lead}
Find the first available interval that doesn't give too many
ticks

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/for:interval in self.intervald[freq]/else/call:cbook._warn_external {lead}
We went through the whole loop without breaking, default to
the last interval in the list and raise a warning

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/assign:self._freq {lead}
Set some parameters as appropriate

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums))/if:self._byranges[i] and self.interval_multiples/if:i in (DAILY, WEEKLY)/if:interval == 14/assign:byranges[i] {lead}
just make first and 15th.  Avoids 30th.

## YearLocator {doc}

    Make ticks on a given day of each year that is a multiple of base.

    Examples::

      # Tick every year on Jan 1st
      locator = YearLocator()

      # Tick every 5 years on July 4th
      locator = YearLocator(5, month=7, day=4)
    

## YearLocator.__init__ {doc}

        Mark years that are multiple of base on a given month and day
        (default jan 1).
        

## YearLocator.__init__#if:not hasattr(tz, 'localize')/assign:self.replaced['tzinfo'] {lead}
if tz is pytz, we need to do this w/ the localize fcn,
otherwise datetime.replace works fine...

## YearLocator.__call__#try {lead}
if no data have been set, this will tank with a ValueError

## YearLocator.tick_values#if:hasattr(self.tz, 'localize')/if:not vmin.tzinfo {lead}
look after pytz

## YearLocator.tick_values#while:True/if:hasattr(self.tz, 'localize')/if:not dt.tzinfo {lead}
look after pytz

## YearLocator.autoscale {doc}

        Set the view limits to include the data range.
        

## MonthLocator {doc}

    Make ticks on occurrences of each month, e.g., 1, 3, 12.
    

## MonthLocator.__init__ {doc}

        Mark every month in *bymonth*; *bymonth* can be an int or
        sequence.  Default is ``range(1,13)``, i.e. every month.

        *interval* is the interval between each iteration.  For
        example, if ``interval=2``, mark every second occurrence.
        

## MonthLocator.__init__#if:bymonth is None/elif:isinstance(bymonth, np.ndarray)/assign:bymonth {lead}
This fixes a bug in dateutil <= 2.3 which prevents the use of
numpy arrays in (among other things) the bymonthday, byweekday
and bymonth parameters.

## WeekdayLocator {doc}

    Make ticks on occurrences of each weekday.
    

## WeekdayLocator.__init__ {doc}

        Mark every weekday in *byweekday*; *byweekday* can be a number or
        sequence.

        Elements of *byweekday* must be one of MO, TU, WE, TH, FR, SA,
        SU, the constants from :mod:`dateutil.rrule`, which have been
        imported into the :mod:`matplotlib.dates` namespace.

        *interval* specifies the number of weeks to skip.  For example,
        ``interval=2`` plots every second week.
        

## WeekdayLocator.__init__#if:isinstance(byweekday, np.ndarray)/expr:[x.item() for x in byweekday.astype(int)] {lead}
This fixes a bug in dateutil <= 2.3 which prevents the use of
numpy arrays in (among other things) the bymonthday, byweekday
and bymonth parameters.

## DayLocator {doc}

    Make ticks on occurrences of each day of the month.  For example,
    1, 15, 30.
    

## DayLocator.__init__ {doc}

        Mark every day in *bymonthday*; *bymonthday* can be an int or
        sequence.

        Default is to tick every day of the month: ``bymonthday=range(1,32)``
        

## DayLocator.__init__#if:bymonthday is None/elif:isinstance(bymonthday, np.ndarray)/assign:bymonthday {lead}
This fixes a bug in dateutil <= 2.3 which prevents the use of
numpy arrays in (among other things) the bymonthday, byweekday
and bymonth parameters.

## HourLocator {doc}

    Make ticks on occurrences of each hour.
    

## HourLocator.__init__ {doc}

        Mark every hour in *byhour*; *byhour* can be an int or sequence.
        Default is to tick every hour: ``byhour=range(24)``

        *interval* is the interval between each iteration.  For
        example, if ``interval=2``, mark every second occurrence.
        

## MinuteLocator {doc}

    Make ticks on occurrences of each minute.
    

## MinuteLocator.__init__ {doc}

        Mark every minute in *byminute*; *byminute* can be an int or
        sequence.  Default is to tick every minute: ``byminute=range(60)``

        *interval* is the interval between each iteration.  For
        example, if ``interval=2``, mark every second occurrence.
        

## SecondLocator {doc}

    Make ticks on occurrences of each second.
    

## SecondLocator.__init__ {doc}

        Mark every second in *bysecond*; *bysecond* can be an int or
        sequence.  Default is to tick every second: ``bysecond = range(60)``

        *interval* is the interval between each iteration.  For
        example, if ``interval=2``, mark every second occurrence.

        

## MicrosecondLocator {doc}

    Make ticks on regular intervals of one or more microsecond(s).

    .. note::

        Due to the floating point representation of time in days since
        0001-01-01 UTC (plus 1), plotting data with microsecond time
        resolution does not work well with current dates.

        If you want microsecond resolution time plots, it is strongly
        recommended to use floating point seconds, not datetime-like
        time representation.

        If you really must use datetime.datetime() or similar and still
        need microsecond precision, your only chance is to use very
        early years; using year 0001 is recommended.

    

## MicrosecondLocator.__init__ {doc}

        *interval* is the interval between each iteration.  For
        example, if ``interval=2``, mark every second microsecond.

        

## MicrosecondLocator.__call__#try {lead}
if no data have been set, this will tank with a ValueError

## MicrosecondLocator._get_unit {doc}

        Return how many days a unit of the locator is; used for
        intelligent autoscaling.
        

## MicrosecondLocator._get_interval {doc}

        Return the number of units for each tick.
        

## epoch2num {doc}

    Convert an epoch or sequence of epochs to the new date format,
    that is days since 0001.
    

## num2epoch {doc}

    Convert days since 0001 to epoch.  *d* can be a number or sequence.
    

## mx2num {doc}

    Convert mx :class:`datetime` instance (or sequence of mx
    instances) to the new date format.
    

## date_ticker_factory {doc}

    Create a date locator with *numticks* (approx) and a date formatter
    for *span* in days.  Return value is (locator, formatter).
    

## date_ticker_factory#assign:months {trail}
Approx

## date_ticker_factory#assign:years {trail}
Approx

## date_ticker_factory#if:years > numticks/assign:locator/arg:int(years / numticks)/arg:years / numticks {trail}
define

## seconds {doc}

    Return seconds as days.
    

## minutes {doc}

    Return minutes as days.
    

## hours {doc}

    Return hours as days.
    

## weeks {doc}

    Return weeks as days.
    

## DateConverter {doc}

    Converter for datetime.date and datetime.datetime data,
    or for date/time data represented as it would be converted
    by :func:`date2num`.

    The 'unit' tag for such data is None or a tzinfo instance.
    

## DateConverter.axisinfo {doc}

        Return the :class:`~matplotlib.units.AxisInfo` for *unit*.

        *unit* is a tzinfo instance or None.
        The *axis* argument is required but not used.
        

## DateConverter.convert {doc}

        If *value* is not already a number or sequence of numbers,
        convert it with :func:`date2num`.

        The *unit* and *axis* arguments are not used.
        

## DateConverter.default_units {doc}

        Return the tzinfo instance of *x* or of its first element, or None
        

## ConciseDateConverter {doc}

    Converter for datetime.date and datetime.datetime data,
    or for date/time data represented as it would be converted
    by :func:`date2num`.

    The 'unit' tag for such data is None or a tzinfo instance.
    

## ConciseDateConverter.axisinfo {doc}

        Return the :class:`~matplotlib.units.AxisInfo` for *unit*.

        *unit* is a tzinfo instance or None.
        The *axis* argument is required but not used.
        
