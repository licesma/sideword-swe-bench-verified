---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _H0units_to_invs {lead~1}
\#############################################################################
Parameters

## _H0units_to_invs {lead~2}
Some conversion constants -- useful to compute them once here and reuse in
the initialization rather than have every object do them.

## _critdens_const {lead}
const in critical density in cgs units (g cm^-3)

## _radian_in_arcsec {lead}
angle conversions

## _a_B_c2 {lead}
Radiation parameter over c^2 in cgs (g cm^-3 K^-4)

## _kB_evK {lead}
Boltzmann constant in eV / K

## _FLRWT {lead}
typing

## FLRW {lead}
\#############################################################################

## FLRW {doc}

    A class describing an isotropic and homogeneous
    (Friedmann-Lemaitre-Robertson-Walker) cosmology.

    This is an abstract base class -- you cannot instantiate examples of this
    class, but must work with one of its subclasses, such as
    :class:`~astropy.cosmology.LambdaCDM` or :class:`~astropy.cosmology.wCDM`.

    Parameters
    ----------
    H0 : float or scalar quantity-like ['frequency']
        Hubble constant at z = 0.  If a float, must be in [km/sec/Mpc].

    Om0 : float
        Omega matter: density of non-relativistic matter in units of the
        critical density at z=0. Note that this does not include massive
        neutrinos.

    Ode0 : float
        Omega dark energy: density of dark energy in units of the critical
        density at z=0.

    Tcmb0 : float or scalar quantity-like ['temperature'], optional
        Temperature of the CMB z=0. If a float, must be in [K]. Default: 0 [K].
        Setting this to zero will turn off both photons and neutrinos
        (even massive ones).

    Neff : float, optional
        Effective number of Neutrino species. Default 3.04.

    m_nu : quantity-like ['energy', 'mass'] or array-like, optional
        Mass of each neutrino species in [eV] (mass-energy equivalency enabled).
        If this is a scalar Quantity, then all neutrino species are assumed to
        have that mass. Otherwise, the mass of each species. The actual number
        of neutrino species (and hence the number of elements of m_nu if it is
        not scalar) must be the floor of Neff. Typically this means you should
        provide three neutrino masses unless you are considering something like
        a sterile neutrino.

    Ob0 : float or None, optional
        Omega baryons: density of baryonic matter in units of the critical
        density at z=0.  If this is set to None (the default), any computation
        that requires its value will raise an exception.

    name : str or None (optional, keyword-only)
        Name for this cosmological object.

    meta : mapping or None (optional, keyword-only)
        Metadata for the cosmology, e.g., a reference.

    Notes
    -----
    Class instances are immutable -- you cannot change the parameters' values.
    That is, all of the above attributes (except meta) are read only.

    For details on how to create performant custom subclasses, see the
    documentation on :ref:`astropy-cosmology-fast-integrals`.
    

## FLRW.__init__#assign:self.H0 {lead}
Assign (and validate) Parameters

## FLRW.__init__#assign:self.m_nu {trail}
(reset later, this is just for unit validation)

## FLRW.__init__#assign:self.Ob0 {trail}
(must be after Om0)

## FLRW._Odm0 {lead}
Derived quantities:
Dark matter density; matter - baryons, if latter is not None.

## FLRW._h {lead}
100 km/s/Mpc * h = H0 (so h is dimensionless)

## FLRW._hubble_distance {lead}
Hubble distance

## FLRW.__init__#assign:H0_s {lead}
H0 in s^-1

## FLRW._hubble_time {lead}
Hubble time

## FLRW.__init__#assign:cd0value {lead}
Critical density at z=0 (grams per cubic cm)

## FLRW._Ogamma0 {lead}
Compute photon density from Tcmb

## FLRW._Tnu0 {lead}
Compute Neutrino temperature:
The constant in front is (4/11)^1/3 -- see any cosmology book for an
explanation -- for example, Weinberg 'Cosmology' p 154 eq (3.1.21).

## FLRW.__init__#if:self._m_nu is None {lead}
Compute neutrino parameters:

