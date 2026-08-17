---
style: plain
---

## _STANDARD_CALENDARS {lead}
standard calendars recognized by cftime

## _unpack_netcdf_time_units#assign:matches {lead}
CF datetime units follow the format: "UNIT since DATE"
this parses out the unit and date allowing for extraneous
whitespace.

## _decode_cf_datetime_dtype#assign:values {lead}
Verify that at least the first and last date can be decoded
successfully. Otherwise, tracebacks end up swallowed by
Dataset.__repr__ when users try to view their lazily decoded array.

## _decode_datetime_with_pandas#try/except:ValueError/raise:OutOfBoundsDatetime {lead}
ValueError is raised by pd.Timestamp for non-ISO timestamp
strings, in which case we fall back to using cftime

## _decode_datetime_with_pandas#with:warnings.catch_warnings() {lead}
fixes: https://github.com/pydata/pandas/issues/14068
these lines check if the the lowest or the highest value in dates
cause an OutOfBoundsDatetime (Overflow) error

## _decode_datetime_with_pandas#assign:flat_num_dates_ns_int {lead}
Cast input dates to integers of nanoseconds because `pd.to_datetime`
works much faster when dealing with integers
make _NS_PER_TIME_DELTA an array to ensure type upcasting

## decode_cf_datetime {doc}
Given an array of numeric dates in netCDF format, convert it into a
    numpy array of date time objects.

    For standard (Gregorian) calendars, this function uses vectorized
    operations, which makes it much faster than cftime.num2date. In such a
    case, the returned array will be of type np.datetime64.

    Note that time unit in `units` must not be smaller than microseconds and
    not larger than days.

    See also
    --------
    cftime.num2date
    

## decode_cf_timedelta {doc}
Given an array of numeric timedeltas in netCDF format, convert it into a
    numpy timedelta64[ns] array.
    

## infer_calendar_name {doc}
Given an array of datetimes, infer the CF calendar name

## infer_datetime_units {doc}
Given an array of datetimes, returns a CF compatible time-unit string of
    the form "{time_unit} since {date[0]}", where `time_unit` is 'days',
    'hours', 'minutes' or 'seconds' (the first one that can evenly divide all
    unique time deltas in `dates`)
    

## infer_datetime_units#if:unique_timedeltas.dtype == np.dtype("O")/assign:unique_timedeltas {lead}
Convert to np.timedelta64 objects using pandas to work around a
NumPy casting bug: https://github.com/numpy/numpy/issues/11096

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

## cftime_to_nptime#for:i, t in np.ndenumerate(times)/try/assign:dt {lead}
Use pandas.Timestamp in place of datetime.datetime, because
NumPy casts it safely it np.datetime64[ns] for dates outside
1678 to 2262 (this is not currently the case for
datetime.datetime).

## _cleanup_netcdf_time_units#try/except:OutOfBoundsDatetime/pass {lead}
don't worry about reifying the units if they're out of bounds

## _encode_datetime_with_cftime {doc}
Fallback method for encoding dates using cftime.

    This method is more flexible than xarray's parsing using datetime64[ns]
    arrays but also slower because it loops over each element.
    

## _encode_datetime_with_cftime#if:np.issubdtype(dates.dtype, np.datetime64)/assign:dates {lead}
numpy's broken datetime conversion only works for us precision

## encode_cf_datetime {doc}
Given an array of datetime objects, returns the tuple `(num, units,
    calendar)` suitable for a CF compliant time variable.

    Unlike `date2num`, this function can handle datetime64 arrays.

    See also
    --------
    cftime.date2num
    

## encode_cf_datetime#try/if:calendar not in _STANDARD_CALENDARS or dates.dtype.kind == "O"/raise:OutOfBoundsDatetime {lead}
parse with cftime instead

## encode_cf_datetime#try/if:ref_date.tz is not None {lead}
If the ref_date Timestamp is timezone-aware, convert to UTC and
make it timezone-naive (GH 2649).

## encode_cf_datetime#try/assign:num~1 {lead}
Wrap the dates in a DatetimeIndex to do the subtraction to ensure
an OverflowError is raised if the ref_date is too far away from
dates to be encoded (GH 2272).
