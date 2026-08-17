---
style: numpy
---

## compute_chi2_ref {doc}
Compute the reference chi-square for a particular dataset.

    Note: this is not valid center_data=False and fit_mean=False.

    Parameters
    ----------
    y : array_like
        data values
    dy : float, array, or None (optional)
        data uncertainties
    center_data : boolean
        specify whether data should be pre-centered
    fit_mean : boolean
        specify whether model should fit the mean of the data

    Returns
    -------
    chi2_ref : float
        The reference chi-square for the periodogram of this data
    

## convert_normalization {doc}
Convert power from one normalization to another.

    This currently only works for standard & floating-mean models.

    Parameters
    ----------
    Z : array_like
        the periodogram output
    N : integer
        the number of data points
    from_normalization, to_normalization : strings
        the normalization to convert from and to. Options are
        ['standard', 'model', 'log', 'psd']
    chi2_ref : float
        The reference chi-square, required for converting to or from the
        psd normalization.

    Returns
    -------
    Z_out : ndarray
        The periodogram in the new normalization
    
