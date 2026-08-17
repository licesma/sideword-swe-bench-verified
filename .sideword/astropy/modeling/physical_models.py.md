---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Models that have physical origins.


## BlackBody.temperature {lead}
We parametrize this model with a temperature and a scale.

## BlackBody._input_units_allow_dimensionless {lead}
We allow values without units to be passed when evaluating the model, and
in this case the input x values are assumed to be frequencies in Hz or wavelengths
in AA (depending on the choice of output units controlled by units on scale
and stored in self._output_units during init).

## BlackBody.input_units_equivalencies {lead}
We enable the spectral equivalency by default for the spectral axis

## BlackBody._native_units {lead}
Store the native units returned by B_nu equation

## BlackBody._native_output_units {lead}
Store the base native output units.  If scale is not dimensionless, it
must be equivalent to one of these.  If equivalent to SLAM, then
input_units will expect AA for 'x', otherwise Hz.

## BlackBody.__init__#if:hasattr(scale, 'unit') and not scale.unit.is_equivalent(u.dimensionless_unscaled) {lead}
Support scale with non-dimensionless unit by stripping the unit and
storing as self._output_units.

## BlackBody.evaluate {doc}
Evaluate the model.

        Parameters
        ----------
        x : float, `~numpy.ndarray`, or `~astropy.units.Quantity` ['frequency']
            Frequency at which to compute the blackbody. If no units are given,
            this defaults to Hz (or AA if `scale` was initialized with units
            equivalent to erg / (cm ** 2 * s * AA * sr)).

        temperature : float, `~numpy.ndarray`, or `~astropy.units.Quantity`
            Temperature of the blackbody. If no units are given, this defaults
            to Kelvin.

        scale : float, `~numpy.ndarray`, or `~astropy.units.Quantity` ['dimensionless']
            Desired scale for the blackbody.

        Returns
        -------
        y : number or ndarray
            Blackbody spectrum. The units are determined from the units of
            ``scale``.

        .. note::

            Use `numpy.errstate` to suppress Numpy warnings, if desired.

        .. warning::

            Output values might contain ``nan`` and ``inf``.

        Raises
        ------
        ValueError
            Invalid temperature.

        ZeroDivisionError
            Wavelength is zero (when converting to frequency).
        

## BlackBody.evaluate#if:not isinstance(x, u.Quantity)/assign:in_x {lead}
then we assume it has input_units which depends on the
requested output units (either Hz or AA)

## BlackBody.evaluate#with:u.add_enabled_equivalencies(u.spectral() + u.temperature()) {lead}
Convert to units for calculations, also force double precision

## BlackBody.evaluate#if:np.any(temp < 0) {lead}
Check if input values are physically possible

## BlackBody.evaluate#assign:bb_nu {lead}
Calculate blackbody flux

## BlackBody.evaluate#if:self.scale.unit is not None/if:not hasattr(scale, 'unit') {lead}
Will be dimensionless at this point, but may not be dimensionless_unscaled

## BlackBody.evaluate#if:self.scale.unit is not None/if:not hasattr(scale, 'unit')/assign:scale {lead}
during fitting, scale will be passed without units
but we still need to convert from the input dimensionless
to dimensionless unscaled

## BlackBody.evaluate#assign:y {lead}
NOTE: scale is already stripped of any input units

## BlackBody.evaluate#if:hasattr(temperature, "unit") {lead}
If the temperature parameter has no unit, we should return a unitless
value. This occurs for instance during fitting, since we drop the
units temporarily.

## BlackBody.input_units#if:self._output_units.is_equivalent(self._native_output_units['SNU']) {lead}
The input units are those of the 'x' value, which will depend on the
units compatible with the expected output units.

## BlackBody.input_units#if:self._output_units.is_equivalent(self._native_output_units['SNU'])/else/return {lead}
only other option is equivalent with SLAM

## BlackBody.bolometric_flux {doc}
Bolometric flux.

## BlackBody.bolometric_flux#if:self.scale.unit is not None/assign:scale {lead}
Will be dimensionless at this point, but may not be dimensionless_unscaled

## BlackBody.bolometric_flux#assign:native_bolflux {lead}
bolometric flux in the native units of the planck function

## BlackBody.bolometric_flux#return {lead}
return in more "astro" units

## BlackBody.lambda_max {doc}
Peak wavelength when the curve is expressed as power density.

## BlackBody.nu_max {doc}
Peak frequency when the curve is expressed as power density.

