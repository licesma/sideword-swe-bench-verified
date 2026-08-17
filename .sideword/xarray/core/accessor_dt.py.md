---
style: numpy
---

## _season_from_months {doc}
Compute season (DJF, MAM, JJA, SON) from month ordinal

## _season_from_months#assign:seasons {lead}
TODO: Move "season" accessor upstream into pandas

## _access_through_cftimeindex {doc}
Coerce an array of datetime-like values to a CFTimeIndex
    and access requested datetime component
    

## _access_through_series {doc}
Coerce an array of datetime-like values to a pandas Series and
    access requested datetime component
    

## _access_through_series#if:name == "season"/elif:name == "isocalendar"/assign:field_values {lead}
isocalendar returns iso- year, week, and weekday -> reshape

## _get_date_field {doc}
Indirectly access pandas' libts.get_date_field by wrapping data
    as a Series and calling through `.dt` attribute.

    Parameters
    ----------
    values : np.ndarray or dask.array-like
        Array-like container of datetime-like values
    name : str
        Name of datetime field to access
    dtype : dtype-like
        dtype for output date field values

    Returns
    -------
    datetime_fields : same type as values
        Array-like of datetime fields accessed for each element in values

    

## _get_date_field#if:is_duck_dask_array(values)/if:name == "isocalendar" {lead}
isocalendar adds adds an axis

## _round_through_series_or_index {doc}
Coerce an array of datetime-like values to a pandas Series or xarray
    CFTimeIndex and apply requested rounding
    

## _round_field {doc}
Indirectly access rounding functions by wrapping data
    as a Series or CFTimeIndex

    Parameters
    ----------
    values : np.ndarray or dask.array-like
        Array-like container of datetime-like values
    name : {"ceil", "floor", "round"}
        Name of rounding function
    freq : str
        a freq string indicating the rounding resolution

    Returns
    -------
    rounded timestamps : same type as values
        Array-like of datetime fields accessed for each element in values

    

## _strftime_through_cftimeindex {doc}
Coerce an array of cftime-like values to a CFTimeIndex
    and access requested datetime component
    

## _strftime_through_series {doc}
Coerce an array of datetime-like values to a pandas Series and
    apply string formatting
    

## TimeAccessor.floor {doc}

        Round timestamps downward to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        floor-ed timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## TimeAccessor.ceil {doc}

        Round timestamps upward to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        ceil-ed timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## TimeAccessor.round {doc}

        Round timestamps to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        rounded timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## DatetimeAccessor.isocalendar {doc}
Dataset containing ISO year, week number, and weekday.

        Notes
        -----
        The iso year and weekday differ from the nominal year and weekday.
        

## DatetimeAccessor.year {doc}
The year of the datetime

## DatetimeAccessor.month {doc}
The month as January=1, December=12

## DatetimeAccessor.day {doc}
The days of the datetime

## DatetimeAccessor.hour {doc}
The hours of the datetime

## DatetimeAccessor.minute {doc}
The minutes of the datetime

## DatetimeAccessor.second {doc}
The seconds of the datetime

## DatetimeAccessor.microsecond {doc}
The microseconds of the datetime

## DatetimeAccessor.nanosecond {doc}
The nanoseconds of the datetime

## DatetimeAccessor.weekofyear {doc}
The week ordinal of the year

## DatetimeAccessor.dayofweek {doc}
The day of the week with Monday=0, Sunday=6

## DatetimeAccessor.weekday_name {doc}
The name of day in a week

## DatetimeAccessor.dayofyear {doc}
The ordinal day of the year

## DatetimeAccessor.quarter {doc}
The quarter of the date

## DatetimeAccessor.days_in_month {doc}
The number of days in the month

## DatetimeAccessor.season {doc}
Season of the year

## DatetimeAccessor.time {doc}
Timestamps corresponding to datetimes

## DatetimeAccessor.date {doc}
Date corresponding to datetimes

## DatetimeAccessor.is_month_start {doc}
Indicate whether the date is the first day of the month

## DatetimeAccessor.is_month_end {doc}
Indicate whether the date is the last day of the month

## DatetimeAccessor.is_quarter_start {doc}
Indicate whether the date is the first day of a quarter

## DatetimeAccessor.is_quarter_end {doc}
Indicate whether the date is the last day of a quarter

## DatetimeAccessor.is_year_start {doc}
Indicate whether the date is the first day of a year

## DatetimeAccessor.is_year_end {doc}
Indicate whether the date is the last day of the year

## DatetimeAccessor.is_leap_year {doc}
Indicate if the date belongs to a leap year

## DatetimeAccessor.calendar {doc}
The name of the calendar of the dates.

        Only relevant for arrays of :py:class:`cftime.datetime` objects,
        returns "proleptic_gregorian" for arrays of :py:class:`numpy.datetime64` values.
        

## TimedeltaAccessor.days {doc}
Number of days for each element

## TimedeltaAccessor.seconds {doc}
Number of seconds (>= 0 and less than 1 day) for each element

## TimedeltaAccessor.microseconds {doc}
Number of microseconds (>= 0 and less than 1 second) for each element

## TimedeltaAccessor.nanoseconds {doc}
Number of nanoseconds (>= 0 and less than 1 microsecond) for each element

## CombinedDatetimelikeAccessor.__new__#if:not _contains_datetime_like_objects(obj) {lead}
CombinedDatetimelikeAccessor isn't really instatiated. Instead
we need to choose which parent (datetime or timedelta) is
appropriate. Since we're checking the dtypes anyway, we'll just
do all the validation here.