## FLRW.__init__#if:self._m_nu is None/else/assign:self._neff_per_nu {lead}
We are going to share Neff between the neutrinos equally. In
detail this is not correct, but it is a standard assumption
because properly calculating it is a) complicated b) depends on
the details of the massive neutrinos (e.g., their weak
interactions, which could be unusual if one is considering
sterile neutrinos).

## FLRW.__init__#if:self._m_nu is None/else/assign:massive {lead}
Now figure out if we have massive neutrinos to deal with, and if
so, get the right number of masses. It is worth keeping track of
massless ones separately (since they are easy to deal with, and a
common use case is to have only one massive neutrino).

## FLRW.__init__#if:self._massivenu {lead}
Compute Neutrino Omega and total relativistic component for massive
neutrinos. We also store a list version, since that is more efficient
to do integrals with (perhaps surprisingly! But small python lists
are more efficient than small NumPy arrays).

## FLRW.__init__#if:self._massivenu {trail}
(`_massivenu` set in `m_nu`)

## FLRW.__init__#if:self._massivenu/else/assign:self._Onu0 {lead}
This case is particularly simple, so do it directly The 0.2271...
is 7/8 (4/11)^(4/3) -- the temperature bit ^4 (blackbody energy
density) times 7/8 for FD vs. BE statistics.

## FLRW._Ok0 {lead}
Compute curvature density

## FLRW._inv_efunc_scalar {lead}
Subclasses should override this reference if they provide
 more efficient scalar versions of inv_efunc.

## FLRW.Ob0#decorator:Ob0.validator {lead}
---------------------------------------------------------------
Parameter details

## FLRW.Ob0 {doc}
Validate baryon density to None or positive float > matter density.

## FLRW.m_nu {doc}
Validate neutrino masses to right value, units, and shape.

        There are no neutrinos if floor(Neff) or Tcmb0 are 0.
        The number of neutrinos must match floor(Neff).
        Neutrino masses cannot be negative.
        

## FLRW.m_nu#if:(nneutrinos := floor(self._Neff)) == 0 or self._Tcmb0.value == 0 {lead}
Check if there are any neutrinos

## FLRW.m_nu#if:(nneutrinos := floor(self._Neff)) == 0 or self._Tcmb0.value == 0/return {trail}
None, regardless of input

## FLRW.m_nu#assign:value {lead}
Validate / set units

## FLRW.m_nu#if:value.shape not in ((), (nneutrinos,)) {lead}
Check values and data shapes

## FLRW.m_nu#if:value.isscalar {lead}
scalar -> array

## FLRW.is_flat#decorator:property {lead}
---------------------------------------------------------------
properties

## FLRW.is_flat {doc}
Return bool; `True` if the cosmology is flat.

## FLRW.Otot0 {doc}
Omega total; the total density/critical density at z=0.

## FLRW.Odm0 {doc}
Omega dark matter; dark matter density/critical density at z=0.

## FLRW.Ok0 {doc}
Omega curvature; the effective curvature density/critical density at z=0.

## FLRW.Tnu0 {doc}

        Temperature of the neutrino background as `~astropy.units.Quantity` at z=0.
        

## FLRW.has_massive_nu {doc}
Does this cosmology have at least one massive neutrino species?

## FLRW.h {doc}
Dimensionless Hubble constant: h = H_0 / 100 [km/sec/Mpc].

## FLRW.hubble_time {doc}
Hubble time as `~astropy.units.Quantity`.

## FLRW.hubble_distance {doc}
Hubble distance as `~astropy.units.Quantity`.

## FLRW.critical_density0 {doc}
Critical density as `~astropy.units.Quantity` at z=0.

## FLRW.Ogamma0 {doc}
Omega gamma; the density/critical density of photons at z=0.

## FLRW.Onu0 {doc}
Omega nu; the density/critical density of neutrinos at z=0.

## FLRW.w#decorator:abstractmethod {lead}
---------------------------------------------------------------

