---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
A set of standard astronomical equivalencies.

## <module>#import:numpy {lead}
THIRD-PARTY

## <module>#import:..constants {lead}
LOCAL

## dimensionless_angles {doc}
Allow angles to be equivalent to dimensionless (with 1 rad = 1 m/m = 1).

    It is special compared to other equivalency pairs in that it
    allows this independent of the power to which the angle is raised,
    and independent of whether it is part of a more complicated unit.
    

## logarithmic {doc}
Allow logarithmic units to be converted to dimensionless fractions

## parallax {doc}

    Returns a list of equivalence pairs that handle the conversion
    between parallax angle and distance.
    

## spectral {doc}

    Returns a list of equivalence pairs that handle spectral
    wavelength, wave number, frequency, and energy equivalences.

    Allows conversions between wavelength units, wave number units,
    frequency units, and energy units as they relate to light.

    There are two types of wave number:

        * spectroscopic - :math:`1 / \\lambda` (per meter)
        * angular - :math:`2 \\pi / \\lambda` (radian per meter)

    

## spectral_density {doc}

    Returns a list of equivalence pairs that handle spectral density
    with regard to wavelength and frequency.

    Parameters
    ----------
    wav : `~astropy.units.Quantity`
        `~astropy.units.Quantity` associated with values being converted
        (e.g., wavelength or frequency).

    Notes
    -----
    The ``factor`` argument is left for backward-compatibility with the syntax
    ``spectral_density(unit, factor)`` but users are encouraged to use
    ``spectral_density(factor * unit)`` instead.

    

## spectral_density#if:isinstance(wav, UnitBase)/assign:wav {trail}
Convert to Quantity

## spectral_density#assign:c_Aps/arg:si.AA / si.s {trail}
Angstrom/s

## spectral_density#assign:h_cgs {trail}
erg * s

## spectral_density#assign:f_la {lead}
flux density

## spectral_density#assign:L_nu {lead}
luminosity density

## spectral_density#assign:converter_L_nu_to_nu_L_nu {lead}
for luminosity density

## spectral_density#return/item:(f_la, f_nu, converter, iconverter) {lead}
flux

## spectral_density#return/item:(L_la, L_nu, converter, iconverter) {lead}
luminosity

## molar_mass_amu {doc}

    Returns the equivalence between amu and molar mass.
    

## mass_energy {doc}

    Returns a list of equivalence pairs that handle the conversion
    between mass and energy.
    

## brightness_temperature.convert_K_to_JySr#return {trail}
multiplied by 1x for 1 steradian

## beam_angular_area {doc}

    Convert between the ``beam`` unit, which is commonly used to express the area
    of a radio telescope resolution element, and an area on the sky.
    This equivalency also supports direct conversion between ``Jy/beam`` and
    ``Jy/steradian`` units, since that is a common operation.

    Parameters
    ----------
    beam_area : angular area equivalent
        The area of the beam in angular area units (e.g., steradians)
    

## temperature {doc}
Convert between Kelvin, Celsius, and Fahrenheit here because
    Unit and CompositeUnit cannot do addition or subtraction properly.
    

## temperature_energy {doc}
Convert between Kelvin and keV(eV) to an equivalent amount.

## pixel_scale {doc}

    Convert between pixel distances (in units of ``pix``) and angular units,
    given a particular ``pixscale``.

    Parameters
    ----------
    pixscale : `~astropy.units.Quantity`
        The pixel scale either in units of angle/pixel or pixel/angle.
    

## plate_scale {doc}

    Convert between lengths (to be interpreted as lengths in the focal plane)
    and angular units with a specified ``platescale``.

    Parameters
    ----------
    platescale : `~astropy.units.Quantity`
        The pixel scale either in units of distance/pixel or distance/angle.
    
