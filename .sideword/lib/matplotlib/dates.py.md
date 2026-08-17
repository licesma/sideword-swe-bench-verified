---
style: numpy
---

## <module> {doc}

Matplotlib provides sophisticated date plotting capabilities, standing on the
shoulders of python :mod:`datetime` and the add-on module dateutil_.

By default, Matplotlib uses the units machinery described in
`~matplotlib.units` to convert `datetime.datetime`, and `numpy.datetime64`
objects when plotted on an x- or y-axis. The user does not
need to do anything for dates to be formatted, but dates often have strict
formatting needs, so this module provides many axis locators and formatters.
A basic example using `numpy.datetime64` is::

    import numpy as np

    times = np.arange(np.datetime64('2001-01-02'),
                      np.datetime64('2002-02-03'), np.timedelta64(75, 'm'))
    y = np.random.randn(len(times))

    fig, ax = plt.subplots()
    ax.plot(times, y)

.. seealso::

    - :doc:`/gallery/text_labels_and_annotations/date`
    - :doc:`/gallery/ticks/date_concise_formatter`
    - :doc:`/gallery/ticks/date_demo_convert`

.. _date-format:

Matplotlib date format
----------------------

Matplotlib represents dates using floating point numbers specifying the number
of days since a default epoch of 1970-01-01 UTC; for example,
1970-01-01, 06:00 is the floating point number 0.25. The formatters and
locators require the use of `datetime.datetime` objects, so only dates between
year 0001 and 9999 can be represented.  Microsecond precision
is achievable for (approximately) 70 years on either side of the epoch, and
20 microseconds for the rest of the allowable range of dates (year 0001 to
9999). The epoch can be changed at import time via `.dates.set_epoch` or
:rc:`dates.epoch` to other dates if necessary; see
:doc:`/gallery/ticks/date_precision_and_epochs` for a discussion.

.. note::

   Before Matplotlib 3.3, the epoch was 0000-12-31 which lost modern
   microsecond precision and also made the default axis limit of 0 an invalid
   datetime.  In 3.3 the epoch was changed as above.  To convert old
   ordinal floats to the new epoch, users can do::

     new_ordinal = old_ordinal + mdates.date2num(np.datetime64('0000-12-31'))


There are a number of helper functions to convert between :mod:`datetime`
objects and Matplotlib dates:

.. currentmodule:: matplotlib.dates

.. autosummary::
   :nosignatures:

   datestr2num
   date2num
   num2date
   num2timedelta
   drange
   set_epoch
   get_epoch

.. note::

   Like Python's `datetime.datetime`, Matplotlib uses the Gregorian calendar
   for all conversions between dates and floating point numbers. This practice
   is not universal, and calendar differences can cause confusing
   differences between what Python and Matplotlib give as the number of days
   since 0001-01-01 and what other software and databases yield.  For
   example, the US Naval Observatory uses a calendar that switches
   from Julian to Gregorian in October, 1582.  Hence, using their
   calculator, the number of days between 0001-01-01 and 2006-04-01 is
   732403, whereas using the Gregorian calendar via the datetime
   module we find::

     In [1]: date(2006, 4, 1).toordinal() - date(1, 1, 1).toordinal()
     Out[1]: 732401

All the Matplotlib date converters, tickers and formatters are timezone aware.
If no explicit timezone is provided, :rc:`timezone` is assumed, provided as a
string.  If you want to use a different timezone, pass the *tz* keyword
argument of `num2date` to any date tickers or locators you create.  This can
be either a `datetime.tzinfo` instance or a string with the timezone name that
can be parsed by `~dateutil.tz.gettz`.

A wide range of specific and general purpose date tick locators and
formatters are provided in this module.  See
:mod:`matplotlib.ticker` for general information on tick locators
and formatters.  These are described below.

The dateutil_ module provides additional code to handle date ticking, making it
easy to place ticks on any kinds of dates.  See examples below.

.. _dateutil: https://dateutil.readthedocs.io

Date tickers
------------

Most of the date tickers can locate single or multiple values.  For example::

    # import constants for the days of the week
    from matplotlib.dates import MO, TU, WE, TH, FR, SA, SU

    # tick on Mondays every week
    loc = WeekdayLocator(byweekday=MO, tz=tz)

    # tick on Mondays and Saturdays
    loc = WeekdayLocator(byweekday=(MO, SA))

