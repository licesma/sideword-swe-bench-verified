---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## BoxLeastSquares.__init__#if:isinstance(t, TimeDelta) {lead}
If t is a TimeDelta, convert it to a quantity. The units we convert
to don't really matter since the user gets a Quantity back at the end
so can convert to any units they like.

## BoxLeastSquares.t {lead}
We want to expose self.t as being the times the user passed in, but
if the times are absolute, we need to convert them to relative times
internally, so we use self._trel and self._tstart for this.

## BoxLeastSquares.autoperiod {doc}
Determine a suitable grid of periods.

        This method uses a set of heuristics to select a conservative period
        grid that is uniform in frequency. This grid might be too fine for
        some user's needs depending on the precision requirements or the
        sampling of the data. The grid can be made coarser by increasing
        ``frequency_factor``.

        Parameters
        ----------
        duration : float, array-like, or `~astropy.units.Quantity` ['time']
            The set of durations that will be considered.
        minimum_period, maximum_period : float or `~astropy.units.Quantity` ['time'], optional
            The minimum/maximum periods to search. If not provided, these will
            be computed as described in the notes below.
        minimum_n_transit : int, optional
            If ``maximum_period`` is not provided, this is used to compute the
            maximum period to search by asserting that any systems with at
            least ``minimum_n_transits`` will be within the range of searched
            periods. Note that this is not the same as requiring that
            ``minimum_n_transits`` be required for detection. The default
            value is ``3``.
        frequency_factor : float, optional
            A factor to control the frequency spacing as described in the
            notes below. The default value is ``1.0``.

        Returns
        -------
        period : array-like or `~astropy.units.Quantity` ['time']
            The set of periods computed using these heuristics with the same
            units as ``t``.

        Notes
        -----
        The default minimum period is chosen to be twice the maximum duration
        because there won't be much sensitivity to periods shorter than that.

        The default maximum period is computed as

        .. code-block:: python

            maximum_period = (max(t) - min(t)) / minimum_n_transits

        ensuring that any systems with at least ``minimum_n_transits`` are
        within the range of searched periods.

        The frequency spacing is given by

        .. code-block:: python

            df = frequency_factor * min(duration) / (max(t) - min(t))**2

        so the grid can be made finer by decreasing ``frequency_factor`` or
        coarser by increasing ``frequency_factor``.

        

## BoxLeastSquares.autoperiod#assign:df {lead}
Estimate the required frequency spacing
Because of the sparsity of a transit, this must be much finer than
the frequency resolution for a sinusoidal fit. For a sinusoidal fit,
df would be 1/baseline (see LombScargle), but here this should be
scaled proportionally to the duration in units of baseline.

## BoxLeastSquares.autoperiod#if:minimum_period is None {lead}
If a minimum period is not provided, choose one that is twice the
maximum duration because we won't be sensitive to any periods
shorter than that.

## BoxLeastSquares.autoperiod#if:maximum_period is None {lead}
If no maximum period is provided, choose one by requiring that
all signals with at least minimum_n_transit should be detectable.

## BoxLeastSquares.autoperiod#assign:minimum_frequency {lead}
Convert bounds to frequency

## BoxLeastSquares.autoperiod#assign:nf {lead}
Compute the number of frequencies and the frequency grid

## BoxLeastSquares.autopower {doc}
Compute the periodogram at set of heuristically determined periods.

        This method calls :func:`BoxLeastSquares.autoperiod` to determine
        the period grid and then :func:`BoxLeastSquares.power` to compute
        the periodogram. See those methods for documentation of the arguments.

        

## BoxLeastSquares.power {doc}
Compute the periodogram for a set of periods.

        Parameters
        ----------
        period : array-like or `~astropy.units.Quantity` ['time']
            The periods where the power should be computed
        duration : float, array-like, or `~astropy.units.Quantity` ['time']
            The set of durations to test
        objective : {'likelihood', 'snr'}, optional
            The scalar that should be optimized to find the best fit phase,
            duration, and depth. This can be either ``'likelihood'`` (default)
            to optimize the log-likelihood of the model, or ``'snr'`` to
            optimize the signal-to-noise with which the transit depth is
            measured.
        method : {'fast', 'slow'}, optional
            The computational method used to compute the periodogram. This is
            mainly included for the purposes of testing and most users will
            want to use the optimized ``'fast'`` method (default) that is
            implemented in Cython.  ``'slow'`` is a brute-force method that is
            used to test the results of the ``'fast'`` method.
        oversample : int, optional
            The number of bins per duration that should be used. This sets the
            time resolution of the phase fit with larger values of
            ``oversample`` yielding a finer grid and higher computational cost.

        Returns
        -------
        results : BoxLeastSquaresResults
            The periodogram results as a :class:`BoxLeastSquaresResults`
            object.

        Raises
        ------
        ValueError
            If ``oversample`` is not an integer greater than 0 or if
            ``objective`` or ``method`` are not valid.

        

