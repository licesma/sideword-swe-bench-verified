---
style: numpy
---

## lombscargle_fast {doc}
Fast Lomb-Scargle Periodogram

    This implements the Press & Rybicki method [1]_ for fast O[N log(N)]
    Lomb-Scargle periodograms.

    Parameters
    ----------
    t, y, dy : array_like  (NOT astropy.Quantities)
        times, values, and errors of the data points. These should be
        broadcastable to the same shape.
    f0, df, Nf : (float, float, int)
        parameters describing the frequency grid, f = f0 + df * arange(Nf).
    center_data : bool (default=True)
        Specify whether to subtract the mean of the data before the fit
    fit_mean : bool (default=True)
        If True, then compute the floating-mean periodogram; i.e. let the mean
        vary with the fit.
    normalization : string (optional, default='standard')
        Normalization to use for the periodogram.
        Options are 'standard', 'model', 'log', or 'psd'.
    use_fft : bool (default=True)
        If True, then use the Press & Rybicki O[NlogN] algorithm to compute
        the result. Otherwise, use a slower O[N^2] algorithm
    trig_sum_kwds : dict or None (optional)
        extra keyword arguments to pass to the ``trig_sum`` utility.
        Options are ``oversampling`` and ``Mfft``. See documentation
        of ``trig_sum`` for details.

    Returns
    -------
    power : ndarray
        Lomb-Scargle power associated with each frequency.
        Units of the result depend on the normalization.

    Notes
    -----
    Note that the ``use_fft=True`` algorithm is an approximation to the true
    Lomb-Scargle periodogram, and as the number of points grows this
    approximation improves. On the other hand, for very small datasets
    (<~50 points or so) this approximation may not be useful.

    References
    ----------
    .. [1] Press W.H. and Rybicki, G.B, "Fast algorithm for spectral analysis
        of unevenly sampled data". ApJ 1:338, p277, 1989
    .. [2] M. Zechmeister and M. Kurster, A&A 496, 577-584 (2009)
    .. [3] W. Press et al, Numerical Recipes in C (2002)
    

## lombscargle_fast#assign:t, y, dy {lead}
Validate and setup input data

## lombscargle_fast#if:f0 < 0 {lead}
Validate and setup frequency grid

## lombscargle_fast#if:center_data or fit_mean {lead}
Center the data. Even if we're fitting the offset,
this step makes the expressions below more succinct

## lombscargle_fast#assign:kwargs {lead}
set up arguments to trig_sum

## lombscargle_fast#assign:Sh, Ch {lead}
----------------------------------------------------------------------
1. compute functions of the time-shift tau at each frequency

## lombscargle_fast#assign:S2w {lead}
This is what we're computing below; the straightforward way is slower
and less stable, so we use trig identities instead

omega_tau = 0.5 * np.arctan(tan_2omega_tau)
S2w, C2w = np.sin(2 * omega_tau), np.cos(2 * omega_tau)
Sw, Cw = np.sin(omega_tau), np.cos(omega_tau)

## lombscargle_fast#assign:YY {lead}
----------------------------------------------------------------------
2. Compute the periodogram, following Zechmeister & Kurster
   and using tricks from Press & Rybicki.