In addition, most of the constructors take an interval argument::

    # tick on Mondays every second week
    loc = WeekdayLocator(byweekday=MO, interval=2)

The rrule locator allows completely general date ticking::

    # tick every 5th easter
    rule = rrulewrapper(YEARLY, byeaster=1, interval=5)
    loc = RRuleLocator(rule)

The available date tickers are:

* `MicrosecondLocator`: Locate microseconds.

* `SecondLocator`: Locate seconds.

* `MinuteLocator`: Locate minutes.

* `HourLocator`: Locate hours.

* `DayLocator`: Locate specified days of the month.

* `WeekdayLocator`: Locate days of the week, e.g., MO, TU.

* `MonthLocator`: Locate months, e.g., 7 for July.

* `YearLocator`: Locate years that are multiples of base.

* `RRuleLocator`: Locate using a `rrulewrapper`.
  `rrulewrapper` is a simple wrapper around dateutil_'s `dateutil.rrule`
  which allow almost arbitrary date tick specifications.
  See :doc:`rrule example </gallery/ticks/date_demo_rrule>`.

* `AutoDateLocator`: On autoscale, this class picks the best `DateLocator`
  (e.g., `RRuleLocator`) to set the view limits and the tick locations.  If
  called with ``interval_multiples=True`` it will make ticks line up with
  sensible multiples of the tick intervals.  For example, if the interval is
  4 hours, it will pick hours 0, 4, 8, etc. as ticks.  This behaviour is not
  guaranteed by default.

Date formatters
---------------

The available date formatters are:

* `AutoDateFormatter`: attempts to figure out the best format to use.  This is
  most useful when used with the `AutoDateLocator`.

* `ConciseDateFormatter`: also attempts to figure out the best format to use,
  and to make the format as compact as possible while still having complete
  date information.  This is most useful when used with the `AutoDateLocator`.

* `DateFormatter`: use `~datetime.datetime.strftime` format strings.


## __getattr__.JULIAN_OFFSET#arg:property(lambda self: 1721424.5)/arg:lambda self: 1721424.5 {post}
Julian date at 0000-12-31
note that the Julian day epoch is achievable w/
np.datetime64('-4713-11-24T12:00:00'); datetime64 is proleptic
Gregorian and BC has a one-year offset.  So
np.datetime64('0000-12-31') - np.datetime64('-4713-11-24T12:00') =
1721424.5
Ref: https://en.wikipedia.org/wiki/Julian_day

## _get_tzinfo {doc}

    Generate `~datetime.tzinfo` from a string or return `~datetime.tzinfo`.
    If None, retrieve the preferred timezone from the rcParams dictionary.
    

## EPOCH_OFFSET {lead}
Time-related constants.

## MICROSECONDLY {lead}
EPOCH_OFFSET is not used by matplotlib

## _epoch {lead}
default epoch: passed to np.datetime64...

## _reset_epoch_test_example {doc}

    Reset the Matplotlib date epoch so it can be set again.

    Only for use in tests and examples.
    

## set_epoch {doc}

    Set the epoch (origin for dates) for datetime calculations.

    The default epoch is :rc:`dates.epoch` (by default 1970-01-01T00:00).

    If microsecond accuracy is desired, the date being plotted needs to be
    within approximately 70 years of the epoch. Matplotlib internally
    represents dates as days since the epoch, so floating point dynamic
    range needs to be within a factor of 2^52.

    `~.dates.set_epoch` must be called before any dates are converted
    (i.e. near the import section) or a RuntimeError will be raised.

    See also :doc:`/gallery/ticks/date_precision_and_epochs`.

    Parameters
    ----------
    epoch : str
        valid UTC date parsable by `numpy.datetime64` (do not include
        timezone).

    

## get_epoch {doc}

    Get the epoch used by `.dates`.

    Returns
    -------
    epoch : str
        String for the epoch (parsable by `numpy.datetime64`).
    

## _dt64_to_ordinalf {doc}

    Convert `numpy.datetime64` or an `numpy.ndarray` of those types to
    Gregorian date as UTC float relative to the epoch (see `.get_epoch`).
    Roundoff is float64 precision.  Practically: microseconds for dates
    between 290301 BC, 294241 AD, milliseconds for larger dates
    (see `numpy.datetime64`).
    

## _dt64_to_ordinalf#assign:dseconds {lead}
the "extra" ensures that we at least allow the dynamic range out to
seconds.  That should get out to +/-2e11 years.

