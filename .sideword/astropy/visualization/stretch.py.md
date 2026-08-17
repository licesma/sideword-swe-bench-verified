---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Classes that deal with stretching, i.e. mapping a range of [0:1] values onto
another set of [0:1] values with a transformation


## _logn {doc}
Calculate the log base n of x.

## _logn#if:out is None {lead}
We define this because numpy.lib.scimath.logn doesn't support out=

## _prepare {doc}

    Prepare the data by optionally clipping and copying, and return the
    array that should be subsequently used for in-place calculations.
    

## BaseStretch {doc}

    Base class for the stretch classes, which, when called with an array
    of values in the range [0:1], return an transformed array of values,
    also in the range [0:1].
    

## BaseStretch.__call__ {doc}

        Transform values using this stretch.

        Parameters
        ----------
        values : array-like
            The input values, which should already be normalized to the
            [0:1] range.
        clip : bool, optional
            If `True` (default), values outside the [0:1] range are
            clipped to the [0:1] range.
        out : `~numpy.ndarray`, optional
            If specified, the output values will be placed in this array
            (typically used for in-place calculations).

        Returns
        -------
        result : `~numpy.ndarray`
            The transformed values.
        

## BaseStretch.inverse {doc}
A stretch object that performs the inverse operation.

## LinearStretch {doc}

    A linear stretch.

    The stretch is given by:

    .. math::
        y = x
    

## LinearStretch.inverse {doc}
A stretch object that performs the inverse operation.

## SqrtStretch {doc}

    A square root stretch.

    The stretch is given by:

    .. math::
        y = \sqrt{x}
    

## SqrtStretch.inverse {doc}
A stretch object that performs the inverse operation.

## PowerStretch {doc}

    A power stretch.

    The stretch is given by:

    .. math::
        y = x^a

    Parameters
    ----------
    a : float
        The power index (see the above formula).
    

## PowerStretch.inverse {doc}
A stretch object that performs the inverse operation.

## PowerDistStretch {doc}

    An alternative power stretch.

    The stretch is given by:

    .. math::
        y = \frac{a^x - 1}{a - 1}

    Parameters
    ----------
    a : float, optional
        The ``a`` parameter used in the above formula.  Default is 1000.
        ``a`` cannot be set to 1.
    

## PowerDistStretch.__init__#if:a == 1 {trail}
singularity

## PowerDistStretch.inverse {doc}
A stretch object that performs the inverse operation.

## InvertedPowerDistStretch {doc}

    Inverse transformation for
    `~astropy.image.scaling.PowerDistStretch`.

    The stretch is given by:

    .. math::
        y = \frac{\log(y (a-1) + 1)}{\log a}

    Parameters
    ----------
    a : float, optional
        The ``a`` parameter used in the above formula.  Default is 1000.
        ``a`` cannot be set to 1.
    

## InvertedPowerDistStretch.__init__#if:a == 1 {trail}
singularity

## InvertedPowerDistStretch.inverse {doc}
A stretch object that performs the inverse operation.

## SquaredStretch {doc}

    A convenience class for a power stretch of 2.

    The stretch is given by:

    .. math::
        y = x^2
    

## SquaredStretch.inverse {doc}
A stretch object that performs the inverse operation.

## LogStretch {doc}

    A log stretch.

    The stretch is given by:

    .. math::
        y = \frac{\log{(a x + 1)}}{\log{(a + 1)}}.

    Parameters
    ----------
    a : float
        The ``a`` parameter used in the above formula.  Default is 1000.
    

## LogStretch.inverse {doc}
A stretch object that performs the inverse operation.

## InvertedLogStretch {doc}

    Inverse transformation for `~astropy.image.scaling.LogStretch`.

    The stretch is given by:

    .. math::
        y = \frac{e^{y} (a + 1) -1}{a}

    Parameters
    ----------
    a : float, optional
        The ``a`` parameter used in the above formula.  Default is 1000.
    

## InvertedLogStretch.inverse {doc}
A stretch object that performs the inverse operation.

## AsinhStretch {doc}

    An asinh stretch.

    The stretch is given by:

    .. math::
        y = \frac{{\rm asinh}(x / a)}{{\rm asinh}(1 / a)}.

    Parameters
    ----------
    a : float, optional
        The ``a`` parameter used in the above formula.  The value of
        this parameter is where the asinh curve transitions from linear
        to logarithmic behavior, expressed as a fraction of the
        normalized image.  Must be in the range between 0 and 1.
        Default is 0.1
    

## AsinhStretch.inverse {doc}
A stretch object that performs the inverse operation.

## SinhStretch {doc}

    A sinh stretch.

    The stretch is given by:

    .. math::
        y = \frac{{\rm sinh}(x / a)}{{\rm sinh}(1 / a)}

    Parameters
    ----------
    a : float, optional
        The ``a`` parameter used in the above formula.  Default is 1/3.
    

## SinhStretch.inverse {doc}
A stretch object that performs the inverse operation.

## HistEqStretch {doc}

    A histogram equalization stretch.

    Parameters
    ----------
    data : array-like
        The data defining the equalization.
    values : array-like, optional
        The input image values, which should already be normalized to
        the [0:1] range.
    

## HistEqStretch.data {lead}
Assume data is not necessarily normalized at this point

## HistEqStretch.__init__#if:values is None {lead}
Compute relative position of each pixel

## HistEqStretch.inverse {doc}
A stretch object that performs the inverse operation.

## InvertedHistEqStretch {doc}

    Inverse transformation for `~astropy.image.scaling.HistEqStretch`.

    Parameters
    ----------
    data : array-like
        The data defining the equalization.
    values : array-like, optional
        The input image values, which should already be normalized to
        the [0:1] range.
    

## InvertedHistEqStretch.inverse {doc}
A stretch object that performs the inverse operation.

## ContrastBiasStretch {doc}

    A stretch that takes into account contrast and bias.

    The stretch is given by:

    .. math::
        y = (x - {\rm bias}) * {\rm contrast} + 0.5

    and the output values are clipped to the [0:1] range.

    Parameters
    ----------
    contrast : float
        The contrast parameter (see the above formula).

    bias : float
        The bias parameter (see the above formula).
    

## ContrastBiasStretch.__call__#assign:values {lead}
As a special case here, we only clip *after* the
transformation since it does not map [0:1] to [0:1]

## ContrastBiasStretch.inverse {doc}
A stretch object that performs the inverse operation.

## InvertedContrastBiasStretch {doc}

    Inverse transformation for ContrastBiasStretch.

    Parameters
    ----------
    contrast : float
        The contrast parameter (see
        `~astropy.visualization.ConstrastBiasStretch).

    bias : float
        The bias parameter (see
        `~astropy.visualization.ConstrastBiasStretch).
    

## InvertedContrastBiasStretch.__call__#assign:values {lead}
As a special case here, we only clip *after* the
transformation since it does not map [0:1] to [0:1]

## InvertedContrastBiasStretch.inverse {doc}
A stretch object that performs the inverse operation.
