---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Classes that deal with computing intervals from arrays of values based on
various criteria.


## BaseInterval {doc}

    Base class for the interval classes, which, when called with an
    array of values, return an interval computed following different
    algorithms.
    

## BaseInterval.get_limits {doc}

        Return the minimum and maximum value in the interval based on
        the values provided.

        Parameters
        ----------
        values : ndarray
            The image values.

        Returns
        -------
        vmin, vmax : float
            The mininium and maximum image value in the interval.
        

## BaseInterval.__call__ {doc}

        Transform values using this interval.

        Parameters
        ----------
        values : array-like
            The input values.
        clip : bool, optional
            If `True` (default), values outside the [0:1] range are
            clipped to the [0:1] range.
        out : ndarray, optional
            If specified, the output values will be placed in this array
            (typically used for in-place calculations).

        Returns
        -------
        result : ndarray
            The transformed values.
        

## ManualInterval {doc}

    Interval based on user-specified values.

    Parameters
    ----------
    vmin : float, optional
        The minimum value in the scaling.  Defaults to the image
        minimum (ignoring NaNs)
    vmax : float, optional
        The maximum value in the scaling.  Defaults to the image
        maximum (ignoring NaNs)
    

## ManualInterval.get_limits#if:self.vmin is not None and self.vmax is not None {lead}
Avoid overhead of preparing array if both limits have been specified
manually, for performance.

## ManualInterval.get_limits#assign:values~1 {lead}
Make sure values is a Numpy array

## ManualInterval.get_limits#assign:values~2 {lead}
Filter out invalid values (inf, nan)

## MinMaxInterval {doc}

    Interval based on the minimum and maximum values in the data.
    

## MinMaxInterval.get_limits#assign:values~1 {lead}
Make sure values is a Numpy array

## MinMaxInterval.get_limits#assign:values~2 {lead}
Filter out invalid values (inf, nan)

## AsymmetricPercentileInterval {doc}

    Interval based on a keeping a specified fraction of pixels (can be
    asymmetric).

    Parameters
    ----------
    lower_percentile : float
        The lower percentile below which to ignore pixels.
    upper_percentile : float
        The upper percentile above which to ignore pixels.
    n_samples : int, optional
        Maximum number of values to use. If this is specified, and there
        are more values in the dataset as this, then values are randomly
        sampled from the array (with replacement).
    

## AsymmetricPercentileInterval.get_limits#assign:values~1 {lead}
Make sure values is a Numpy array

## AsymmetricPercentileInterval.get_limits#if:self.n_samples is not None and values.size > self.n_samples {lead}
If needed, limit the number of samples. We sample with replacement
since this is much faster.

## AsymmetricPercentileInterval.get_limits#assign:values~2 {lead}
Filter out invalid values (inf, nan)

## AsymmetricPercentileInterval.get_limits#assign:vmin, vmax {lead}
Determine values at percentiles

## PercentileInterval {doc}

    Interval based on a keeping a specified fraction of pixels.

    Parameters
    ----------
    percentile : float
        The fraction of pixels to keep. The same fraction of pixels is
        eliminated from both ends.
    n_samples : int, optional
        Maximum number of values to use. If this is specified, and there
        are more values in the dataset as this, then values are randomly
        sampled from the array (with replacement).
    

## ZScaleInterval {doc}

    Interval based on IRAF's zscale.

    https://iraf.net/forum/viewtopic.php?showtopic=134139

    Original implementation:
    https://github.com/spacetelescope/stsci.numdisplay/blob/master/lib/stsci/numdisplay/zscale.py

    Licensed under a 3-clause BSD style license (see AURA_LICENSE.rst).

    Parameters
    ----------
    n_samples : int, optional
        The number of points in the array to sample for determining
        scaling factors.  Defaults to 1000.

        .. versionchanged:: 5.2
            ``n_samples`` replaces the deprecated ``nsamples`` argument,
            which will be removed in the future.

    contrast : float, optional
        The scaling factor (between 0 and 1) for determining the minimum
        and maximum value.  Larger values increase the difference
        between the minimum and maximum values used for display.
        Defaults to 0.25.
    max_reject : float, optional
        If more than ``max_reject * npixels`` pixels are rejected, then
        the returned values are the minimum and maximum of the data.
        Defaults to 0.5.
    min_npixels : int, optional
        If there are less than ``min_npixels`` pixels remaining after
        the pixel rejection, then the returned values are the minimum
        and maximum of the data.  Defaults to 5.
    krej : float, optional
        The number of sigma used for the rejection. Defaults to 2.5.
    max_iterations : int, optional
        The maximum number of iterations for the rejection. Defaults to
        5.
    

## ZScaleInterval.nsamples {lead}
Mark `nsamples` as deprecated

## ZScaleInterval.get_limits#assign:values~1 {lead}
Sample the image

## ZScaleInterval.get_limits#assign:minpix {lead}
Fit a line to the sorted array of samples

## ZScaleInterval.get_limits#assign:badpix {lead}
Bad pixels mask used in k-sigma clipping

## ZScaleInterval.get_limits#assign:ngrow {lead}
Kernel used to dilate the bad pixels mask

## ZScaleInterval.get_limits#for:_ in range(self.max_iterations)/assign:flat {lead}
Subtract fitted line from the data array

## ZScaleInterval.get_limits#for:_ in range(self.max_iterations)/assign:threshold {lead}
Compute the k-sigma rejection threshold

## ZScaleInterval.get_limits#for:_ in range(self.max_iterations)/assign:badpix[(flat < -threshold) | (flat > threshold)] {lead}
Detect and reject pixels further than k*sigma from the
fitted line

## ZScaleInterval.get_limits#for:_ in range(self.max_iterations)/assign:badpix {lead}
Convolve with a kernel of length ngrow
