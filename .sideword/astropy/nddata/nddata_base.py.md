---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This module implements the base NDDataBase class.

## NDDataBase {doc}
Base metaclass that defines the interface for N-dimensional datasets
    with associated meta information used in ``astropy``.

    All properties and ``__init__`` have to be overridden in subclasses. See
    `NDData` for a subclass that defines this interface on `numpy.ndarray`-like
    ``data``.

    See also: https://docs.astropy.org/en/stable/nddata/

    

## NDDataBase.data {doc}
The stored dataset.

## NDDataBase.mask {doc}
Mask for the dataset.

        Masks should follow the ``numpy`` convention that **valid** data points
        are marked by ``False`` and **invalid** ones with ``True``.
        

## NDDataBase.unit {doc}
Unit for the dataset.

## NDDataBase.wcs {doc}
World coordinate system (WCS) for the dataset.

## NDDataBase.psf#decorator:property {lead}
psf is concrete to avoid introducing a breaking change in release 5.2.

## NDDataBase.psf {doc}
Image representation of the PSF for the dataset.

        Should be `ndarray`-like.
        

## NDDataBase.meta {doc}
Additional meta information about the dataset.

        Should be `dict`-like.
        

## NDDataBase.uncertainty {doc}
Uncertainty in the dataset.

        Should have an attribute ``uncertainty_type`` that defines what kind of
        uncertainty is stored, such as ``"std"`` for standard deviation or
        ``"var"`` for variance.
        
