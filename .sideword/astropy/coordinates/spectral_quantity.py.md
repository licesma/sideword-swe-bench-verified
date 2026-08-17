---
style: numpy
---

## __doctest_skip__ {lead}
We don't want to run doctests in the docstrings we inherit from Quantity

## SpectralQuantity {doc}

    One or more value(s) with spectral units.

    The spectral units should be those for frequencies, wavelengths, energies,
    wavenumbers, or velocities (interpreted as Doppler velocities relative to a
    rest spectral value). The advantage of using this class over the regular
    `~astropy.units.Quantity` class is that in `SpectralQuantity`, the
    ``u.spectral`` equivalency is enabled by default (allowing automatic
    conversion between spectral units), and a preferred Doppler rest value and
    convention can be stored for easy conversion to/from velocities.

    Parameters
    ----------
    value : ndarray or `~astropy.units.Quantity` or `SpectralQuantity`
        Spectral axis data values.
    unit : unit-like
        Unit for the given data.
    doppler_rest : `~astropy.units.Quantity` ['speed'], optional
        The rest value to use for conversions from/to velocities
    doppler_convention : str, optional
        The convention to use when converting the spectral data to/from
        velocities.
    

## SpectralQuantity.__new__#if:doppler_rest is None {lead}
If we're initializing from an existing SpectralQuantity, keep any
parameters that aren't being overridden

## SpectralQuantity.__quantity_subclass__#if:unit is self.unit {lead}
Always default to just returning a Quantity, unless we explicitly
choose to return a SpectralQuantity - even if the units match, we
want to avoid doing things like adding two SpectralQuantity instances
together and getting a SpectralQuantity back

## SpectralQuantity.__array_ufunc__#assign:result {lead}
We always return Quantity except in a few specific cases

## SpectralQuantity.doppler_rest~1 {doc}

        The rest value of the spectrum used for transformations to/from
        velocity space.

        Returns
        -------
        `~astropy.units.Quantity` ['speed']
            Rest value as an astropy `~astropy.units.Quantity` object.
        

## SpectralQuantity.doppler_rest~2 {doc}

        New rest value needed for velocity-space conversions.

        Parameters
        ----------
        value : `~astropy.units.Quantity` ['speed']
            Rest value.
        

## SpectralQuantity.doppler_convention~1 {doc}

        The defined convention for conversions to/from velocity space.

        Returns
        -------
        str
            One of 'optical', 'radio', or 'relativistic' representing the
            equivalency used in the unit conversions.
        

## SpectralQuantity.doppler_convention~2 {doc}

        New velocity convention used for velocity space conversions.

        Parameters
        ----------
        value

        Notes
        -----
        More information on the equations dictating the transformations can be
        found in the astropy documentation [1]_.

        References
        ----------
        .. [1] Astropy documentation: https://docs.astropy.org/en/stable/units/equivalencies.html#spectral-doppler-equivalencies

        

## SpectralQuantity.to {doc}

        Return a new `~astropy.coordinates.SpectralQuantity` object with the specified unit.

        By default, the ``spectral`` equivalency will be enabled, as well as
        one of the Doppler equivalencies if converting to/from velocities.

        Parameters
        ----------
        unit : unit-like
            An object that represents the unit to convert to. Must be
            an `~astropy.units.UnitBase` object or a string parseable
            by the `~astropy.units` package, and should be a spectral unit.
        equivalencies : list of `~astropy.units.equivalencies.Equivalency`, optional
            A list of equivalence pairs to try if the units are not
            directly convertible (along with spectral).
            See :ref:`astropy:unit_equivalencies`.
            If not provided or ``[]``, spectral equivalencies will be used.
            If `None`, no equivalencies will be applied at all, not even any
            set globally or within a context.
        doppler_rest : `~astropy.units.Quantity` ['speed'], optional
            The rest value used when converting to/from velocities. This will
            also be set at an attribute on the output
            `~astropy.coordinates.SpectralQuantity`.
        doppler_convention : {'relativistic', 'optical', 'radio'}, optional
            The Doppler convention used when converting to/from velocities.
            This will also be set at an attribute on the output
            `~astropy.coordinates.SpectralQuantity`.

        Returns
        -------
        `SpectralQuantity`
            New spectral coordinate object with data converted to the new unit.
        

## SpectralQuantity.to#assign:unit {lead}
Make sure units can be passed as strings

## SpectralQuantity.to#if:equivalencies is None {lead}
If equivalencies is explicitly set to None, we should just use the
default Quantity.to with equivalencies also set to None

## SpectralQuantity.to#if:doppler_rest is None {lead}
FIXME: need to consider case where doppler equivalency is passed in
equivalencies list, or is u.spectral equivalency is already passed

## SpectralQuantity.to#if:self.unit.is_equivalent(KMS) and unit.is_equivalent(KMS)/if:doppler_convention is not None and self._doppler_convention is None {lead}
Special case: if the current and final units are both velocity,
and either the rest value or the convention are different, we
need to convert back to frequency temporarily.

## SpectralQuantity.to#assign:result {lead}
Since we have to explicitly specify when we want to keep this as a
SpectralQuantity, we need to convert it back from a Quantity to
a SpectralQuantity here. Note that we don't use __array_finalize__
here since we might need to set the output doppler convention and
rest based on the parameters passed to 'to'
