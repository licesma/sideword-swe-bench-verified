---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## bls_slow {doc}
Compute the periodogram using a brute force reference method.

    t : array-like
        Sequence of observation times.
    y : array-like
        Sequence of observations associated with times t.
    ivar : array-like
        The inverse variance of ``y``.
    period : array-like
        The trial periods where the periodogram should be computed.
    duration : array-like
        The durations that should be tested.
    oversample :
        The resolution of the phase grid in units of durations.
    use_likeliood : bool
        If true, maximize the log likelihood over phase, duration, and depth.

    Returns
    -------
    power : array-like
        The periodogram evaluated at the periods in ``period``.
    depth : array-like
        The estimated depth of the maximum power model at each period.
    depth_err : array-like
        The 1-sigma uncertainty on ``depth``.
    duration : array-like
        The maximum power duration at each period.
    transit_time : array-like
        The maximum power phase of the transit in units of time. This
        indicates the mid-transit time and it will always be in the range
        (0, period).
    depth_snr : array-like
        The signal-to-noise with which the depth is measured at maximum power.
    log_likelihood : array-like
        The log likelihood of the maximum power model.

    

## bls_fast {doc}
Compute the periodogram using an optimized Cython implementation.

    t : array-like
        Sequence of observation times.
    y : array-like
        Sequence of observations associated with times t.
    ivar : array-like
        The inverse variance of ``y``.
    period : array-like
        The trial periods where the periodogram should be computed.
    duration : array-like
        The durations that should be tested.
    oversample :
        The resolution of the phase grid in units of durations.
    use_likeliood : bool
        If true, maximize the log likelihood over phase, duration, and depth.

    Returns
    -------
    power : array-like
        The periodogram evaluated at the periods in ``period``.
    depth : array-like
        The estimated depth of the maximum power model at each period.
    depth_err : array-like
        The 1-sigma uncertainty on ``depth``.
    duration : array-like
        The maximum power duration at each period.
    transit_time : array-like
        The maximum power phase of the transit in units of time. This
        indicates the mid-transit time and it will always be in the range
        (0, period).
    depth_snr : array-like
        The signal-to-noise with which the depth is measured at maximum power.
    log_likelihood : array-like
        The log likelihood of the maximum power model.

    

## _bls_slow_one {doc}
A private function to compute the brute force periodogram result.

## _bls_slow_one#for:dur in duration/assign:d_phase {lead}
Compute the phase grid (this is set by the duration and oversample).

## _bls_slow_one#for:dur in duration/for:t0 in phase/assign:m_in {lead}
Figure out which data points are in and out of transit.

## _bls_slow_one#for:dur in duration/for:t0 in phase/assign:ivar_in {lead}
Compute the estimates of the in and out-of-transit flux.

## _bls_slow_one#for:dur in duration/for:t0 in phase/assign:depth {lead}
Use this to compute the best fit depth and uncertainty.

## _bls_slow_one#for:dur in duration/for:t0 in phase/assign:loglike~1 {lead}
Compute the log likelihood of this model.

## _bls_slow_one#for:dur in duration/for:t0 in phase/if:use_likelihood {lead}
Choose which objective should be used for the optimization.

## _bls_slow_one#for:dur in duration/for:t0 in phase/if:depth > 0 and objective > best[0] {lead}
If this model is better than any before, keep it.
