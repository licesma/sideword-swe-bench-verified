---
style: numpy
---

## <module> {doc}
Time offset classes for use with cftime.datetime objects

## <module> {lead~1}
The offset classes and mechanisms for generating time ranges defined in
this module were copied/adapted from those defined in pandas.  See in
particular the objects and methods defined in pandas.tseries.offsets
and pandas.core.indexes.datetimes.

## <module> {lead~2}
For reference, here is a copy of the pandas copyright notice:

## <module> {lead~3}
(c) 2011-2012, Lambda Foundry, Inc. and PyData Development Team
All rights reserved.

## <module> {lead~4}
Copyright (c) 2008-2011 AQR Capital Management, LLC
All rights reserved.

## <module>#import:__future__ {lead~1}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

## <module>#import:__future__ {lead~2}
    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

## <module>#import:__future__ {lead~3}
    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

## <module>#import:__future__ {lead~4}
    * Neither the name of the copyright holder nor the names of any
       contributors may be used to endorse or promote products derived
       from this software without specific prior written permission.

## <module>#import:__future__ {lead~5}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## get_date_type {doc}
Return the cftime date type for a given calendar name.

## BaseCFTimeOffset.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## BaseCFTimeOffset._get_offset_day#return {lead}
subclass must implement `_day_option`; calling from the base class
will raise NotImplementedError.

## Tick._next_higher_resolution {lead}
analogous https://github.com/pandas-dev/pandas/blob/ccb25ab1d24c4fb9691270706a59c8d319750870/pandas/_libs/tslibs/offsets.pyx#L806

## Tick.__mul__#if:isinstance(other, float)/if:np.isclose(n % 1, 0) {lead}
If the new `n` is an integer, we can represent it using the
 same BaseCFTimeOffset subclass as self, otherwise we need to move up
 to a higher-resolution subclass

## Tick.as_timedelta {doc}
All Tick subclasses must implement an as_timedelta method.

## _get_day_of_month {doc}
Find the day in `other`'s month that satisfies a BaseCFTimeOffset's
    onOffset policy, as described by the `day_option` argument.

    Parameters
    ----------
    other : cftime.datetime
    day_option : 'start', 'end'
        'start': returns 1
        'end': returns last day of the month

    Returns
    -------
    day_of_month : int

    

## _get_day_of_month#if:day_option == "start"/elif:day_option is None/raise:NotImplementedError {lead}
Note: unlike `_shift_month`, _get_day_of_month does not
allow day_option = None

## _days_in_month {doc}
The number of days in the month of the given date

## _adjust_n_months {doc}
Adjust the number of times a monthly offset is applied based
    on the day of a given date, and the reference day provided.
    

## _adjust_n_years {doc}
Adjust the number of times an annual offset is applied based on
    another date, and the reference day provided

## _shift_month {doc}
Shift the date to a month start or end a given number of months away.

## roll_qtrday {doc}
Possibly increment or decrement the number of periods to shift
    based on rollforward/rollbackward conventions.

    Parameters
    ----------
    other : cftime.datetime
    n : number of periods to increment, before adjusting for rolling
    month : int reference month giving the first month of the year
    day_option : 'start', 'end'
        The convention to use in finding the day in a given month against
        which to compare for rollforward/rollbackward decisions.
    modby : int 3 for quarters, 12 for years

    Returns
    -------
    n : int number of periods to increment

    See Also
    --------
    _get_day_of_month : Find the day in a month provided an offset.
    

## roll_qtrday#if:n > 0/if:months_since < 0 or ( months_since == 0 and other.day < _get_day_of_month(other, day_option) )/assign:n {lead}
pretend to roll back if on same month but
before compare_day

## roll_qtrday#if:n > 0/else/if:months_since > 0 or ( months_since == 0 and other.day > _get_day_of_month(other, day_option) )/assign:n {lead}
make sure to roll forward, so negate

## MonthBegin.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## MonthEnd.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## QuarterOffset {doc}
Quarter representation copied off of pandas/tseries/offsets.py

## QuarterOffset.__apply__#assign:months_since {lead}
months_since: find the calendar quarter containing other.month,
e.g. if other.month == 8, the calendar quarter is [Jul, Aug, Sep].
Then find the month in that quarter containing an onOffset date for
self.  `months_since` is the number of months to shift other.month
to get to this on-offset month.

## QuarterOffset.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## QuarterBegin._default_month {lead}
When converting a string to an offset, pandas converts
'QS' to a QuarterBegin offset starting in the month of
January.  When creating a QuarterBegin offset directly
from the constructor, however, the default month is March.
We follow that behavior here.

## QuarterBegin.rollforward {doc}
Roll date forward to nearest start of quarter

## QuarterBegin.rollback {doc}
Roll date backward to nearest start of quarter

## QuarterEnd._default_month {lead}
When converting a string to an offset, pandas converts
'Q' to a QuarterEnd offset starting in the month of
December.  When creating a QuarterEnd offset directly
from the constructor, however, the default month is March.
We follow that behavior here.

