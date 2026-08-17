---
style: plain
---

## _STANDARD_CALENDARS {lead}
standard calendars recognized by cftime

## _is_numpy_compatible_time_range#assign:times {lead}
times array contains cftime objects

## _ensure_padded_year#param:ref_date {post}
Reference dates without a padded year (e.g. since 1-1-1 or since 2-3-4)
are ambiguous (is it YMD or DMY?). This can lead to some very odd
behaviour e.g. pandas (via dateutil) passes '1-1-1 00:00:0.0' as
'2001-01-01 00:00:00' (because it assumes a) DMY and b) that year 1 is
shorthand for 2001 (like 02 would be shorthand for year 2002)).

## _ensure_padded_year#assign:matches_year {lead}
Here we ensure that there is always a four-digit year, with the
assumption being that year comes first if we get something ambiguous.

## _ensure_padded_year#if:matches_year/return {lead}
all good, return

## _ensure_padded_year#assign:matches_start_digits {lead}
No four-digit strings, assume the first digits are the year and pad
appropriately

## _unpack_netcdf_time_units#assign:matches {lead}
CF datetime units follow the format: "UNIT since DATE"
this parses out the unit and date allowing for extraneous
whitespace. It also ensures that the year is padded with zeros
so it will be correctly understood by pandas (via dateutil).

## _decode_cf_datetime_dtype#assign:values {lead}
Verify that at least the first and last date can be decoded
successfully. Otherwise, tracebacks end up swallowed by
Dataset.__repr__ when users try to view their lazily decoded array.

## _decode_datetime_with_pandas#try/except:ValueError/raise:OutOfBoundsDatetime {lead}
ValueError is raised by pd.Timestamp for non-ISO timestamp
strings, in which case we fall back to using cftime

## _decode_datetime_with_pandas#with:warnings.catch_warnings()/if:flat_num_dates.size > 0/expr:pd.to_timedelta(flat_num_dates.min(), delta) + ref_date {lead}
avoid size 0 datetimes GH1329

## _decode_datetime_with_pandas#if:flat_num_dates.dtype.kind in "iu" {lead}
To avoid integer overflow when converting to nanosecond units for integer
dtypes smaller than np.int64 cast all integer and unsigned integer dtype
arrays to np.int64 (GH 2002, GH 6589).  Note this is safe even in the case
of np.uint64 values, because any np.uint64 value that would lead to
overflow when converting to np.int64 would not be representable with a
timedelta64 value, and therefore would raise an error in the lines above.

## _decode_datetime_with_pandas#assign:flat_num_dates_ns_int {lead}
Cast input ordinals to integers of nanoseconds because pd.to_timedelta
works much faster when dealing with integers (GH 1399).

## _decode_datetime_with_pandas#return {lead}
Use pd.to_timedelta to safely cast integer values to timedeltas,
and add those to a Timestamp to safely produce a DatetimeIndex.  This
ensures that we do not encounter integer overflow at any point in the
process without raising OutOfBoundsDatetime.

## decode_cf_datetime {doc}
Given an array of numeric dates in netCDF format, convert it into a
    numpy array of date time objects.

    For standard (Gregorian) calendars, this function uses vectorized
    operations, which makes it much faster than cftime.num2date. In such a
    case, the returned array will be of type np.datetime64.

    Note that time unit in `units` must not be smaller than microseconds and
    not larger than days.

    See Also
    --------
    cftime.num2date
    

## decode_cf_timedelta {doc}
Given an array of numeric timedeltas in netCDF format, convert it into a
    numpy timedelta64[ns] array.
    

## _infer_time_units_from_diff#if:unique_timedeltas.dtype == np.dtype("O")/else/assign:timedeltas {lead}
Note that the modulus operator was only implemented for np.timedelta64
arrays as of NumPy version 1.16.0.  Once our minimum version of NumPy
supported is greater than or equal to this we will no longer need to cast
unique_timedeltas to a TimedeltaIndex.  In the meantime, however, the
modulus operator works for TimedeltaIndex objects.

## infer_calendar_name {doc}
Given an array of datetimes, infer the CF calendar name

## infer_calendar_name#if:is_np_datetime_like(dates.dtype)/elif:dates.dtype == np.dtype("O") and dates.size > 0/if:cftime is not None {lead}
Logic copied from core.common.contains_cftime_datetimes.

## infer_calendar_name#raise:ValueError {lead}
Error raise if dtype is neither datetime or "O", if cftime is not importable, and if element of 'O' dtype is not cftime.

## infer_datetime_units {doc}
Given an array of datetimes, returns a CF compatible time-unit string of
    the form "{time_unit} since {date[0]}", where `time_unit` is 'days',
    'hours', 'minutes' or 'seconds' (the first one that can evenly divide all
    unique time deltas in `dates`)
    