## _from_ordinalf {doc}

    Convert Gregorian float of the date, preserving hours, minutes,
    seconds and microseconds.  Return value is a `.datetime`.

    The input date *x* is a float in ordinal days at UTC, and the output will
    be the specified `.datetime` object corresponding to that time in
    timezone *tz*, or if *tz* is ``None``, in the timezone specified in
    :rc:`timezone`.
    

## _from_ordinalf#assign:dt~2 {lead}
convert from datetime64 to datetime:

## _from_ordinalf#assign:dt~3 {lead}
datetime64 is always UTC:

## _from_ordinalf#assign:dt~4 {lead}
but maybe we are working in a different timezone so move.

## _from_ordinalf#if:np.abs(x) > 70 * 365 {lead}
fix round off errors

## _from_ordinalf#if:np.abs(x) > 70 * 365/assign:ms {lead}
if x is big, round off to nearest twenty microseconds.
This avoids floating point roundoff error

## _from_ordinalf_np_vectorized {lead}
a version of _from_ordinalf that can operate on numpy arrays

## _dateutil_parser_parse_np_vectorized {lead}
a version of dateutil.parser.parse that can operate on numpy arrays

## datestr2num {doc}

    Convert a date string to a datenum using `dateutil.parser.parse`.

    Parameters
    ----------
    d : str or sequence of str
        The dates to convert.

    default : datetime.datetime, optional
        The default date to use when fields are missing in *d*.
    

## date2num {doc}

    Convert datetime objects to Matplotlib dates.

    Parameters
    ----------
    d : `datetime.datetime` or `numpy.datetime64` or sequences of these

    Returns
    -------
    float or sequence of floats
        Number of days since the epoch.  See `.get_epoch` for the
        epoch, which can be changed by :rc:`date.epoch` or `.set_epoch`.  If
        the epoch is "1970-01-01T00:00:00" (default) then noon Jan 1 1970
        ("1970-01-01T12:00:00") returns 0.5.

    Notes
    -----
    The Gregorian calendar is assumed; this is not universal practice.
    For details see the module docstring.
    

## date2num#assign:d~1 {lead}
Unpack in case of e.g. Pandas or xarray object

## date2num#assign:iterable {lead}
make an iterable, but save state to unpack later:

## date2num#if:not np.issubdtype(d.dtype, np.datetime64) {lead}
convert to datetime64 arrays, if not already:

## date2num#if:not np.issubdtype(d.dtype, np.datetime64)/if:not d.size {lead}
datetime arrays

## date2num#if:not np.issubdtype(d.dtype, np.datetime64)/if:not d.size/return {lead}
deals with an empty array...

## date2num#if:not np.issubdtype(d.dtype, np.datetime64)/if:tzi is not None/assign:d~1 {lead}
make datetime naive:

## julian2num {doc}

    Convert a Julian date (or sequence) to a Matplotlib date (or sequence).

    Parameters
    ----------
    j : float or sequence of floats
        Julian dates (days relative to 4713 BC Jan 1, 12:00:00 Julian
        calendar or 4714 BC Nov 24, 12:00:00, proleptic Gregorian calendar).

    Returns
    -------
    float or sequence of floats
        Matplotlib dates (days relative to `.get_epoch`).
    

## julian2num#assign:dt {lead}
Julian offset defined above is relative to 0000-12-31, but we need
relative to our current epoch:

## julian2num#return/arg:j {trail}
Handles both scalar & nonscalar j.

## num2julian {doc}

    Convert a Matplotlib date (or sequence) to a Julian date (or sequence).

    Parameters
    ----------
    n : float or sequence of floats
        Matplotlib dates (days relative to `.get_epoch`).

    Returns
    -------
    float or sequence of floats
        Julian dates (days relative to 4713 BC Jan 1, 12:00:00).
    

## num2julian#assign:dt {lead}
Julian offset defined above is relative to 0000-12-31, but we need
relative to our current epoch:

## num2julian#return/arg:n {trail}
Handles both scalar & nonscalar j.

