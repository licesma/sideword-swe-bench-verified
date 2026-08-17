---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains the classes and utility functions for distance and
cartesian coordinates.


## Distance.__new__#if:value is None/assign:copy {lead}
If something else but `value` was provided then a new array will
be created anyways and there is no need to copy that.

## Distance.__new__#if:z is not None/elif:distmod is not None/if:unit is None/assign:meanlogval {lead}
if the unit is not specified, guess based on the mean of
the log of the distance

## Distance.__new__#if:z is not None/elif:distmod is not None/if:unit is None/if:meanlogval > 6/elif:meanlogval < -3 {trail}
~200 AU

## Distance.__new__#assign:distance {lead}
now we have arguments like for a Quantity, so let it do the work

## Distance.__new__#with:np.errstate(invalid='ignore') {lead}
This invalid catch block can be removed when the minimum numpy
version is >= 1.19 (NUMPY_LT_1_19)

## Distance.z {doc}
Short for ``self.compute_z()``

## Distance.compute_z {doc}

        The redshift for this distance assuming its physical distance is
        a luminosity distance.

        Parameters
        ----------
        cosmology : `~astropy.cosmology.Cosmology` or None
            The cosmology to assume for this calculation, or `None` to use the
            current cosmology (see `astropy.cosmology` for details).
        **atzkw
            keyword arguments for :func:`~astropy.cosmology.z_at_value`

        Returns
        -------
        z : `~astropy.units.Quantity`
            The redshift of this distance given the provided ``cosmology``.

        Warnings
        --------
        This method can be slow for large arrays.
        The redshift is determined using :func:`astropy.cosmology.z_at_value`,
        which handles vector inputs (e.g. an array of distances) by
        element-wise calling of :func:`scipy.optimize.minimize_scalar`.
        For faster results consider using an interpolation table;
        :func:`astropy.cosmology.z_at_value` provides details.

        See Also
        --------
        :func:`astropy.cosmology.z_at_value` : Find the redshift corresponding to a
            :meth:`astropy.cosmology.FLRW.luminosity_distance`.
        

## Distance.distmod {doc}
The distance modulus as a `~astropy.units.Quantity`

## Distance.parallax {doc}
The parallax angle as an `~astropy.coordinates.Angle` object
