---
style: numpy
---

## lombscargle_slow {doc}
Lomb-Scargle Periodogram

    This is a pure-python implementation of the original Lomb-Scargle formalism
    (e.g. [1]_, [2]_), with the addition of the floating mean (e.g. [3]_)

    Parameters
    ----------
    t, y, dy : array_like  (NOT astropy.Quantities)
        times, values, and errors of the data points. These should be
        broadcastable to the same shape.
    frequency : array_like
        frequencies (not angular frequencies) at which to calculate periodogram
    normalization : string (optional, default='standard')
        Normalization to use for the periodogram.
        Options are 'standard', 'model', 'log', or 'psd'.
    fit_mean : bool (optional, default=True)
        if True, include a constant offset as part of the model at each
        frequency. This can lead to more accurate results, especially in the
        case of incomplete phase coverage.
    center_data : bool (optional, default=True)
        if True, pre-center the data by subtracting the weighted mean
        of the input data. This is especially important if ``fit_mean = False``

    Returns
    -------
    power : array_like
        Lomb-Scargle power associated with each frequency.
        Units of the result depend on the normalization.

    References
    ----------
    .. [1] W. Press et al, Numerical Recipes in C (2002)
    .. [2] Scargle, J.D. 1982, ApJ 263:835-853
    .. [3] M. Zechmeister and M. Kurster, A&A 496, 577-584 (2009)
    

## lombscargle_slow#if:fit_mean or center_data {lead}
if fit_mean is true, centering the data now simplifies the math below.

## lombscargle_slow#assign:t, y, dy, w {lead}
make following arrays into column vectors

## lombscargle_slow#assign:S2 {lead}
compute time-shift tau
S2 = np.dot(w.T, np.sin(2 * omega * t)

## lombscargle_slow#assign:C2 {lead}
C2 = np.dot(w.T, np.cos(2 * omega * t)

## lombscargle_slow#assign:omega_t_tau {lead}
compute components needed for the fit