## BoxLeastSquares.power#try {lead}
Check for absurdities in the ``oversample`` choice

## BoxLeastSquares.power#if:objective is None {lead}
Select the periodogram objective

## BoxLeastSquares.power#if:method is None {lead}
Select the computational method

## BoxLeastSquares.power#assign:t {lead}
Format and check the input arrays

## BoxLeastSquares.power#assign:period_fmt {lead}
Make sure that the period and duration arrays are C-order

## BoxLeastSquares.power#if:method == "fast" {lead}
Select the correct implementation for the chosen method

## BoxLeastSquares.power#assign:results {lead}
Run the implementation

## BoxLeastSquares._as_relative_time {doc}

        Convert the provided times (if absolute) to relative times using the
        current _tstart value. If the times provided are relative, they are
        returned without conversion (though we still do some checks).
        

## BoxLeastSquares._as_absolute_time_if_needed {doc}

        Convert the provided times to absolute times using the current _tstart
        value, if needed.
        

## BoxLeastSquares._as_absolute_time_if_needed#if:self._tstart is not None/assign:reset {lead}
Some time formats/scales can't represent dates/times too far
off from the present, so we need to mask values offset by
more than 100,000 yr (the periodogram algorithm can return
transit times of e.g 1e300 for some periods).

## BoxLeastSquares.model {doc}
Compute the transit model at the given period, duration, and phase.

        Parameters
        ----------
        t_model : array-like, `~astropy.units.Quantity`, or `~astropy.time.Time`
            Times at which to compute the model.
        period : float or `~astropy.units.Quantity` ['time']
            The period of the transits.
        duration : float or `~astropy.units.Quantity` ['time']
            The duration of the transit.
        transit_time : float or `~astropy.units.Quantity` or `~astropy.time.Time`
            The mid-transit time of a reference transit.

        Returns
        -------
        y_model : array-like or `~astropy.units.Quantity`
            The model evaluated at the times ``t_model`` with units of ``y``.

        

## BoxLeastSquares.model#assign:hp {lead}
Compute the depth

## BoxLeastSquares.model#assign:y_model {lead}
Evaluate the model

## BoxLeastSquares.compute_stats {doc}
Compute descriptive statistics for a given transit model.

        These statistics are commonly used for vetting of transit candidates.

        Parameters
        ----------
        period : float or `~astropy.units.Quantity` ['time']
            The period of the transits.
        duration : float or `~astropy.units.Quantity` ['time']
            The duration of the transit.
        transit_time : float or `~astropy.units.Quantity` or `~astropy.time.Time`
            The mid-transit time of a reference transit.

        Returns
        -------
        stats : dict
            A dictionary containing several descriptive statistics:

            - ``depth``: The depth and uncertainty (as a tuple with two
                values) on the depth for the fiducial model.
            - ``depth_odd``: The depth and uncertainty on the depth for a
                model where the period is twice the fiducial period.
            - ``depth_even``: The depth and uncertainty on the depth for a
                model where the period is twice the fiducial period and the
                phase is offset by one orbital period.
            - ``depth_half``: The depth and uncertainty for a model with a
                period of half the fiducial period.
            - ``depth_phased``: The depth and uncertainty for a model with the
                fiducial period and the phase offset by half a period.
            - ``harmonic_amplitude``: The amplitude of the best fit sinusoidal
                model.
            - ``harmonic_delta_log_likelihood``: The difference in log
                likelihood between a sinusoidal model and the transit model.
                If ``harmonic_delta_log_likelihood`` is greater than zero, the
                sinusoidal model is preferred.
            - ``transit_times``: The mid-transit time for each transit in the
                baseline.
            - ``per_transit_count``: An array with a count of the number of
                data points in each unique transit included in the baseline.
            - ``per_transit_log_likelihood``: An array with the value of the
                log likelihood for each unique transit included in the
                baseline.

        

## BoxLeastSquares.compute_stats._compute_depth {lead}
This a helper function that will compute the depth for several
different hypothesized transit models with different parameters

## BoxLeastSquares.compute_stats#assign:hp {lead}
Compute the depth of the fiducial model and the two models at twice
the period

## BoxLeastSquares.compute_stats#assign:m_phase {lead}
Compute the depth of the model at a phase of 0.5*period

## BoxLeastSquares.compute_stats#assign:m_half {lead}
Compute the depth of a model with a period of 0.5*period

## BoxLeastSquares.compute_stats#assign:transit_id~1 {lead}
Compute the number of points in each transit

## BoxLeastSquares.compute_stats#assign:ll {lead}
Compute the per-transit log likelihood

