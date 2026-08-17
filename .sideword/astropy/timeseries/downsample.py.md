---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## reduceat {doc}

    Manual reduceat functionality for cases where Numpy functions don't have a reduceat.
    It will check if the input function has a reduceat and call that if it does.
    

## aggregate_downsample {doc}

    Downsample a time series by binning values into bins with a fixed size or
    custom sizes, using a single function to combine the values in the bin.

    Parameters
    ----------
    time_series : :class:`~astropy.timeseries.TimeSeries`
        The time series to downsample.
    time_bin_size : `~astropy.units.Quantity` or `~astropy.time.TimeDelta` ['time'], optional
        The time interval for the binned time series - this is either a scalar
        value (in which case all time bins will be assumed to have the same
        duration) or as an array of values (in which case each time bin can
        have a different duration). If this argument is provided,
        ``time_bin_end`` should not be provided.
    time_bin_start : `~astropy.time.Time` or iterable, optional
        The start time for the binned time series - this can be either given
        directly as a `~astropy.time.Time` array or as any iterable that
        initializes the `~astropy.time.Time` class. This can also be a scalar
        value if ``time_bin_size`` or ``time_bin_end`` is provided.
        Defaults to the first time in the sampled time series.
    time_bin_end : `~astropy.time.Time` or iterable, optional
        The times of the end of each bin - this can be either given directly as
        a `~astropy.time.Time` array or as any iterable that initializes the
        `~astropy.time.Time` class. This can only be given if ``time_bin_start``
        is provided or its default is used. If ``time_bin_end`` is scalar and
        ``time_bin_start`` is an array, time bins are assumed to be contiguous;
        the end of each bin is the start of the next one, and ``time_bin_end`` gives
        the end time for the last bin.  If ``time_bin_end`` is an array and
        ``time_bin_start`` is scalar, bins will be contiguous. If both ``time_bin_end``
        and ``time_bin_start`` are arrays, bins do not need to be contiguous.
        If this argument is provided, ``time_bin_size`` should not be provided.
    n_bins : int, optional
        The number of bins to use. Defaults to the number needed to fit all
        the original points. If both ``time_bin_start`` and ``time_bin_size``
        are provided and are scalar values, this determines the total bins
        within that interval. If ``time_bin_start`` is an iterable, this
        parameter will be ignored.
    aggregate_func : callable, optional
        The function to use for combining points in the same bin. Defaults
        to np.nanmean.

    Returns
    -------
    binned_time_series : :class:`~astropy.timeseries.BinnedTimeSeries`
        The downsampled time series.
    

## aggregate_downsample#assign:ts_sorted {lead}
Use the table sorted by time

## aggregate_downsample#if:time_bin_start is None {lead}
If start time is not provided, it is assumed to be the start of the timeseries

## aggregate_downsample#if:time_bin_start.isscalar~1 {lead}
Total duration of the timeseries is needed for determining either
`time_bin_size` or `nbins` in the case of scalar `time_bin_start`

## aggregate_downsample#if:time_bin_size is None and time_bin_end is None/if:time_bin_start.isscalar/if:n_bins is None/else/assign:time_bin_size {lead}
`nbins` defaults to the number needed to fit all points

## aggregate_downsample#if:time_bin_start.isscalar~2/if:time_bin_size is not None/if:time_bin_size.isscalar/if:n_bins is None {lead}
Determine the number of bins

## aggregate_downsample#if:time_bin_start.isscalar~2/if:time_bin_size is not None/elif:time_bin_end is not None/if:not time_bin_end.isscalar/assign:scalar_start_time {lead}
Convert start time to an array and populate using `time_bin_end`

## aggregate_downsample#if:time_bin_end is not None {lead}
Check for overlapping bins, and warn if they are present

## aggregate_downsample#assign:bin_start {lead}
Start and end times of the binned timeseries

## aggregate_downsample#if:n_bins is None or not time_bin_start.isscalar {lead}
Set `n_bins` to match the length of `time_bin_start` if
`n_bins` is unspecified or if `time_bin_start` is an iterable

## aggregate_downsample#assign:keep {lead}
Find the subset of the table that is inside the union of all bins

## aggregate_downsample#for:ind in range(n_bins-1) {lead}
Find out indices to be removed because of uncontiguous bins

## aggregate_downsample#assign:indices {lead}
Figure out which bin each row falls in by sorting with respect
to the bin end times

## aggregate_downsample#if:len(indices) and np.all(bin_start[1:] >= bin_end[:-1]) {lead}
For time == bin_start[i+1] == bin_end[i], let bin_start takes precedence

## aggregate_downsample#if:len(indices) {lead}
Determine rows where values are defined

## aggregate_downsample#assign:unique_indices {lead}
Find unique indices to determine which rows in the final time series
will not be empty.

## aggregate_downsample#for:colname in subset.colnames {lead}
Add back columns

## aggregate_downsample#for:colname in subset.colnames/if:not isinstance(values, (np.ndarray, u.Quantity)) {lead}
FIXME: figure out how to avoid the following, if possible