## FLRW.w {doc}
The dark energy equation of state.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        w : ndarray or float
            The dark energy equation of state.
            `float` if scalar input.

        Notes
        -----
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\rho(z)`, where :math:`P(z)` is the pressure at
        redshift z and :math:`\rho(z)` is the density at redshift z, both in
        units where c=1.

        This must be overridden by subclasses.
        

## FLRW.Otot {doc}
The total density parameter at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts.

        Returns
        -------
        Otot : ndarray or float
            The total density relative to the critical density at each redshift.
            Returns float if input scalar.
        

## FLRW.Om {doc}

        Return the density parameter for non-relativistic matter
        at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Om : ndarray or float
            The density of non-relativistic matter relative to the critical
            density at each redshift.
            Returns `float` if the input is scalar.

        Notes
        -----
        This does not include neutrinos, even if non-relativistic at the
        redshift of interest; see `Onu`.
        

## FLRW.Ob {doc}
Return the density parameter for baryonic matter at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Ob : ndarray or float
            The density of baryonic matter relative to the critical density at
            each redshift.
            Returns `float` if the input is scalar.

        Raises
        ------
        ValueError
            If ``Ob0`` is `None`.
        

## FLRW.Odm {doc}
Return the density parameter for dark matter at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Odm : ndarray or float
            The density of non-relativistic dark matter relative to the
            critical density at each redshift.
            Returns `float` if the input is scalar.

        Raises
        ------
        ValueError
            If ``Ob0`` is `None`.

        Notes
        -----
        This does not include neutrinos, even if non-relativistic at the
        redshift of interest.
        

## FLRW.Ok {doc}

        Return the equivalent density parameter for curvature at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Ok : ndarray or float
            The equivalent density parameter for curvature at each redshift.
            Returns `float` if the input is scalar.
        

## FLRW.Ok#if:self._Ok0 == 0 {trail}
Common enough to be worth checking explicitly

## FLRW.Ode {doc}
Return the density parameter for dark energy at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Ode : ndarray or float
            The density of non-relativistic matter relative to the critical
            density at each redshift.
            Returns `float` if the input is scalar.
        

## FLRW.Ode#if:self._Ode0 == 0 {trail}
Common enough to be worth checking explicitly

## FLRW.Ogamma {doc}
Return the density parameter for photons at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Ogamma : ndarray or float
            The energy density of photons relative to the critical density at
            each redshift.
            Returns `float` if the input is scalar.
        

## FLRW.Onu {doc}
Return the density parameter for neutrinos at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Onu : ndarray or float
            The energy density of neutrinos relative to the critical density at
            each redshift. Note that this includes their kinetic energy (if
            they have mass), so it is not equal to the commonly used
            :math:`\sum \frac{m_{\nu}}{94 eV}`, which does not include
            kinetic energy.
            Returns `float` if the input is scalar.
        

## FLRW.Onu#if:self._Onu0 == 0 {trail}
Common enough to be worth checking explicitly

## FLRW.Tcmb {doc}
Return the CMB temperature at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Tcmb : `~astropy.units.Quantity` ['temperature']
            The temperature of the CMB in K.
        

## FLRW.Tnu {doc}
Return the neutrino temperature at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        Tnu : `~astropy.units.Quantity` ['temperature']
            The temperature of the cosmic neutrino background in K.
        

## FLRW.nu_relative_density {doc}
Neutrino density function relative to the energy density in photons.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        f : ndarray or float
            The neutrino density scaling factor relative to the density in
            photons at each redshift.
            Only returns `float` if z is scalar.

        Notes
        -----
        The density in neutrinos is given by

        .. math::

           \rho_{\nu} \left(a\right) = 0.2271 \, N_{eff} \,
           f\left(m_{\nu} a / T_{\nu 0} \right) \,
           \rho_{\gamma} \left( a \right)

        where

        .. math::

           f \left(y\right) = \frac{120}{7 \pi^4}
           \int_0^{\infty} \, dx \frac{x^2 \sqrt{x^2 + y^2}}
           {e^x + 1}

        assuming that all neutrino species have the same mass.
        If they have different masses, a similar term is calculated for each
        one. Note that ``f`` has the asymptotic behavior :math:`f(0) = 1`. This
        method returns :math:`0.2271 f` using an analytical fitting formula
        given in Komatsu et al. 2011, ApJS 192, 18.
        

## FLRW.nu_relative_density#param:self {post}
Note that there is also a scalar-z-only cython implementation of
this in scalar_inv_efuncs.pyx, so if you find a problem in this
you need to update there too.

## FLRW.nu_relative_density#assign:prefac {lead}
See Komatsu et al. 2011, eq 26 and the surrounding discussion
for an explanation of what we are doing here.
However, this is modified to handle multiple neutrino masses
by computing the above for each mass, then summing

## FLRW.nu_relative_density#assign:prefac {trail}
7/8 (4/11)^4/3 -- see any cosmo book

## FLRW.nu_relative_density#assign:z {lead}
The massive and massless contribution must be handled separately
But check for common cases first

## FLRW.nu_relative_density#assign:p {lead}
These are purely fitting constants -- see the Komatsu paper

## FLRW.nu_relative_density#assign:invp {trail}
1.0 / p

## FLRW._w_integrand {doc}
Internal convenience function for w(z) integral (eq. 5 of [1]_).

        Parameters
        ----------
        ln1pz : `~numbers.Number` or scalar ndarray
            Assumes scalar input, since this should only be called inside an
            integral.

        References
        ----------
        .. [1] Linder, E. (2003). Exploring the Expansion History of the
               Universe. Phys. Rev. Lett., 90, 091301.
        

## FLRW.de_density_scale {doc}
Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        I : ndarray or float
            The scaling of the energy density of dark energy with redshift.
            Returns `float` if the input is scalar.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\rho(z) = \rho_0 I`,
        and is given by

        .. math::

           I = \exp \left( 3 \int_{a}^1 \frac{ da^{\prime} }{ a^{\prime} }
                          \left[ 1 + w\left( a^{\prime} \right) \right] \right)

        The actual integral used is rewritten from [1]_ to be in terms of z.

        It will generally helpful for subclasses to overload this method if
        the integral can be done analytically for the particular dark
        energy equation of state that they implement.

        References
        ----------
        .. [1] Linder, E. (2003). Exploring the Expansion History of the
               Universe. Phys. Rev. Lett., 90, 091301.
        