## Drude1D {doc}

    Drude model based one the behavior of electons in materials (esp. metals).

    Parameters
    ----------
    amplitude : float
        Peak value
    x_0 : float
        Position of the peak
    fwhm : float
        Full width at half maximum

    Model formula:

        .. math:: f(x) = A \\frac{(fwhm/x_0)^2}{((x/x_0 - x_0/x)^2 + (fwhm/x_0)^2}

    Examples
    --------

    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Drude1D

        fig, ax = plt.subplots()

        # generate the curves and plot them
        x = np.arange(7.5 , 12.5 , 0.1)

        dmodel = Drude1D(amplitude=1.0, fwhm=1.0, x_0=10.0)
        ax.plot(x, dmodel(x))

        ax.set_xlabel('x')
        ax.set_ylabel('F(x)')

        plt.show()
    

## Drude1D.evaluate {doc}

        One dimensional Drude model function
        

## Drude1D.fit_deriv {doc}

        Drude1D model function derivatives.
        

## Drude1D.x_0 {doc}
 Ensure `x_0` is not 0.

## Drude1D.bounding_box {doc}
Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``.

        Parameters
        ----------
        factor : float
            The multiple of FWHM used to define the limits.
        

## Plummer1D {doc}
One dimensional Plummer density profile model.

    Parameters
    ----------
    mass : float
        Total mass of cluster.
    r_plum : float
        Scale parameter which sets the size of the cluster core.

    Notes
    -----
    Model formula:

    .. math::

        \rho(r)=\frac{3M}{4\pi a^3}(1+\frac{r^2}{a^2})^{-5/2}

    References
    ----------
    .. [1] https://ui.adsabs.harvard.edu/abs/1911MNRAS..71..460P
    

## Plummer1D.evaluate {doc}

        Evaluate plummer density profile model.
        

## Plummer1D.fit_deriv {doc}

        Plummer1D model derivatives.
        

## NFW {doc}

    Navarro–Frenk–White (NFW) profile - model for radial distribution of dark matter.

    Parameters
    ----------
    mass : float or `~astropy.units.Quantity` ['mass']
        Mass of NFW peak within specified overdensity radius.
    concentration : float
        Concentration of the NFW profile.
    redshift : float
        Redshift of the NFW profile.
    massfactor : tuple or str
        Mass overdensity factor and type for provided profiles:
            Tuple version:
                ("virial",) : virial radius

                ("critical", N)  : radius where density is N times that of the critical density

                ("mean", N)  : radius where density is N times that of the mean density

            String version:
                "virial" : virial radius

                "Nc"  : radius where density is N times that of the critical density (e.g. "200c")

                "Nm"  : radius where density is N times that of the mean density (e.g. "500m")
    cosmo : :class:`~astropy.cosmology.Cosmology`
        Background cosmology for density calculation. If None, the default cosmology will be used.

    Notes
    -----

    Model formula:

    .. math:: \rho(r)=\frac{\delta_c\rho_{c}}{r/r_s(1+r/r_s)^2}

    References
    ----------
    .. [1] https://arxiv.org/pdf/astro-ph/9508025
    .. [2] https://en.wikipedia.org/wiki/Navarro%E2%80%93Frenk%E2%80%93White_profile
    .. [3] https://en.wikipedia.org/wiki/Virial_mass
    

## NFW.mass {lead~1}
Model Parameters

## NFW.mass {lead~2}
NFW Profile mass

## NFW.concentration {lead}
NFW profile concentration

## NFW.redshift {lead}
NFW Profile redshift

## NFW._input_units_allow_dimensionless {lead}
We allow values without units to be passed when evaluating the model, and
in this case the input r values are assumed to be lengths / positions in kpc.

## NFW.__init__#if:cosmo is None {lead}
Set default cosmology

## NFW.__init__#if:cosmo is None/import:astropy.cosmology {lead}
LOCAL

## NFW.__init__#call:self._density_delta {lead}
Set mass overdensity type and factor

## NFW.__init__#if:not isinstance(mass, u.Quantity) {lead}
Establish mass units for density calculation (default solar masses)

## NFW.__init__#call:self._radius_s {lead}
Obtain scale radius

## NFW.__init__#call:self._density_s {lead}
Obtain scale density

## NFW.evaluate {doc}

        One dimensional NFW profile function

        Parameters
        ----------
        r : float or `~astropy.units.Quantity` ['length']
            Radial position of density to be calculated for the NFW profile.
        mass : float or `~astropy.units.Quantity` ['mass']
            Mass of NFW peak within specified overdensity radius.
        concentration : float
            Concentration of the NFW profile.
        redshift : float
            Redshift of the NFW profile.

        Returns
        -------
        density : float or `~astropy.units.Quantity` ['density']
            NFW profile mass density at location ``r``. The density units are:
            [``mass`` / ``r`` ^3]

        Notes
        -----
        .. warning::

            Output values might contain ``nan`` and ``inf``.
        

## NFW.evaluate#if:hasattr(r, "unit") {lead}
Create radial version of input with dimension

## NFW.evaluate#assign:radius_reduced {lead}
Define reduced radius (r / r_{\\rm s})
  also update scale radius

## NFW.evaluate#assign:density {lead}
Density distribution
\rho (r)=\frac{\rho_0}{\frac{r}{R_s}\left(1~+~\frac{r}{R_s}\right)^2}
  also update scale density

## NFW._density_delta {doc}

        Calculate density delta.
        

## NFW._density_delta#if:isinstance(massfactor, tuple) {lead}
Set mass overdensity type and factor

## NFW._density_delta#if:isinstance(massfactor, tuple)/if:massfactor[0].lower() == "virial" {lead}
Tuple options
  ("virial")       : virial radius
  ("critical", N)  : radius where density is N that of the critical density
  ("mean", N)      : radius where density is N that of the mean density

## NFW._density_delta#if:isinstance(massfactor, tuple)/if:massfactor[0].lower() == "virial"/assign:delta {lead}
Virial Mass

## NFW._density_delta#if:isinstance(massfactor, tuple)/if:massfactor[0].lower() == "virial"/elif:massfactor[0].lower() == "critical"/assign:delta {lead}
Critical or Mean Overdensity Mass

## NFW._density_delta#if:isinstance(massfactor, tuple)/if:massfactor[0].lower() == "virial"/elif:massfactor[0].lower() == "mean"/assign:delta {lead}
Critical or Mean Overdensity Mass

## NFW._density_delta#if:isinstance(massfactor, tuple)/else/try/if:massfactor.lower() == "virial" {lead}
String options
  virial : virial radius
  Nc  : radius where density is N that of the critical density
  Nm  : radius where density is N that of the mean density

## NFW._density_delta#if:isinstance(massfactor, tuple)/else/try/if:massfactor.lower() == "virial"/assign:delta {lead}
Virial Mass

## NFW._density_delta#if:isinstance(massfactor, tuple)/else/try/if:massfactor.lower() == "virial"/elif:massfactor[-1].lower() == 'c' or massfactor[-1].lower() == 'm'/assign:delta {lead}
Critical or Mean Overdensity Mass

## NFW._density_delta#if:masstype == "virial" {lead}
Set density from masstype specification

## NFW.A_NFW {doc}

        Dimensionless volume integral of the NFW profile, used as an intermediate step in some
        calculations for this model.

        Notes
        -----

        Model formula:

        .. math:: A_{NFW} = [\ln(1+y) - \frac{y}{1+y}]
        

## NFW._density_s {doc}

        Calculate scale density of the NFW profile.
        

## NFW._density_s#if:not isinstance(mass, u.Quantity) {lead}
Enforce default units

## NFW.density_s {lead}
Calculate scale density
M_{200} = 4\pi \rho_{s} R_{s}^3 \left[\ln(1+c) - \frac{c}{1+c}\right].

## NFW.rho_scale {doc}

        Scale density of the NFW profile. Often written in the literature as :math:`\rho_s`
        

## NFW._radius_s {doc}

        Calculate scale radius of the NFW profile.
        

## NFW._radius_s#if:not isinstance(mass, u.Quantity) {lead}
Enforce default units

## NFW.radius_s {lead}
Delta Mass is related to delta radius by
M_{200}=\frac{4}{3}\pi r_{200}^3 200 \rho_{c}
And delta radius is related to the NFW scale radius by
c = R / r_{\\rm s}

## NFW._radius_s#return {lead}
Set radial units to kiloparsec by default (unit will be rescaled by units of radius
in evaluate)

## NFW.r_s {doc}

        Scale radius of the NFW profile.
        

## NFW.r_virial {doc}

        Mass factor defined virial radius of the NFW profile (R200c for M200c, Rvir for Mvir, etc.).
        

## NFW.r_max {doc}

        Radius of maximum circular velocity.
        

## NFW.v_max {doc}

        Maximum circular velocity.
        

## NFW.circular_velocity {doc}

        Circular velocities of the NFW profile.

        Parameters
        ----------
        r : float or `~astropy.units.Quantity` ['length']
            Radial position of velocity to be calculated for the NFW profile.

        Returns
        -------
        velocity : float or `~astropy.units.Quantity` ['speed']
            NFW profile circular velocity at location ``r``. The velocity units are:
            [km / s]

        Notes
        -----

        Model formula:

        .. math:: v_{circ}(r)^2 = \frac{1}{x}\frac{\ln(1+cx)-(cx)/(1+cx)}{\ln(1+c)-c/(1+c)}

        .. math:: x = r/r_s

        .. warning::

            Output values might contain ``nan`` and ``inf``.
        

## NFW.circular_velocity#if:hasattr(r, "unit") {lead}
Enforce default units (if parameters are without units)

## NFW.circular_velocity#assign:v_profile {lead}
Mass factor defined velocity (i.e. V200c for M200c, Rvir for Mvir)

## NFW.circular_velocity#assign:reduced_radius {lead}
Define reduced radius (r / r_{\\rm s})

## NFW.circular_velocity#assign:velocity {lead}
Circular velocity given by:
v^2=\frac{1}{x}\frac{\ln(1+cx)-(cx)/(1+cx)}{\ln(1+c)-c/(1+c)}
where x=r/r_{200}

## NFW.input_units#return {lead}
The units for the 'r' variable should be a length (default kpc)

## NFW.return_units#param:self {post}
The units for the 'density' variable should be a matter density (default M_sun / kpc^3)