## num2date {doc}

    Convert Matplotlib dates to `~datetime.datetime` objects.

    Parameters
    ----------
    x : float or sequence of floats
        Number of days (fraction part represents hours, minutes, seconds)
        since the epoch.  See `.get_epoch` for the
        epoch, which can be changed by :rc:`date.epoch` or `.set_epoch`.
    tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
        Timezone of *x*. If a string, *tz* is passed to `dateutil.tz`.

    Returns
    -------
    `~datetime.datetime` or sequence of `~datetime.datetime`
        Dates are returned in timezone *tz*.

        If *x* is a sequence, a sequence of `~datetime.datetime` objects will
        be returned.

    Notes
    -----
    The Gregorian calendar is assumed; this is not universal practice.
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
    `numpy.array`
        A list floats representing Matplotlib dates.

    

## drange#assign:num {lead}
calculate the difference between dend and dstart in times of delta

## drange#assign:dinterval_end {lead}
calculate end of the interval which will be generated

## drange#if:dinterval_end >= dend {lead}
ensure, that an half open interval will be generated [dstart, dend)

## drange#if:dinterval_end >= dend/assign:dinterval_end {lead}
if the endpoint is greater than or equal to dend,
just subtract one delta

## drange#assign:f2~2/arg:dinterval_end {trail}
new float-endpoint

## _wrap_in_tex#assign:ret_text~2 {lead}
Braces ensure symbols are not spaced like binary operators.

## _wrap_in_tex#assign:ret_text~3 {lead}
To not concatenate space between numbers.

## DateFormatter {lead}
\# date tickers and formatters ###

## DateFormatter {doc}

    Format a tick (in days since the epoch) with a
    `~datetime.datetime.strftime` format string.
    

## DateFormatter.__init__ {doc}

        Parameters
        ----------
        fmt : str
            `~datetime.datetime.strftime` format string
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        usetex : bool, default: :rc:`text.usetex`
            To enable/disable the use of TeX's math mode for rendering the
            results of the formatter.
        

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
like 1 Jan can just be labelled "Jan".  02:02:00 can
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
format beginnings of days, months, years, etc.

## ConciseDateFormatter.format_ticks#assign:offsetfmts {lead}
offset fmt are for the offset in the upper left of the
or lower right of the axis.

## ConciseDateFormatter.format_ticks#for:level in range(5, -1, -1) {lead}
determine the level we will label at:
mostly 0: years,  1: months,  2: days,
3: hours, 4: minutes, 5: seconds, 6: microseconds

## ConciseDateFormatter.format_ticks#for:level in range(5, -1, -1)/if:len(unique) > 1/if:level < 2 and np.any(unique == 1) {lead}
if 1 is included in unique, the year is shown in ticks