## FLRW.de_density_scale#assign:z {lead}
This allows for an arbitrary w(z) following eq (5) of
Linder 2003, PRL 90, 91301.  The code here evaluates
the integral numerically.  However, most popular
forms of w(z) are designed to make this integral analytic,
so it is probably a good idea for subclasses to overload this
method if an analytic form is available.

## FLRW.de_density_scale#if:not isinstance(z, (Number, np.generic)) {trail}
array/Quantity

## FLRW.de_density_scale#if:not isinstance(z, (Number, np.generic))/else {trail}
scalar

## FLRW.efunc {doc}
Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        E : ndarray or float
            The redshift scaling of the Hubble constant.
            Returns `float` if the input is scalar.
            Defined such that :math:`H(z) = H_0 E(z)`.

        Notes
        -----
        It is not necessary to override this method, but if de_density_scale
        takes a particularly simple form, it may be advantageous to.
        

## FLRW.efunc#assign:zp1 {trail}
(converts z [unit] -> z [dimensionless])

## FLRW.inv_efunc {doc}
Inverse of ``efunc``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        E : ndarray or float
            The redshift scaling of the inverse Hubble constant.
            Returns `float` if the input is scalar.
        

## FLRW.inv_efunc#assign:Or {lead}
Avoid the function overhead by repeating code

## FLRW.inv_efunc#assign:zp1 {trail}
(converts z [unit] -> z [dimensionless])

## FLRW._lookback_time_integrand_scalar {doc}
Integrand of the lookback time (equation 30 of [1]_).

        Parameters
        ----------
        z : float
            Input redshift.

        Returns
        -------
        I : float
            The integrand for the lookback time.

        References
        ----------
        .. [1] Hogg, D. (1999). Distance measures in cosmology, section 11.
               arXiv e-prints, astro-ph/9905116.
        

## FLRW.lookback_time_integrand {doc}
Integrand of the lookback time (equation 30 of [1]_).

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        I : float or array
            The integrand for the lookback time.

        References
        ----------
        .. [1] Hogg, D. (1999). Distance measures in cosmology, section 11.
               arXiv e-prints, astro-ph/9905116.
        