## QuarterEnd.rollforward {doc}
Roll date forward to nearest end of quarter

## QuarterEnd.rollback {doc}
Roll date backward to nearest end of quarter

## YearBegin.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## YearBegin.rollforward {doc}
Roll date forward to nearest start of year

## YearBegin.rollback {doc}
Roll date backward to nearest start of year

## YearEnd.onOffset {doc}
Check if the given date is in the set of possible dates created
        using a length-one version of this offset class.

## YearEnd.rollforward {doc}
Roll date forward to nearest end of year

## YearEnd.rollback {doc}
Roll date backward to nearest end of year

## CFTIME_TICKS {lead}
pandas defines these offsets as "Tick" objects, which for instance have
distinct behavior from monthly or longer frequencies in resample.

## to_offset {doc}
Convert a frequency string to the appropriate subclass of
    BaseCFTimeOffset.

## normalize_date {doc}
Round datetime down to midnight.

## _maybe_normalize_date {doc}
Round datetime down to midnight if normalize is True.

## _generate_linear_range {doc}
Generate an equally-spaced sequence of cftime.datetime objects between
    and including two dates (whose length equals the number of periods).

## _generate_range {doc}
Generate a regular range of cftime.datetime objects with a
    given time offset.

    Adapted from pandas.tseries.offsets.generate_range.

    Parameters
    ----------
    start : cftime.datetime, or None
        Start of range
    end : cftime.datetime, or None
        End of range
    periods : int, or None
        Number of elements in the sequence
    offset : BaseCFTimeOffset
        An offset class designed for working with cftime.datetime objects

    Returns
    -------
    A generator object
    

## cftime_range#if:count_not_none(start, end, periods, freq) != 3 {lead}
Adapted from pandas.core.indexes.datetimes._generate_range.

## date_range {doc}
Return a fixed frequency datetime index.

    The type (:py:class:`xarray.CFTimeIndex` or :py:class:`pandas.DatetimeIndex`)
    of the returned index depends on the requested calendar and on `use_cftime`.

    Parameters
    ----------
    start : str or datetime-like, optional
        Left bound for generating dates.
    end : str or datetime-like, optional
        Right bound for generating dates.
    periods : int, optional
        Number of periods to generate.
    freq : str or None, default: "D"
        Frequency strings can have multiples, e.g. "5H".
    tz : str or tzinfo, optional
        Time zone name for returning localized DatetimeIndex, for example
        'Asia/Hong_Kong'. By default, the resulting DatetimeIndex is
        timezone-naive. Only valid with pandas DatetimeIndex.
    normalize : bool, default: False
        Normalize start/end dates to midnight before generating date range.
    name : str, default: None
        Name of the resulting index
    closed : {"left", "right"} or None, default: None
        Make the interval closed with respect to the given frequency to the
        "left", "right", or both sides (None).
    calendar : str, default: "standard"
        Calendar type for the datetimes.
    use_cftime : boolean, optional
        If True, always return a CFTimeIndex.
        If False, return a pd.DatetimeIndex if possible or raise a ValueError.
        If None (default), return a pd.DatetimeIndex if possible,
        otherwise return a CFTimeIndex. Defaults to False if `tz` is not None.

    Returns
    -------
    CFTimeIndex or pd.DatetimeIndex

    See also
    --------
    pandas.date_range
    cftime_range
    date_range_like
    

## date_range_like {doc}
Generate a datetime array with the same frequency, start and end as
    another one, but in a different calendar.

    Parameters
    ----------
    source : DataArray, CFTimeIndex, or pd.DatetimeIndex
        1D datetime array
    calendar : str
        New calendar name.
    use_cftime : bool, optional
        If True, the output uses :py:class:`cftime.datetime` objects.
        If None (default), :py:class:`numpy.datetime64` values are used if possible.
        If False, :py:class:`numpy.datetime64` values are used or an error is raised.

    Returns
    -------
    DataArray
        1D datetime coordinate with the same start, end and frequency as the
        source, but in the new calendar. The start date is assumed to exist in
        the target calendar. If the end date doesn't exist, the code tries 1
        and 2 calendar days before. There is a special case when the source time
        series is daily or coarser and the end of the input range is on the
        last day of the month. Then the output range will also end on the last
        day of the month in the new calendar.
    

## date_range_like#if:is_np_datetime_like(source.dtype)/assign:source_calendar {lead}
We want to use datetime fields (datetime64 object don't have them)

## date_range_like#if:is_np_datetime_like(source.dtype)/else/if:isinstance(source, CFTimeIndex)/else {trail}
DataArray

## date_range_like#if:source_end.day == source_end.daysinmonth and isinstance( to_offset(freq), (YearEnd, QuarterEnd, MonthEnd, Day) ) {lead}
For the cases where the source ends on the end of the month, we expect the same in the new calendar.
