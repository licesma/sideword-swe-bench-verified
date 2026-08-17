---
style: numpy
---

## <module> {doc}
DatetimeIndex analog for cftime.datetime objects

## <module> {lead~1}
The pandas.Index subclass defined here was copied and adapted for
use with cftime.datetime objects based on the source code defining
pandas.DatetimeIndex.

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

## CFTIME_REPR_LENGTH {lead}
constants for cftimeindex.repr

## build_pattern#for:sep, name, sub_pattern in pieces/call:pattern_list.append/arg:(sep if sep else "") + named(name, sub_pattern) {post}
TODO: allow timezone offsets?

## _parse_iso8601_with_reso#for:attr in ["year", "month", "day", "hour", "minute", "second"]/if:value is not None/assign:replace[attr] {lead}
Note ISO8601 conventions allow for fractional seconds.
TODO: Consider adding support for sub-second resolution?

## _parsed_string_to_bounds {doc}
Generalization of
    pandas.tseries.index.DatetimeIndex._parsed_string_to_bounds
    for use with non-standard calendars and cftime.datetime
    objects.
    

## get_date_field {doc}
Adapted from pandas.tslib.get_date_field

## _field_accessor {doc}
Adapted from pandas.tseries.index._field_accessor

## format_row {doc}
Format a single row from format_times.

## format_times {doc}
Format values of cftimeindex as pd.Index.

## format_attrs {doc}
Format attributes of CFTimeIndex for __repr__.

## CFTimeIndex {doc}
Custom Index for working with CF calendars and dates

    All elements of a CFTimeIndex must be cftime.datetime objects.

    Parameters
    ----------
    data : array or CFTimeIndex
        Sequence of cftime.datetime objects to use in index
    name : str, default: None
        Name of the resulting index

    See Also
    --------
    cftime_range
    

## CFTimeIndex.__repr__ {doc}

        Return a string representation for this object.
        

## CFTimeIndex.__repr__#assign:full_repr_str {lead}
oneliner only if smaller than display_width

## CFTimeIndex.__repr__#if:len(full_repr_str) > display_width/if:len(attrs_str) >= display_width - offset {lead}
if attrs_str too long, one per line

## CFTimeIndex._partial_date_slice#if:self.is_monotonic_increasing/if:len(times) and ( (start < times[0] and end < times[0]) or (start > times[-1] and end > times[-1]) )/raise:KeyError {lead}
we are out of range

## CFTimeIndex._partial_date_slice#if:self.is_monotonic_increasing/assign:left {lead}
a monotonic (sorted) series can be sliced

## CFTimeIndex._get_string_slice {doc}
Adapted from pandas.tseries.index.DatetimeIndex._get_string_slice

## CFTimeIndex._get_nearest_indexer {doc}
Adapted from pandas.Index._get_nearest_indexer

## CFTimeIndex._filter_indexer_tolerance {doc}
Adapted from pandas.Index._filter_indexer_tolerance

## CFTimeIndex.get_loc {doc}
Adapted from pandas.tseries.index.DatetimeIndex.get_loc

## CFTimeIndex._maybe_cast_slice_bound {doc}
Adapted from
        pandas.tseries.index.DatetimeIndex._maybe_cast_slice_bound

        Note that we have never used the kind argument in CFTimeIndex and it is
        deprecated as of pandas version 1.3.0.  It exists only for compatibility
        reasons.  We can remove it when our minimum version of pandas is 1.3.0.
        

## CFTimeIndex.get_value {lead}
TODO: Add ability to use integer range outside of iloc?
e.g. series[1:5].

## CFTimeIndex.get_value {doc}
Adapted from pandas.tseries.index.DatetimeIndex.get_value

## CFTimeIndex.__contains__ {doc}
Adapted from
        pandas.tseries.base.DatetimeIndexOpsMixin.__contains__

## CFTimeIndex.contains {doc}
Needed for .loc based partial-string indexing

## CFTimeIndex.asi8 {doc}
Convert to integers with units of microseconds since 1970-01-01.

## CFTimeIndex.calendar {doc}
The calendar used by the datetimes in the index.

## CFTimeIndex.freq {doc}
The frequency used by the dates in the index.

## CFTimeIndex._round_via_method {doc}
Round dates using a specified method.

## CFTimeIndex.floor {doc}
Round dates down to fixed frequency.

        Parameters
        ----------
        freq : str
            The frequency level to round the index to.  Must be a fixed
            frequency like 'S' (second) not 'ME' (month end).  See `frequency
            aliases <https://pandas.pydata.org/pandas-docs/stable/user_guide/timeseries.html#offset-aliases>`_
            for a list of possible values.

        Returns
        -------
        CFTimeIndex
        

## CFTimeIndex.ceil {doc}
Round dates up to fixed frequency.

        Parameters
        ----------
        freq : str
            The frequency level to round the index to.  Must be a fixed
            frequency like 'S' (second) not 'ME' (month end).  See `frequency
            aliases <https://pandas.pydata.org/pandas-docs/stable/user_guide/timeseries.html#offset-aliases>`_
            for a list of possible values.

        Returns
        -------
        CFTimeIndex
        

## CFTimeIndex.round {doc}
Round dates to a fixed frequency.

        Parameters
        ----------
        freq : str
            The frequency level to round the index to.  Must be a fixed
            frequency like 'S' (second) not 'ME' (month end).  See `frequency
            aliases <https://pandas.pydata.org/pandas-docs/stable/user_guide/timeseries.html#offset-aliases>`_
            for a list of possible values.

        Returns
        -------
        CFTimeIndex
        

## _parse_array_of_cftime_strings {doc}
Create a numpy array from an array of strings.

    For use in generating dates from strings for use with interp.  Assumes the
    array is either 0-dimensional or 1-dimensional.

    Parameters
    ----------
    strings : array of strings
        Strings to convert to dates
    date_type : cftime.datetime type
        Calendar type to use for dates

    Returns
    -------
    np.array
    

## _contains_datetime_timedeltas {doc}
Check if an input array contains datetime.timedelta objects.

## _cftimeindex_from_i8 {doc}
Construct a CFTimeIndex from an array of integers.

    Parameters
    ----------
    values : np.array
        Integers representing microseconds since 1970-01-01.
    date_type : cftime.datetime
        Type of date for the index.
    name : str
        Name of the index.

    Returns
    -------
    CFTimeIndex
    

## _total_microseconds {doc}
Compute the total number of microseconds of a datetime.timedelta.

    Parameters
    ----------
    delta : datetime.timedelta
        Input timedelta.

    Returns
    -------
    int
    

## _floor_int {doc}
Copied from pandas.

## _ceil_int {doc}
Copied from pandas.

## _round_to_nearest_half_even {doc}
Copied from pandas.
