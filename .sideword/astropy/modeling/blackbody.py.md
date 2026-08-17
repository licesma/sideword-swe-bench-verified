---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## FNU {lead}
Units

## <module>#with:warnings.catch_warnings() {lead}
Some platform implementations of expm1() are buggy and Numpy uses
them anyways--the bug is that on certain large inputs it returns
NaN instead of INF like it should (it should only return NaN on a
NaN input
See https://github.com/astropy/astropy/issues/4171

## BlackBody1D.temperature {lead}
We parametrize this model with a temperature and a bolometric flux. The
bolometric flux is the integral of the model over the spectral axis. This
is more useful than simply having an amplitude parameter.

## BlackBody1D._input_units_allow_dimensionless {lead}
We allow values without units to be passed when evaluating the model, and
in this case the input x values are assumed to be frequencies in Hz.

## BlackBody1D.input_units_equivalencies {lead}
We enable the spectral equivalency by default for the spectral axis

## BlackBody1D.evaluate {doc}
Evaluate the model.

        Parameters
        ----------
        x : float, `~numpy.ndarray`, or `~astropy.units.Quantity`
            Frequency at which to compute the blackbody. If no units are given,
            this defaults to Hz.

        temperature : float, `~numpy.ndarray`, or `~astropy.units.Quantity`
            Temperature of the blackbody. If no units are given, this defaults
            to Kelvin.

        bolometric_flux : float, `~numpy.ndarray`, or `~astropy.units.Quantity`
            Desired integral for the blackbody.

        Returns
        -------
        y : number or ndarray
            Blackbody spectrum. The units are determined from the units of
            ``bolometric_flux``.
        

## BlackBody1D.evaluate#if:isinstance(temperature, u.Quantity) {lead}
We need to make sure that we attach units to the temperature if it
doesn't have any units. We do this because even though blackbody_nu
can take temperature values without units, the / temperature ** 4
factor needs units to be defined.

## BlackBody1D.evaluate#assign:fnu {lead}
We normalize the returned blackbody so that the integral would be
unity, and we then multiply by the bolometric flux. A normalized
blackbody has f_nu = pi * B_nu / (sigma * T^4), which is what we
calculate here. We convert to 1/Hz to make sure the units are
simplified as much as possible, then we multiply by the bolometric
flux to get the normalization right.

## BlackBody1D.evaluate#if:hasattr(bolometric_flux, 'unit') {lead}
If the bolometric_flux parameter has no unit, we should drop the /Hz
and return a unitless value. This occurs for instance during fitting,
since we drop the units temporarily.

## BlackBody1D.input_units#return {lead}
The input units are those of the 'x' value, which should always be
Hz. Because we do this, and because input_units_allow_dimensionless
is set to True, dimensionless values are assumed to be in Hz.

## BlackBody1D.lambda_max {doc}
Peak wavelength when the curve is expressed as power density.

## blackbody_nu {doc}
Calculate blackbody flux per steradian, :math:`B_{\\nu}(T)`.

    .. note::

        Use `numpy.errstate` to suppress Numpy warnings, if desired.

    .. warning::

        Output values might contain ``nan`` and ``inf``.

    Parameters
    ----------
    in_x : number, array-like, or `~astropy.units.Quantity`
        Frequency, wavelength, or wave number.
        If not a Quantity, it is assumed to be in Hz.

    temperature : number, array-like, or `~astropy.units.Quantity`
        Blackbody temperature.
        If not a Quantity, it is assumed to be in Kelvin.

    Returns
    -------
    flux : `~astropy.units.Quantity`
        Blackbody monochromatic flux in
        :math:`erg \\; cm^{-2} s^{-1} Hz^{-1} sr^{-1}`.

    Raises
    ------
    ValueError
        Invalid temperature.

    ZeroDivisionError
        Wavelength is zero (when converting to frequency).

    

## blackbody_nu#with:u.add_enabled_equivalencies(u.spectral() + u.temperature()) {lead}
Convert to units for calculations, also force double precision

## blackbody_nu#if:np.any(temp < 0) {lead}
Check if input values are physically possible

## blackbody_nu#if:_has_buggy_expm1/assign:boltzm1_nans {lead}
Replace incorrect nan results with infs--any result of 'nan' is
incorrect unless the input (in log_boltz) happened to be nan to begin
with.  (As noted in #4393 ideally this would be replaced by a version
of expm1 that doesn't have this bug, rather than fixing incorrect
results after the fact...)

## blackbody_nu#assign:bb_nu {lead}
Calculate blackbody flux

## blackbody_nu#return {trail}
Add per steradian to output flux unit

## blackbody_lambda {doc}
Like :func:`blackbody_nu` but for :math:`B_{\\lambda}(T)`.

    Parameters
    ----------
    in_x : number, array-like, or `~astropy.units.Quantity`
        Frequency, wavelength, or wave number.
        If not a Quantity, it is assumed to be in Angstrom.

    temperature : number, array-like, or `~astropy.units.Quantity`
        Blackbody temperature.
        If not a Quantity, it is assumed to be in Kelvin.

    Returns
    -------
    flux : `~astropy.units.Quantity`
        Blackbody monochromatic flux in
        :math:`erg \\; cm^{-2} s^{-1} \\mathring{A}^{-1} sr^{-1}`.

    

## blackbody_lambda#assign:bb_nu {trail}
Remove sr for conversion

## blackbody_lambda#return {trail}
Add per steradian to output flux unit