## FLRW._abs_distance_integrand_scalar {doc}
Integrand of the absorption distance [1]_.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        X : float
            The integrand for the absorption distance.

        References
        ----------
        .. [1] Hogg, D. (1999). Distance measures in cosmology, section 11.
               arXiv e-prints, astro-ph/9905116.
        

## FLRW.abs_distance_integrand {doc}
Integrand of the absorption distance [1]_.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        X : float or array
            The integrand for the absorption distance.

        References
        ----------
        .. [1] Hogg, D. (1999). Distance measures in cosmology, section 11.
               arXiv e-prints, astro-ph/9905116.
        

## FLRW.H {doc}
Hubble parameter (km/s/Mpc) at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        H : `~astropy.units.Quantity` ['frequency']
            Hubble parameter at each input redshift.
        

## FLRW.scale_factor {doc}
Scale factor at redshift ``z``.

        The scale factor is defined as :math:`a = 1 / (1 + z)`.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        a : ndarray or float
            Scale factor at each input redshift.
            Returns `float` if the input is scalar.
        

## FLRW.lookback_time {doc}
Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the Universe now
        and the age at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : `~astropy.units.Quantity` ['time']
            Lookback time in Gyr to each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to a lookback time.
        

## FLRW._lookback_time {doc}
Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the Universe now
        and the age at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : `~astropy.units.Quantity` ['time']
            Lookback time in Gyr to each input redshift.
        

## FLRW._integral_lookback_time {doc}
Lookback time to redshift ``z``. Value in units of Hubble time.

        The lookback time is the difference between the age of the Universe now
        and the age at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : float or ndarray
            Lookback time to each input redshift in Hubble time units.
            Returns `float` if input scalar, `~numpy.ndarray` otherwise.
        

## FLRW.lookback_distance {doc}

        The lookback distance is the light travel time distance to a given
        redshift. It is simply c * lookback_time. It may be used to calculate
        the proper distance between two redshifts, e.g. for the mean free path
        to ionizing radiation.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Lookback distance in Mpc
        

## FLRW.age {doc}
Age of the universe in Gyr at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : `~astropy.units.Quantity` ['time']
            The age of the universe in Gyr at each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to an age.
        

## FLRW._age {doc}
Age of the universe in Gyr at redshift ``z``.

        This internal function exists to be re-defined for optimizations.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : `~astropy.units.Quantity` ['time']
            The age of the universe in Gyr at each input redshift.
        

## FLRW._integral_age {doc}
Age of the universe at redshift ``z``. Value in units of Hubble time.

        Calculated using explicit integration.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        t : float or ndarray
            The age of the universe at each input redshift in Hubble time units.
            Returns `float` if input scalar, `~numpy.ndarray` otherwise.

        See Also
        --------
        z_at_value : Find the redshift corresponding to an age.
        

## FLRW.critical_density {doc}
Critical density in grams per cubic cm at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        rho : `~astropy.units.Quantity`
            Critical density in g/cm^3 at each input redshift.
        

## FLRW.comoving_distance {doc}
Comoving line-of-sight distance in Mpc at a given redshift.

        The comoving distance along the line-of-sight between two objects
        remains constant with time for objects in the Hubble flow.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Comoving distance in Mpc to each input redshift.
        

## FLRW._comoving_distance_z1z2 {doc}

        Comoving line-of-sight distance in Mpc between objects at redshifts
        ``z1`` and ``z2``.

        The comoving distance along the line-of-sight between two objects
        remains constant with time for objects in the Hubble flow.

        Parameters
        ----------
        z1, z2 : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Comoving distance in Mpc between each input redshift.
        

## FLRW._integral_comoving_distance_z1z2_scalar {doc}

        Comoving line-of-sight distance between objects at redshifts ``z1`` and
        ``z2``. Value in Mpc.

        The comoving distance along the line-of-sight between two objects
        remains constant with time for objects in the Hubble flow.

        Parameters
        ----------
        z1, z2 : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts.

        Returns
        -------
        d : float or ndarray
            Comoving distance in Mpc between each input redshift.
            Returns `float` if input scalar, `~numpy.ndarray` otherwise.
        

