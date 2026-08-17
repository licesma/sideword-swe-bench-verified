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
    

## Properties.floor {doc}

        Round timestamps downward to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        floor-ed timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## Properties.ceil {doc}

        Round timestamps upward to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        ceil-ed timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## Properties.round {doc}

        Round timestamps to specified frequency resolution.

        Parameters
        ----------
        freq : str
            a freq string indicating the rounding resolution e.g. "D" for daily resolution

        Returns
        -------
        rounded timestamps : same type as values
            Array-like of datetime fields accessed for each element in values
        

## CombinedDatetimelikeAccessor.__new__#if:not _contains_datetime_like_objects(obj) {lead}
CombinedDatetimelikeAccessor isn't really instatiated. Instead
we need to choose which parent (datetime or timedelta) is
appropriate. Since we're checking the dtypes anyway, we'll just
do all the validation here.
