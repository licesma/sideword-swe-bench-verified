---
style: numpy
---

## lombscargle_fastchi2 {doc}
Lomb-Scargle Periodogram

    This implements a fast chi-squared periodogram using the algorithm
    outlined in [4]_. The result is identical to the standard Lomb-Scargle
    periodogram. The advantage of this algorithm is the
    ability to compute multiterm periodograms relatively quickly.

    Parameters
    ----------
    t, y, dy : array_like  (NOT astropy.Quantities)
        times, values, and errors of the data points. These should be
        broadcastable to the same shape.
    f0, df, Nf : (float, float, int)
        parameters describing the frequency grid, f = f0 + df * arange(Nf).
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
    nterms : int (optional, default=1)
        Number of Fourier terms in the fit

    Returns
    -------
    power : array_like
        Lomb-Scargle power associated with each frequency.
        Units of the result depend on the normalization.

    References
    ----------
    .. [1] M. Zechmeister and M. Kurster, A&A 496, 577-584 (2009)
    .. [2] W. Press et al, Numerical Recipes in C (2002)
    .. [3] Scargle, J.D. ApJ 263:835-853 (1982)
    .. [4] Palmer, J. ApJ 695:496-502 (2009)
    

## lombscargle_fastchi2#assign:t, y, dy {lead}
Validate and setup input data

## lombscargle_fastchi2#if:f0 < 0 {lead}
Validate and setup frequency grid

## lombscargle_fastchi2#if:center_data or fit_mean {lead}
if fit_mean is true, centering the data now simplifies the math below.

## lombscargle_fastchi2#assign:yws {lead}
Here we build-up the matrices XTX and XTy using pre-computed
sums. The relevant identities are
2 sin(mx) sin(nx) = cos(m-n)x - cos(m+n)x
2 cos(mx) cos(nx) = cos(m-n)x + cos(m+n)x
2 sin(mx) cos(nx) = sin(m-n)x + sin(m+n)x

## lombscargle_fastchi2#assign:order {lead}
Now create an indexing scheme so we can quickly
build-up matrices at each frequency