## FLRW._integral_comoving_distance_z1z2 {doc}

        Comoving line-of-sight distance in Mpc between objects at redshifts
        ``z1`` and ``z2``. The comoving distance along the line-of-sight
        between two objects remains constant with time for objects in the
        Hubble flow.

        Parameters
        ----------
        z1, z2 : Quantity-like ['redshift'] or array-like
            Input redshifts.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Comoving distance in Mpc between each input redshift.
        

## FLRW.comoving_transverse_distance {doc}
Comoving transverse distance in Mpc at a given redshift.

        This value is the transverse comoving distance at redshift ``z``
        corresponding to an angular separation of 1 radian. This is the same as
        the comoving distance if :math:`\Omega_k` is zero (as in the current
        concordance Lambda-CDM model).

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Comoving transverse distance in Mpc at each input redshift.

        Notes
        -----
        This quantity is also called the 'proper motion distance' in some texts.
        

## FLRW._comoving_transverse_distance_z1z2 {doc}
Comoving transverse distance in Mpc between two redshifts.

        This value is the transverse comoving distance at redshift ``z2`` as
        seen from redshift ``z1`` corresponding to an angular separation of
        1 radian. This is the same as the comoving distance if :math:`\Omega_k`
        is zero (as in the current concordance Lambda-CDM model).

        Parameters
        ----------
        z1, z2 : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Comoving transverse distance in Mpc between input redshift.

        Notes
        -----
        This quantity is also called the 'proper motion distance' in some texts.
        

## FLRW.angular_diameter_distance {doc}
Angular diameter distance in Mpc at a given redshift.

        This gives the proper (sometimes called 'physical') transverse
        distance corresponding to an angle of 1 radian for an object
        at redshift ``z`` ([1]_, [2]_, [3]_).

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Angular diameter distance in Mpc at each input redshift.

        References
        ----------
        .. [1] Weinberg, 1972, pp 420-424; Weedman, 1986, pp 421-424.
        .. [2] Weedman, D. (1986). Quasar astronomy, pp 65-67.
        .. [3] Peebles, P. (1993). Principles of Physical Cosmology, pp 325-327.
        

## FLRW.luminosity_distance {doc}
Luminosity distance in Mpc at redshift ``z``.

        This is the distance to use when converting between the bolometric flux
        from an object at redshift ``z`` and its bolometric luminosity [1]_.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            Luminosity distance in Mpc at each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to a luminosity distance.

        References
        ----------
        .. [1] Weinberg, 1972, pp 420-424; Weedman, 1986, pp 60-62.
        

## FLRW.angular_diameter_distance_z1z2 {doc}
Angular diameter distance between objects at 2 redshifts.

        Useful for gravitational lensing, for example computing the angular
        diameter distance between a lensed galaxy and the foreground lens.

        Parameters
        ----------
        z1, z2 : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts. For most practical applications such as
            gravitational lensing, ``z2`` should be larger than ``z1``. The
            method will work for ``z2 < z1``; however, this will return
            negative distances.

        Returns
        -------
        d : `~astropy.units.Quantity`
            The angular diameter distance between each input redshift pair.
            Returns scalar if input is scalar, array else-wise.
        

## FLRW.absorption_distance {doc}
Absorption distance at redshift ``z``.

        This is used to calculate the number of objects with some cross section
        of absorption and number density intersecting a sightline per unit
        redshift path ([1]_, [2]_).

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : float or ndarray
            Absorption distance (dimensionless) at each input redshift.
            Returns `float` if input scalar, `~numpy.ndarray` otherwise.

        References
        ----------
        .. [1] Hogg, D. (1999). Distance measures in cosmology, section 11.
               arXiv e-prints, astro-ph/9905116.
        .. [2] Bahcall, John N. and Peebles, P.J.E. 1969, ApJ, 156L, 7B
        

## FLRW.distmod {doc}
Distance modulus at redshift ``z``.

        The distance modulus is defined as the (apparent magnitude - absolute
        magnitude) for an object at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        distmod : `~astropy.units.Quantity` ['length']
            Distance modulus at each input redshift, in magnitudes.

        See Also
        --------
        z_at_value : Find the redshift corresponding to a distance modulus.
        