## ConciseDateFormatter.format_ticks#for:level in range(5, -1, -1)/if:len(unique) > 1/elif:level == 0/assign:level {lead}
all tickdate are the same, so only micros might be different
set to the most precise (6: microseconds doesn't exist...)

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

## ConciseDateFormatter.format_ticks#if:show_offset/assign:self.offset_string {lead}
set the offset string:

## AutoDateFormatter {doc}

    A `.Formatter` which attempts to figure out the best format to use.  This
    is most useful when used with the `AutoDateLocator`.

    `.AutoDateFormatter` has a ``.scale`` dictionary that maps tick scales (the
    interval in days between one major tick) to format strings; this dictionary
    defaults to ::

        self.scaled = {
            DAYS_PER_YEAR: rcParams['date.autoformatter.year'],
            DAYS_PER_MONTH: rcParams['date.autoformatter.month'],
            1: rcParams['date.autoformatter.day'],
            1 / HOURS_PER_DAY: rcParams['date.autoformatter.hour'],
            1 / MINUTES_PER_DAY: rcParams['date.autoformatter.minute'],
            1 / SEC_PER_DAY: rcParams['date.autoformatter.second'],
            1 / MUSECONDS_PER_DAY: rcParams['date.autoformatter.microsecond'],
        }

    The formatter uses the format string corresponding to the lowest key in
    the dictionary that is greater or equal to the current scale.  Dictionary
    entries can be customized::

        locator = AutoDateLocator()
        formatter = AutoDateFormatter(locator)
        formatter.scaled[1/(24*60)] = '%M:%S' # only show min and sec

    Custom callables can also be used instead of format strings.  The following
    example shows how to use a custom format function to strip trailing zeros
    from decimal seconds and adds the date to the first ticklabel::

        def my_format_function(x, pos=None):
            x = matplotlib.dates.num2date(x)
            if pos == 0:
                fmt = '%D %H:%M:%S.%f'
            else:
                fmt = '%H:%M:%S.%f'
            label = x.strftime(fmt)
            label = label.rstrip("0")
            label = label.rstrip(".")
            return label

        formatter.scaled[1/(24*60)] = my_format_function
    

## AutoDateFormatter.__init__ {lead~1}
This can be improved by providing some user-level direction on
how to choose the best format (precedence, etc.).

## AutoDateFormatter.__init__ {lead~2}
Perhaps a 'struct' that has a field for each time-type where a
zero would indicate "don't show" and a number would indicate
"show" with some sort of priority.  Same priorities could mean
show all with the same priority.

## AutoDateFormatter.__init__ {lead~3}
Or more simply, perhaps just a format string for each
possibility...

## AutoDateFormatter.__init__ {doc}

        Autoformat the date labels.

        Parameters
        ----------
        locator : `.ticker.Locator`
            Locator that this axis is using.

        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.

        defaultfmt : str
            The default format to use if none of the values in ``self.scaled``
            are greater than the unit returned by ``locator._get_unit()``.

        usetex : bool, default: :rc:`text.usetex`
            To enable/disable the use of TeX's math mode for rendering the
            results of the formatter. If any entries in ``self.scaled`` are set
            as functions, then it is up to the customized function to enable or
            disable TeX's math mode itself.
        

## AutoDateFormatter.__call__#assign:fmt {lead}
Pick the first scale which is greater than the locator unit.

## rrulewrapper {doc}

    A simple wrapper around a `dateutil.rrule` allowing flexible
    date tick specifications.
    

## rrulewrapper.__init__ {doc}

        Parameters
        ----------
        freq : {YEARLY, MONTHLY, WEEKLY, DAILY, HOURLY, MINUTELY, SECONDLY}
            Tick frequency. These constants are defined in `dateutil.rrule`,
            but they are accessible from `matplotlib.dates` as well.
        tzinfo : `datetime.tzinfo`, optional
            Time zone information. The default is None.
        **kwargs
            Additional keyword arguments are passed to the `dateutil.rrule`.
        

## rrulewrapper.set {doc}
Set parameters for an existing wrapper.

## rrulewrapper._update_rrule#if:'dtstart' in kwargs {lead}
rrule does not play nicely with timezones - especially pytz time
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

        Parameters
        ----------
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## DateLocator.set_tzinfo {doc}

        Set timezone info.

        Parameters
        ----------
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## DateLocator.datalim_to_dt {doc}
Convert axis data interval to datetime objects.

## DateLocator.viewlim_to_dt {doc}
Convert the view interval to datetime objects.

## DateLocator._get_unit {doc}

        Return how many days a unit of the locator is; used for
        intelligent autoscaling.
        

## DateLocator._get_interval {doc}

        Return the number of units for each tick.
        

## DateLocator.nonsingular {doc}

        Given the proposed upper and lower extent, adjust the range
        if it is too close to being singular (i.e. a range of ~0).
        

## DateLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/return {lead}
Except if there is no data, then use 1970 as default.

## RRuleLocator.__init__ {lead}
use the dateutil rrule instance

## RRuleLocator.__call__#try {lead}
if no data have been set, this will tank with a ValueError

## RRuleLocator._create_rrule#assign:delta {lead}
set appropriate rrule dtstart and until and return
start and end

## RRuleLocator._create_rrule#try~1 {lead}
We need to cap at the endpoints of valid datetime

## RRuleLocator._create_rrule#try~1/except:(ValueError, OverflowError)/assign:start {lead}
cap

## RRuleLocator._create_rrule#try~2/except:(ValueError, OverflowError)/assign:stop {lead}
cap

## RRuleLocator._get_unit#assign:freq {lead}
docstring inherited

## RRuleLocator.get_unit_generic#if:freq == YEARLY/else/return {lead}
error

## RRuleLocator.get_unit_generic#if:freq == YEARLY/else/return {trail}
or should this just return '1'?

## AutoDateLocator {doc}

    On autoscale, this class picks the best `DateLocator` to set the view
    limits and the tick locations.

    Attributes
    ----------
    intervald : dict

        Mapping of tick frequencies to multiples allowed for that ticking.
        The default is ::

            self.intervald = {
                YEARLY  : [1, 2, 4, 5, 10, 20, 40, 50, 100, 200, 400, 500,
                           1000, 2000, 4000, 5000, 10000],
                MONTHLY : [1, 2, 3, 4, 6],
                DAILY   : [1, 2, 3, 7, 14, 21],
                HOURLY  : [1, 2, 3, 4, 6, 12],
                MINUTELY: [1, 5, 10, 15, 30],
                SECONDLY: [1, 5, 10, 15, 30],
                MICROSECONDLY: [1, 2, 5, 10, 20, 50, 100, 200, 500,
                                1000, 2000, 5000, 10000, 20000, 50000,
                                100000, 200000, 500000, 1000000],
            }

        where the keys are defined in `dateutil.rrule`.

        The interval is used to specify multiples that are appropriate for
        the frequency of ticking. For instance, every 7 days is sensible
        for daily ticks, but for minutes/seconds, 15 or 30 make sense.

        When customizing, you should only modify the values for the existing
        keys. You should not add or delete entries.

        Example for forcing ticks every 3 hours::

            locator = AutoDateLocator()
            locator.intervald[HOURLY] = [3]  # only show every 3 hours
    

## AutoDateLocator.__init__ {doc}

        Parameters
        ----------
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        minticks : int
            The minimum number of ticks desired; controls whether ticks occur
            yearly, monthly, etc.
        maxticks : int
            The maximum number of ticks desired; controls the interval between
            ticks (ticking every other, every 3, etc.).  For fine-grained
            control, this can be a dictionary mapping individual rrule
            frequency constants (YEARLY, MONTHLY, etc.) to their own maximum
            number of ticks.  This can be used to keep the number of ticks
            appropriate to the format chosen in `AutoDateFormatter`. Any
            frequency not specified in this dictionary is given a default
            value.
        interval_multiples : bool, default: True
            Whether ticks should be chosen to be multiple of the interval,
            locking them to 'nicer' locations.  For example, this will force
            the ticks to be at hours 0, 6, 12, 18 when hourly ticking is done
            at 6 hour intervals.
        

## AutoDateLocator.__init__#if:maxticks is not None/try/except:TypeError/assign:self.maxticks {lead}
Assume we were given an integer. Use this as the maximum
number of ticks for every frequency and create a
dictionary for this

## AutoDateLocator.__init__#if:interval_multiples/assign:self.intervald[DAILY] {lead}
Swap "3" for "4" in the DAILY list; If we use 3 we get bad
tick loc for months w/ 31 days: 1, 4, ..., 28, 31, 1
If we use 4 then we get: 1, 5, ... 25, 29, 1

## AutoDateLocator.__call__#assign:dmin, dmax {lead}
docstring inherited

## AutoDateLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax) {lead}
whatever is thrown at us, we can scale the unit.
But default nonsingular date plots at an ~4 year period.

## AutoDateLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/return {lead}
Except if there is no data, then use 1970 as default.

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
Avoids estimates of days/month, days/year.

## AutoDateLocator.get_locator#assign:byranges {lead}
Default setting of bymonth, etc. to pass to rrule
[unused (for year), bymonth, bymonthday, byhour, byminute,
 bysecond, unused (for microseconds)]

## AutoDateLocator.get_locator#for:i, (freq, num) in enumerate(zip(self._freqs, nums)) {lead}
Loop over all the frequencies and try to find one that gives at
least a minticks tick positions.  Once this is found, look for
an interval from a list specific to that frequency that gives no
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

        Parameters
        ----------
        base : int, default: 1
            Mark ticks every *base* years.
        month : int, default: 1
            The month on which to place the ticks, starting from 1. Default is
            January.
        day : int, default: 1
            The day on which to place the ticks.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## YearLocator._create_rrule#assign:ymin {lead}
'start' needs to be a multiple of the interval to create ticks on
interval multiples when the tick frequency is YEARLY

## MonthLocator {doc}

    Make ticks on occurrences of each month, e.g., 1, 3, 12.
    

## MonthLocator.__init__ {doc}

        Parameters
        ----------
        bymonth : int or list of int, default: all months
            Ticks will be placed on every month in *bymonth*. Default is
            ``range(1, 13)``, i.e. every month.
        bymonthday : int, default: 1
            The day on which to place the ticks.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## WeekdayLocator {doc}

    Make ticks on occurrences of each weekday.
    

## WeekdayLocator.__init__ {doc}

        Parameters
        ----------
        byweekday : int or list of int, default: all days
            Ticks will be placed on every weekday in *byweekday*. Default is
            every day.

            Elements of *byweekday* must be one of MO, TU, WE, TH, FR, SA,
            SU, the constants from :mod:`dateutil.rrule`, which have been
            imported into the :mod:`matplotlib.dates` namespace.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## DayLocator {doc}

    Make ticks on occurrences of each day of the month.  For example,
    1, 15, 30.
    

## DayLocator.__init__ {doc}

        Parameters
        ----------
        bymonthday : int or list of int, default: all days
            Ticks will be placed on every day in *bymonthday*. Default is
            ``bymonthday=range(1, 32)``, i.e., every day of the month.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## HourLocator {doc}

    Make ticks on occurrences of each hour.
    

## HourLocator.__init__ {doc}

        Parameters
        ----------
        byhour : int or list of int, default: all hours
            Ticks will be placed on every hour in *byhour*. Default is
            ``byhour=range(24)``, i.e., every hour.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## MinuteLocator {doc}

    Make ticks on occurrences of each minute.
    

## MinuteLocator.__init__ {doc}

        Parameters
        ----------
        byminute : int or list of int, default: all minutes
            Ticks will be placed on every minute in *byminute*. Default is
            ``byminute=range(60)``, i.e., every minute.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## SecondLocator {doc}

    Make ticks on occurrences of each second.
    

## SecondLocator.__init__ {doc}

        Parameters
        ----------
        bysecond : int or list of int, default: all seconds
            Ticks will be placed on every second in *bysecond*. Default is
            ``bysecond = range(60)``, i.e., every second.
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## MicrosecondLocator {doc}

    Make ticks on regular intervals of one or more microsecond(s).

    .. note::

        By default, Matplotlib uses a floating point representation of time in
        days since the epoch, so plotting data with
        microsecond time resolution does not work well for
        dates that are far (about 70 years) from the epoch (check with
        `~.dates.get_epoch`).

        If you want sub-microsecond resolution time plots, it is strongly
        recommended to use floating point seconds, not datetime-like
        time representation.

        If you really must use datetime.datetime() or similar and still
        need microsecond precision, change the time origin via
        `.dates.set_epoch` to something closer to the dates being plotted.
        See :doc:`/gallery/ticks/date_precision_and_epochs`.

    

## MicrosecondLocator.__init__ {doc}

        Parameters
        ----------
        interval : int, default: 1
            The interval between each iteration. For example, if
            ``interval=2``, mark every second occurrence.
        tz : str or `~datetime.tzinfo`, default: :rc:`timezone`
            Ticks timezone. If a string, *tz* is passed to `dateutil.tz`.
        

## MicrosecondLocator.__call__#try {lead}
if no data have been set, this will tank with a ValueError

## MicrosecondLocator._get_unit#return {lead}
docstring inherited

## MicrosecondLocator._get_interval#return {lead}
docstring inherited

## date_ticker_factory {doc}

    Create a date locator with *numticks* (approx) and a date formatter
    for *span* in days.  Return value is (locator, formatter).
    

## date_ticker_factory#assign:months {trail}
Approx

## date_ticker_factory#assign:years {trail}
Approx

## date_ticker_factory#if:years > numticks/assign:locator/arg:int(years / numticks)/arg:years / numticks {trail}
define

## DateConverter {doc}

    Converter for `datetime.date` and `datetime.datetime` data, or for
    date/time data represented as it would be converted by `date2num`.

    The 'unit' tag for such data is None or a `~datetime.tzinfo` instance.
    

## DateConverter.axisinfo {doc}

        Return the `~matplotlib.units.AxisInfo` for *unit*.

        *unit* is a `~datetime.tzinfo` instance or None.
        The *axis* argument is required but not used.
        

## DateConverter.convert {doc}

        If *value* is not already a number or sequence of numbers, convert it
        with `date2num`.

        The *unit* and *axis* arguments are not used.
        

## DateConverter.default_units {doc}

        Return the `~datetime.tzinfo` instance of *x* or of its first element,
        or None
        

## ConciseDateConverter.__init__ {lead}
docstring inherited

## ConciseDateConverter.axisinfo#assign:tz {lead}
docstring inherited

## _SwitchableDateConverter {doc}

    Helper converter-like object that generates and dispatches to
    temporary ConciseDateConverter or DateConverter instances based on
    :rc:`date.converter` and :rc:`date.interval_multiples`.
    
