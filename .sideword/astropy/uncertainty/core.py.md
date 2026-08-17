---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Distribution class and associated machinery.


## SMAD_SCALE_FACTOR {lead}
we set this by hand because the symbolic expression (below) requires scipy
SMAD_SCALE_FACTOR = 1 / scipy.stats.norm.ppf(0.75)

## Distribution {doc}

    A scalar value or array values with associated uncertainty distribution.

    This object will take its exact type from whatever the ``samples`` argument
    is. In general this is expected to be an `~astropy.units.Quantity` or
    `numpy.ndarray`, although anything compatible with `numpy.asanyarray` is
    possible.

    See also: https://docs.astropy.org/en/stable/uncertainty/

    Parameters
    ----------
    samples : array-like
        The distribution, with sampling along the *leading* axis. If 1D, the
        sole dimension is used as the sampling axis (i.e., it is a scalar
        distribution).
    

## Distribution.__new__#if:new_cls is None/assign:new_name {lead}
Make a new class with the combined name, inserting Distribution
itself below the samples class since that way Quantity methods
like ".to" just work (as .view() gets intercepted).  However,
repr and str are problems, so we put those on top.
TODO: try to deal with this at the lower level.  The problem is
that array2string does not allow one to override how structured
arrays are typeset, leading to all samples to be shown.  It may
be possible to hack oneself out by temporarily becoming a void.

## Distribution.shape {lead}
Get rid of trailing dimension of 1.

## Distribution.n_samples {doc}

        The number of samples of this distribution.  A single `int`.
        

## Distribution.pdf_mean {doc}

        The mean of this distribution.

        Arguments are as for `numpy.mean`.
        

## Distribution.pdf_std {doc}

        The standard deviation of this distribution.

        Arguments are as for `numpy.std`.
        

## Distribution.pdf_var {doc}

        The variance of this distribution.

        Arguments are as for `numpy.var`.
        

## Distribution.pdf_median {doc}

        The median of this distribution.

        Parameters
        ----------
        out : array, optional
            Alternative output array in which to place the result. It must
            have the same shape and buffer length as the expected output,
            but the type (of the output) will be cast if necessary.
        

## Distribution.pdf_mad {doc}

        The median absolute deviation of this distribution.

        Parameters
        ----------
        out : array, optional
            Alternative output array in which to place the result. It must
            have the same shape and buffer length as the expected output,
            but the type (of the output) will be cast if necessary.
        

## Distribution.pdf_smad {doc}

        The median absolute deviation of this distribution rescaled to match the
        standard deviation for a normal distribution.

        Parameters
        ----------
        out : array, optional
            Alternative output array in which to place the result. It must
            have the same shape and buffer length as the expected output,
            but the type (of the output) will be cast if necessary.
        

## Distribution.pdf_percentiles {doc}

        Compute percentiles of this Distribution.

        Parameters
        ----------
        percentile : float or array of float or `~astropy.units.Quantity`
            The desired percentiles of the distribution (i.e., on [0,100]).
            `~astropy.units.Quantity` will be converted to percent, meaning
            that a ``dimensionless_unscaled`` `~astropy.units.Quantity` will
            be interpreted as a quantile.

        Additional keywords are passed into `numpy.percentile`.

        Returns
        -------
        percentiles : `~astropy.units.Quantity` ['dimensionless']
            The ``fracs`` percentiles of this distribution.
        

## Distribution.pdf_percentiles#if:hasattr(self.distribution, "_new_view") {lead}
numpy.percentile strips units for unclear reasons, so we have to make
a new object with units

## Distribution.pdf_histogram {doc}

        Compute histogram over the samples in the distribution.

        Parameters
        ----------
        All keyword arguments are passed into `astropy.stats.histogram`. Note
        That some of these options may not be valid for some multidimensional
        distributions.

        Returns
        -------
        hist : array
            The values of the histogram. Trailing dimension is the histogram
            dimension.
        bin_edges : array of dtype float
            Return the bin edges ``(length(hist)+1)``. Trailing dimension is the
            bin histogram dimension.
        

## ScalarDistribution {doc}
Scalar distribution.

    This class mostly exists to make `~numpy.array2print` possible for
    all subclasses.  It is a scalar element, still with n_samples samples.
    

## ArrayDistribution._samples_cls {lead}
This includes the important override of view and __getitem__
which are needed for all ndarray subclass Distributions, but not
for the scalar one.

## ArrayDistribution.view {lead}
Override view so that we stay a Distribution version of the new type.

## ArrayDistribution.view {doc}
New view of array with the same data.

        Like `~numpy.ndarray.view` except that the result will always be a new
        `~astropy.uncertainty.Distribution` instance.  If the requested
        ``type`` is a `~astropy.uncertainty.Distribution`, then no change in
        ``dtype`` is allowed.

        

## ArrayDistribution.view#assign:result {lead}
View as the new non-Distribution class, but turn into a Distribution again.

## ArrayDistribution.__getitem__ {lead}
Override __getitem__ so that 'samples' is returned as the sample class.

## ArrayDistribution.__getitem__#if:isinstance(item, Distribution)/return {lead}
Required for in-place operations like dist[dist < 0] += 360.

## ArrayDistribution.__getitem__#if:item == "samples"/return {lead}
Here, we need to avoid our own redefinition of view.

## ArrayDistribution.__setitem__#if:isinstance(item, Distribution)/assign:self.distribution[item.distribution] {lead}
Support operations like dist[dist < 0] = 0.

## ArrayDistribution.__eq__ {lead}
Override __eq__ and __ne__ to pass on directly to the ufunc since
otherwise comparisons with non-distributions do not work (but
deferring if other defines __array_ufunc__ = None -- see
numpy/core/src/common/binop_override.h for the logic; we assume we
will never deal with __array_priority__ any more).  Note: there is no
problem for other comparisons, since for those, structured arrays are
not treated differently in numpy/core/src/multiarray/arrayobject.c.

## _DistributionRepr.__repr__#if:reprarr.endswith(">")/assign:reprarr {trail}
:-1] removes the ending '>'

## _DistributionRepr.__repr__#if:reprarr.endswith(">")/else {trail}
numpy array-like

## <module>#assign:Distribution._generated_subclasses[np.ndarray] {lead}
Ensure our base NdarrayDistribution is known.
