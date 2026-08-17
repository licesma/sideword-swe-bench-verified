---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## BinnedTimeSeries {doc}

    A class to represent binned time series data in tabular form.

    `~astropy.timeseries.BinnedTimeSeries` provides a class for
    representing time series as a collection of values of different
    quantities measured in time bins (for time series with values
    sampled at specific times, see the `~astropy.timeseries.TimeSeries`
    class). `~astropy.timeseries.BinnedTimeSeries` is a sub-class of
    `~astropy.table.QTable` and thus provides all the standard table
    maniplation methods available to tables, but it also provides
    additional conveniences for dealing with time series, such as a
    flexible initializer for setting up the times, and attributes to
    access the start/center/end time of bins.

    See also: https://docs.astropy.org/en/stable/timeseries/

    Parameters
    ----------
    data : numpy ndarray, dict, list, table-like object, optional
        Data to initialize time series. This does not need to contain the
        times, which can be provided separately, but if it does contain the
        times they should be in columns called ``'time_bin_start'`` and
        ``'time_bin_size'`` to be automatically recognized.
    time_bin_start : `~astropy.time.Time` or iterable
        The times of the start of each bin - this can be either given
        directly as a `~astropy.time.Time` array or as any iterable that
        initializes the `~astropy.time.Time` class. If this is given, then
        the remaining time-related arguments should not be used. This can also
        be a scalar value if ``time_bin_size`` is provided.
    time_bin_end : `~astropy.time.Time` or iterable
        The times of the end of each bin - this can be either given directly
        as a `~astropy.time.Time` array or as any value or iterable that
        initializes the `~astropy.time.Time` class. If this is given, then the
        remaining time-related arguments should not be used. This can only be
        given if ``time_bin_start`` is an array of values. If ``time_bin_end``
        is a scalar, time bins are assumed to be contiguous, such that the end
        of each bin is the start of the next one, and ``time_bin_end`` gives
        the end time for the last bin. If ``time_bin_end`` is an array, the
        time bins do not need to be contiguous. If this argument is provided,
        ``time_bin_size`` should not be provided.
    time_bin_size : `~astropy.time.TimeDelta` or `~astropy.units.Quantity`
        The size of the time bins, either as a scalar value (in which case all
        time bins will be assumed to have the same duration) or as an array of
        values (in which case each time bin can have a different duration).
        If this argument is provided, ``time_bin_end`` should not be provided.
    n_bins : int
        The number of time bins for the series. This is only used if both
        ``time_bin_start`` and ``time_bin_size`` are provided and are scalar
        values.
    **kwargs : dict, optional
        Additional keyword arguments are passed to `~astropy.table.QTable`.
    

## BinnedTimeSeries.__init__#if:data is None and time_bin_start is None and time_bin_end is None and time_bin_size is None and n_bins is None {lead}
For some operations, an empty time series needs to be created, then
columns added one by one. We should check that when columns are added
manually, time is added first and is of the right type.

## BinnedTimeSeries.__init__#if:'time_bin_start' in self.colnames {lead}
First if time_bin_start and time_bin_end have been given in the table data, we
should extract them and treat them as if they had been passed as
keyword arguments.

## BinnedTimeSeries.__init__#if:time_bin_start.isscalar/if:time_bin_size is None {lead}
We interpret this as meaning that this is the start of the
first bin and that the bins are contiguous. In this case,
we require time_bin_size to be specified.

## BinnedTimeSeries.__init__#if:time_bin_start.isscalar/assign:time_delta~2 {lead}
Now shift the array so that the first entry is 0

## BinnedTimeSeries.__init__#if:time_bin_start.isscalar/assign:time_bin_start {lead}
Make time_bin_start into an array

## BinnedTimeSeries.time_bin_start {doc}

        The start times of all the time bins.
        

## BinnedTimeSeries.time_bin_center {doc}

        The center times of all the time bins.
        

## BinnedTimeSeries.time_bin_end {doc}

        The end times of all the time bins.
        

## BinnedTimeSeries.time_bin_size {doc}

        The sizes of all the time bins.
        

## BinnedTimeSeries.read#try/return {lead}
First we try the readers defined for the BinnedTimeSeries class

## BinnedTimeSeries.read#try/except:TypeError/if:time_bin_start_column is None {lead}
Otherwise we fall back to the default Table readers
