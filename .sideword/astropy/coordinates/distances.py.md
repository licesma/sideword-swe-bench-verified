---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains the classes and utility functions for distance and
cartesian coordinates.


## Distance.__new__#if:z is not None/assign:copy {lead}
Continue on to take account of unit and other arguments
but a copy is already made, so no longer necessary

## Distance.__new__#if:z is not None/else/if:distmod is not None/if:unit is None/assign:meanlogval {lead}
if the unit is not specified, guess based on the mean of
the log of the distance

## Distance.__new__#if:z is not None/else/if:distmod is not None/if:unit is None/if:meanlogval > 6/elif:meanlogval < -3 {trail}
~200 AU

## Distance.__new__#if:z is not None/else/if:distmod is not None/assign:copy {lead}
Continue on to take account of unit and other arguments
but a copy is already made, so no longer necessary

## Distance.__new__#if:z is not None/else/if:distmod is not None/elif:parallax is not None/assign:copy {lead}
Continue on to take account of unit and other arguments
but a copy is already made, so no longer necessary

## Distance.__new__#assign:distance {lead}
now we have arguments like for a Quantity, so let it do the work

## Distance.z {doc}
Short for ``self.compute_z()``

## Distance.compute_z {doc}

        The redshift for this distance assuming its physical distance is
        a luminosity distance.

        Parameters
        ----------
        cosmology : ``Cosmology`` or `None`
            The cosmology to assume for this calculation, or `None` to use the
            current cosmology (see `astropy.cosmology` for details).

        Returns
        -------
        z : float
            The redshift of this distance given the provided ``cosmology``.
        

## Distance.distmod {doc}
The distance modulus as a `~astropy.units.Quantity`

## Distance.parallax {doc}
The parallax angle as an `~astropy.coordinates.Angle` object

## _convert_to_and_validate_length_unit {doc}

    raises UnitsError if not a length unit
    