## BoxLeastSquares.compute_stats#assign:A {lead}
Compute the log likelihood of a sine model

## BoxLeastSquares.compute_stats#assign:y_unit {lead}
Format the results

## BoxLeastSquares.transit_mask {doc}
Compute which data points are in transit for a given parameter set.

        Parameters
        ----------
        t : array-like or `~astropy.units.Quantity` ['time']
            Times where the mask should be evaluated.
        period : float or `~astropy.units.Quantity` ['time']
            The period of the transits.
        duration : float or `~astropy.units.Quantity` ['time']
            The duration of the transit.
        transit_time : float or `~astropy.units.Quantity` or `~astropy.time.Time`
            The mid-transit time of a reference transit.

        Returns
        -------
        transit_mask : array-like
            A boolean array where ``True`` indicates and in transit point and
            ``False`` indicates and out-of-transit point.

        

## BoxLeastSquares._validate_inputs {doc}
Private method used to check the consistency of the inputs.

        Parameters
        ----------
        t : array-like, `~astropy.units.Quantity`, `~astropy.time.Time`, or `~astropy.time.TimeDelta`
            Sequence of observation times.
        y : array-like or `~astropy.units.Quantity`
            Sequence of observations associated with times t.
        dy : float, array-like, or `~astropy.units.Quantity`
            Error or sequence of observational errors associated with times t.

        Returns
        -------
        t, y, dy : array-like, `~astropy.units.Quantity`, or `~astropy.time.Time`
            The inputs with consistent shapes and units.

        Raises
        ------
        ValueError
            If the dimensions are incompatible or if the units of dy cannot be
            converted to the units of y.

        

## BoxLeastSquares._validate_inputs#if:dy is None {lead}
Validate shapes of inputs

## BoxLeastSquares._validate_inputs#if:dy is not None {lead}
validate units of inputs if any is a Quantity

## BoxLeastSquares._validate_duration {doc}
Private method used to check a set of test durations.

        Parameters
        ----------
        duration : float, array-like, or `~astropy.units.Quantity`
            The set of durations that will be considered.

        Returns
        -------
        duration : array-like or `~astropy.units.Quantity`
            The input reformatted with the correct shape and units.

        Raises
        ------
        ValueError
            If the units of duration cannot be converted to the units of t.

        

## BoxLeastSquares._validate_period_and_duration {doc}
Private method used to check a set of periods and durations.

        Parameters
        ----------
        period : float, array-like, or `~astropy.units.Quantity` ['time']
            The set of test periods.
        duration : float, array-like, or `~astropy.units.Quantity` ['time']
            The set of durations that will be considered.

        Returns
        -------
        period, duration : array-like or `~astropy.units.Quantity` ['time']
            The inputs reformatted with the correct shapes and units.

        Raises
        ------
        ValueError
            If the units of period or duration cannot be converted to the
            units of t.

        

## BoxLeastSquares._format_results {doc}
A private method used to wrap and add units to the periodogram.

        Parameters
        ----------
        t_ref : float
            The minimum time in the time series (a reference time).
        objective : str
            The name of the objective used in the optimization.
        period : array-like or `~astropy.units.Quantity` ['time']
            The set of trial periods.
        results : tuple
            The output of one of the periodogram implementations.

        

## BoxLeastSquaresResults {doc}
The results of a BoxLeastSquares search.

    Attributes
    ----------
    objective : str
        The scalar used to optimize to find the best fit phase, duration, and
        depth. See :func:`BoxLeastSquares.power` for more information.
    period : array-like or `~astropy.units.Quantity` ['time']
        The set of test periods.
    power : array-like or `~astropy.units.Quantity`
        The periodogram evaluated at the periods in ``period``. If
        ``objective`` is:

        * ``'likelihood'``: the values of ``power`` are the
          log likelihood maximized over phase, depth, and duration, or
        * ``'snr'``: the values of ``power`` are the signal-to-noise with
          which the depth is measured maximized over phase, depth, and
          duration.

    depth : array-like or `~astropy.units.Quantity`
        The estimated depth of the maximum power model at each period.
    depth_err : array-like or `~astropy.units.Quantity`
        The 1-sigma uncertainty on ``depth``.
    duration : array-like or `~astropy.units.Quantity` ['time']
        The maximum power duration at each period.
    transit_time : array-like, `~astropy.units.Quantity`, or `~astropy.time.Time`
        The maximum power phase of the transit in units of time. This
        indicates the mid-transit time and it will always be in the range
        (0, period).
    depth_snr : array-like or `~astropy.units.Quantity`
        The signal-to-noise with which the depth is measured at maximum power.
    log_likelihood : array-like or `~astropy.units.Quantity`
        The log likelihood of the maximum power model.

    