## format_cftime_datetime {doc}
Converts a cftime.datetime object to a string with the format:
    YYYY-MM-DD HH:MM:SS.UUUUUU
    

## infer_timedelta_units {doc}
Given an array of timedeltas, returns a CF compatible time-unit from
    {'days', 'hours', 'minutes' 'seconds'} (the first one that can evenly
    divide all unique time deltas in `deltas`)
    

## cftime_to_nptime {doc}
Given an array of cftime.datetime objects, return an array of
    numpy.datetime64 objects of the same size

    If raise_on_invalid is True (default), invalid dates trigger a ValueError.
    Otherwise, the invalid element is replaced by np.NaT.

## cftime_to_nptime#for:i, t in np.ndenumerate(times)/try/assign:dt {lead}
Use pandas.Timestamp in place of datetime.datetime, because
NumPy casts it safely it np.datetime64[ns] for dates outside
1678 to 2262 (this is not currently the case for
datetime.datetime).

## convert_times {doc}
Given an array of datetimes, return the same dates in another cftime or numpy date type.

    Useful to convert between calendars in numpy and cftime or between cftime calendars.

    If raise_on_valid is True (default), invalid dates trigger a ValueError.
    Otherwise, the invalid element is replaced by np.NaN for cftime types and np.NaT for np.datetime64.
    

## convert_times#if:is_np_datetime_like(times.dtype)/assign:times {lead}
Convert datetime64 objects to Timestamps since those have year, month, day, etc. attributes

## convert_time_or_go_back {doc}
Convert a single date to a new date_type (cftime.datetime or pd.Timestamp).

    If the new date is invalid, it goes back a day and tries again. If it is still
    invalid, goes back a second day.

    This is meant to convert end-of-month dates into a new calendar.
    

## convert_time_or_go_back#try/except:ValueError/try {lead}
Day is invalid, happens at the end of months, try again the day before

## convert_time_or_go_back#try/except:ValueError/try/except:ValueError/return {lead}
Still invalid, happens for 360_day to non-leap february. Try again 2 days before date.

## _should_cftime_be_used {doc}
Return whether conversion of the source to the target calendar should
    result in a cftime-backed array.

    Source is a 1D datetime array, target_cal a string (calendar name) and
    use_cftime is a boolean or None. If use_cftime is None, this returns True
    if the source's range and target calendar are convertible to np.datetime64 objects.
    

## _should_cftime_be_used#if:use_cftime is not True {lead}
Arguments Checks for target

## _should_cftime_be_used#if:use_cftime is not True/if:_is_standard_calendar(target_calendar)/if:_is_numpy_compatible_time_range(source)/assign:use_cftime {lead}
Conversion is possible with pandas, force False if it was None

## _cleanup_netcdf_time_units#try/except:(OutOfBoundsDatetime, ValueError)/pass {lead}
don't worry about reifying the units if they're out of bounds or
formatted badly

## _encode_datetime_with_cftime {doc}
Fallback method for encoding dates using cftime.

    This method is more flexible than xarray's parsing using datetime64[ns]
    arrays but also slower because it loops over each element.
    

## _encode_datetime_with_cftime#if:np.issubdtype(dates.dtype, np.datetime64)/assign:dates {lead}
numpy's broken datetime conversion only works for us precision

## _encode_datetime_with_cftime.encode_datetime#try {lead}
Since netCDF files do not support storing float128 values, we ensure
that float64 values are used by setting longdouble=False in num2date.
This try except logic can be removed when xarray's minimum version of
cftime is at least 1.6.2.

## encode_cf_datetime {doc}
Given an array of datetime objects, returns the tuple `(num, units,
    calendar)` suitable for a CF compliant time variable.

    Unlike `date2num`, this function can handle datetime64 arrays.

    See Also
    --------
    cftime.date2num
    

## encode_cf_datetime#try/if:not _is_standard_calendar(calendar) or dates.dtype.kind == "O"/raise:OutOfBoundsDatetime {lead}
parse with cftime instead

## encode_cf_datetime#try/if:ref_date.tz is not None {lead}
If the ref_date Timestamp is timezone-aware, convert to UTC and
make it timezone-naive (GH 2649).

## encode_cf_datetime#try/assign:dates_as_index {lead}
Wrap the dates in a DatetimeIndex to do the subtraction to ensure
an OverflowError is raised if the ref_date is too far away from
dates to be encoded (GH 2272).

## encode_cf_datetime#try/if:np.all(time_deltas % time_delta == np.timedelta64(0, "ns")) {lead}
Use floor division if time_delta evenly divides all differences
to preserve integer dtype if possible (GH 4045).