## FLRW.distmod#assign:val {lead}
Remember that the luminosity distance is in Mpc
Abs is necessary because in certain obscure closed cosmologies
 the distance modulus can be negative -- which is okay because
 it enters as the square.

## FLRW.comoving_volume {doc}
Comoving volume in cubic Mpc at redshift ``z``.

        This is the volume of the universe encompassed by redshifts less than
        ``z``. For the case of :math:`\Omega_k = 0` it is a sphere of radius
        `comoving_distance` but it is less intuitive if :math:`\Omega_k` is not.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        V : `~astropy.units.Quantity`
            Comoving volume in :math:`Mpc^3` at each input redshift.
        

## FLRW.comoving_volume#assign:dh {trail}
.value for speed

## FLRW.differential_comoving_volume {doc}
Differential comoving volume at redshift z.

        Useful for calculating the effective comoving volume.
        For example, allows for integration over a comoving volume that has a
        sensitivity function that changes with redshift. The total comoving
        volume is given by integrating ``differential_comoving_volume`` to
        redshift ``z`` and multiplying by a solid angle.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        dV : `~astropy.units.Quantity`
            Differential comoving volume per redshift per steradian at each
            input redshift.
        

## FLRW.kpc_comoving_per_arcmin {doc}

        Separation in transverse comoving kpc corresponding to an arcminute at
        redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            The distance in comoving kpc corresponding to an arcmin at each
            input redshift.
        

## FLRW.kpc_proper_per_arcmin {doc}

        Separation in transverse proper kpc corresponding to an arcminute at
        redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        d : `~astropy.units.Quantity` ['length']
            The distance in proper kpc corresponding to an arcmin at each input
            redshift.
        

## FLRW.arcsec_per_kpc_comoving {doc}

        Angular separation in arcsec corresponding to a comoving kpc at
        redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        theta : `~astropy.units.Quantity` ['angle']
            The angular separation in arcsec corresponding to a comoving kpc at
            each input redshift.
        

## FLRW.arcsec_per_kpc_proper {doc}

        Angular separation in arcsec corresponding to a proper kpc at redshift
        ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshift.

        Returns
        -------
        theta : `~astropy.units.Quantity` ['angle']
            The angular separation in arcsec corresponding to a proper kpc at
            each input redshift.
        

## FlatFLRWMixin {doc}

    Mixin class for flat FLRW cosmologies. Do NOT instantiate directly.
    Must precede the base class in the multiple-inheritance so that this
    mixin's ``__init__`` proceeds the base class'.
    Note that all instances of ``FlatFLRWMixin`` are flat, but not all
    flat cosmologies are instances of ``FlatFLRWMixin``. As example,
    ``LambdaCDM`` **may** be flat (for the a specific set of parameter values),
    but ``FlatLambdaCDM`` **will** be flat.
    

## FlatFLRWMixin.Ode0#arg:derived {trail}
same as FLRW, but now a derived param.

## FlatFLRWMixin.__init__#call:super().__init__/arg:*args {trail}
guaranteed not to have `Ode0`

## FlatFLRWMixin._Ok0 {lead}
Do some twiddling after the fact to get flatness

## FlatFLRWMixin.nonflat#assign:ba {lead}
Create BoundArgument to handle args versus kwargs.
This also handles all errors from mismatched arguments

## FlatFLRWMixin.nonflat#assign:inst {lead}
Make new instance, respecting args vs kwargs

## FlatFLRWMixin.nonflat#for:n in inst.__all_parameters__ + ("Ok0",) {lead}
Because of machine precision, make sure parameters exactly match

## FlatFLRWMixin.Otot0 {doc}
Omega total; the total density/critical density at z=0.

## FlatFLRWMixin.Otot {doc}
The total density parameter at redshift ``z``.

        Parameters
        ----------
        z : Quantity-like ['redshift'], array-like, or `~numbers.Number`
            Input redshifts.

        Returns
        -------
        Otot : ndarray or float
            Returns float if input scalar. Value of 1.
        
