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

## <module> {lead~5}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

## <module>#import:re {lead~1}
    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

## <module>#import:re {lead~2}
    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

## <module>#import:re {lead~3}
    * Neither the name of the copyright holder nor the names of any
       contributors may be used to endorse or promote products derived
       from this software without specific prior written permission.

## <module>#import:re {lead~4}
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
    

## _shift_month#if:LooseVersion(cftime.__version__) < LooseVersion("1.0.4")/return {lead}
dayofwk=-1 is required to update the dayofwk and dayofyr attributes of
the returned date object in versions of cftime between 1.0.2 and
1.0.3.4.  It can be removed for versions of cftime greater than
1.0.3.4.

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
