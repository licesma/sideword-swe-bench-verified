---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __all__ {lead~1}
Originally authored by Andrew Becker (becker@astro.washington.edu),
and modified by Neil Crighton (neilcrighton@gmail.com) and Roban
Kramer (robanhk@gmail.com).

## __all__ {lead~2}
Many of these adapted from Hogg 1999, astro-ph/9905116
and Linder 2003, PRL 90, 91301

## H0units_to_invs {lead~1}
Notes about speeding up integrals:
---------------------------------
 The supplied cosmology classes use a few tricks to speed
 up distance and time integrals.  It is not necessary for
 anyone subclassing FLRW to use these tricks -- but if they
 do, such calculations may be a lot faster.
The first, more basic, idea is that, in many cases, it's a big deal to
 provide explicit formulae for inv_efunc rather than simply
 setting up de_energy_scale -- assuming there is a nice expression.
 As noted above, almost all of the provided classes do this, and
 that template can pretty much be followed directly with the appropriate
 formula changes.
The second, and more advanced, option is to also explicitly
 provide a scalar only version of inv_efunc.  This results in a fairly
 large speedup (>10x in most cases) in the distance and age integrals,
 even if only done in python,  because testing whether the inputs are
 iterable or pure scalars turns out to be rather expensive. To take
 advantage of this, the key thing is to explicitly set the
 instance variables self._inv_efunc_scalar and self._inv_efunc_scalar_args
 in the constructor for the subclass, where the latter are all the
 arguments except z to _inv_efunc_scalar.

 The provided classes do use this optimization, and in fact go
 even further and provide optimizations for no radiation, and for radiation
 with massless neutrinos coded in cython.  Consult the subclasses for
 details, and scalar_inv_efuncs for the details.

 However, the important point is that it is -not- necessary to do this.

## H0units_to_invs {lead~2}
Some conversion constants -- useful to compute them once here
 and reuse in the initialization rather than have every object do them
Note that the call to cgs is actually extremely expensive,
 so we actually skip using the units package directly, and
 hardwire the conversion from mks to cgs. This assumes that constants
 will always return mks by default -- if this is made faster for simple
 cases like this, it should be changed back.
Note that the unit tests should catch it if this happens

## critdens_const {lead}
const in critical density in cgs units (g cm^-3)

## a_B_c2 {lead}
Radiation parameter over c^2 in cgs (g cm^-3 K^-4)

## kB_evK {lead}
Boltzmann constant in eV / K

## Cosmology {doc}
 Placeholder for when a more general Cosmology class is
    implemented. 

## FLRW {doc}
 A class describing an isotropic and homogeneous
    (Friedmann-Lemaitre-Robertson-Walker) cosmology.

    This is an abstract base class -- you can't instantiate
    examples of this class, but must work with one of its
    subclasses such as `LambdaCDM` or `wCDM`.

    Parameters
    ----------

    H0 : float or scalar `~astropy.units.Quantity`
        Hubble constant at z = 0.  If a float, must be in [km/sec/Mpc]

    Om0 : float
        Omega matter: density of non-relativistic matter in units of the
        critical density at z=0.  Note that this does not include
        massive neutrinos.

    Ode0 : float
        Omega dark energy: density of dark energy in units of the critical
        density at z=0.

    Tcmb0 : float or scalar `~astropy.units.Quantity`, optional
        Temperature of the CMB z=0. If a float, must be in [K].
        Default: 0 [K]. Setting this to zero will turn off both photons
        and neutrinos (even massive ones).

    Neff : float, optional
        Effective number of Neutrino species. Default 3.04.

    m_nu : `~astropy.units.Quantity`, optional
        Mass of each neutrino species. If this is a scalar Quantity, then all
        neutrino species are assumed to have that mass. Otherwise, the mass of
        each species. The actual number of neutrino species (and hence the
        number of elements of m_nu if it is not scalar) must be the floor of
        Neff. Typically this means you should provide three neutrino masses
        unless you are considering something like a sterile neutrino.

    Ob0 : float or None, optional
        Omega baryons: density of baryonic matter in units of the critical
        density at z=0.  If this is set to None (the default), any
        computation that requires its value will raise an exception.

    name : str, optional
        Name for this cosmological object.

    Notes
    -----
    Class instances are static -- you can't change the values
    of the parameters.  That is, all of the attributes above are
    read only.
    

## FLRW._Om0 {lead}
all densities are in units of the critical density

## FLRW._Tcmb0 {lead}
Tcmb may have units

## FLRW._H0 {lead}
Hubble parameter at z=0, km/s/Mpc

## FLRW._h {lead}
100 km/s/Mpc * h = H0 (so h is dimensionless)

## FLRW._hubble_distance {lead}
Hubble distance

## FLRW.__init__#assign:H0_s {lead}
H0 in s^-1; don't use units for speed

## FLRW._hubble_time {lead}
Hubble time; again, avoiding units package for speed

## FLRW.__init__#assign:cd0value {lead}
critical density at z=0 (grams per cubic cm)

## FLRW._nneutrinos {lead}
Load up neutrino masses.  Note: in Py2.x, floor is floating

## FLRW._massivenu {lead}
We are going to share Neff between the neutrinos equally.
In detail this is not correct, but it is a standard assumption
because properly calculating it is a) complicated b) depends
on the details of the massive neutrinos (e.g., their weak
interactions, which could be unusual if one is considering sterile
neutrinos)

## FLRW.__init__#if:self._nneutrinos > 0 and self._Tcmb0.value > 0/if:not isinstance(m_nu, u.Quantity) {lead}
We can't use the u.Quantity constructor as we do above
because it doesn't understand equivalencies

## FLRW.__init__#if:self._nneutrinos > 0 and self._Tcmb0.value > 0/if:m_nu.isscalar {lead}
Now, figure out if we have massive neutrinos to deal with,
and, if so, get the right number of masses
It is worth the effort to keep track of massless ones separately
(since they are quite easy to deal with, and a common use case
is to set only one neutrino to have mass)

## FLRW.__init__#if:self._nneutrinos > 0 and self._Tcmb0.value > 0/if:m_nu.isscalar/if:m_nu.value == 0 {lead}
Assume all neutrinos have the same mass

## FLRW.__init__#if:self._nneutrinos > 0 and self._Tcmb0.value > 0/if:m_nu.isscalar/else/if:m_nu.value.min() < 0 {lead}
Make sure we have the right number of masses
-unless- they are massless, in which case we cheat a little

## FLRW.__init__#if:self._nneutrinos > 0 and self._Tcmb0.value > 0/if:m_nu.isscalar/else/if:m_nu.value.max() == 0/else/assign:self._nmasslessnu {lead}
Segregate out the massless ones

## FLRW.__init__#if:self._Tcmb0.value > 0 {lead}
Compute photon density, Tcmb, neutrino parameters
Tcmb0=0 removes both photons and neutrinos, is handled
as a special case for efficiency

## FLRW._Ogamma0 {lead}
Compute photon density from Tcmb

## FLRW._Tnu0 {lead}
Compute Neutrino temperature
The constant in front is (4/11)^1/3 -- see any
 cosmology book for an explanation -- for example,
 Weinberg 'Cosmology' p 154 eq (3.1.21)

## FLRW.__init__#if:self._Tcmb0.value > 0/if:self._massivenu {lead}
Compute Neutrino Omega and total relativistic component
for massive neutrinos.  We also store a list version,
since that is more efficient to do integrals with (perhaps
surprisingly!  But small python lists are more efficient
than small numpy arrays).

## FLRW.__init__#if:self._Tcmb0.value > 0/if:self._massivenu/else/assign:self._Onu0 {lead}
This case is particularly simple, so do it directly
The 0.2271... is 7/8 (4/11)^(4/3) -- the temperature
bit ^4 (blackbody energy density) times 7/8 for
FD vs. BE statistics.

## FLRW._Ok0 {lead}
Compute curvature density

## FLRW._inv_efunc_scalar {lead}
Subclasses should override this reference if they provide
 more efficient scalar versions of inv_efunc.

## FLRW._namelead {doc}
 Helper function for constructing __repr__

## FLRW.H0#decorator:property {lead}
Set up a set of properties for H0, Om0, Ode0, Ok0, etc. for user access.
Note that we don't let these be set (so, obj.Om0 = value fails)

## FLRW.H0 {doc}
 Return the Hubble constant as an `~astropy.units.Quantity` at z=0

## FLRW.Om0 {doc}
 Omega matter; matter density/critical density at z=0

## FLRW.Ode0 {doc}
 Omega dark energy; dark energy density/critical density at z=0

## FLRW.Ob0 {doc}
 Omega baryon; baryonic matter density/critical density at z=0

## FLRW.Odm0 {doc}
 Omega dark matter; dark matter density/critical density at z=0

## FLRW.Ok0 {doc}
 Omega curvature; the effective curvature density/critical density
        at z=0

## FLRW.Tcmb0 {doc}
 Temperature of the CMB as `~astropy.units.Quantity` at z=0

## FLRW.Tnu0 {doc}
 Temperature of the neutrino background as `~astropy.units.Quantity` at z=0

## FLRW.Neff {doc}
 Number of effective neutrino species

## FLRW.has_massive_nu {doc}
 Does this cosmology have at least one massive neutrino species?

## FLRW.m_nu {doc}
 Mass of neutrino species

## FLRW.m_nu#if:not self._massivenu/return {lead}
Only massless

## FLRW.m_nu#if:self._nmasslessnu == 0/return {lead}
Only massive

## FLRW.m_nu#assign:numass {lead}
A mix -- the most complicated case

## FLRW.h {doc}
 Dimensionless Hubble constant: h = H_0 / 100 [km/sec/Mpc]

## FLRW.hubble_time {doc}
 Hubble time as `~astropy.units.Quantity`

## FLRW.hubble_distance {doc}
 Hubble distance as `~astropy.units.Quantity`

## FLRW.critical_density0 {doc}
 Critical density as `~astropy.units.Quantity` at z=0

## FLRW.Ogamma0 {doc}
 Omega gamma; the density/critical density of photons at z=0

## FLRW.Onu0 {doc}
 Omega nu; the density/critical density of neutrinos at z=0

## FLRW.clone#if:len(kwargs) == 0 {lead}
Quick return check, taking advantage of the
immutability of cosmological objects

## FLRW.clone#assign:arglist {lead}
Get constructor arguments

## FLRW.clone#assign:argdict {lead}
Build the dictionary of values used to construct this
 object.  This -assumes- every argument to __init__ has a
 property.  This is true of all the classes we provide, but
 maybe a user won't do that.  So at least try to have a useful
 error message.

## FLRW.clone#for:arg in arglist/try/except:AttributeError/assign:errstr {lead}
We didn't find a property -- complain usefully

## FLRW.clone#for:newarg in kwargs {lead}
Now substitute in new arguments

## FLRW.w {doc}
 The dark energy equation of state.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        -----
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.

        This must be overridden by subclasses.
        

## FLRW.Om {doc}
 Return the density parameter for non-relativistic matter
        at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Om : ndarray, or float if input scalar
          The density of non-relativistic matter relative to the critical
          density at each redshift.

        Notes
        -----
        This does not include neutrinos, even if non-relativistic
        at the redshift of interest; see `Onu`.
        

## FLRW.Ob {doc}
 Return the density parameter for baryonic matter at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Ob : ndarray, or float if input scalar
          The density of baryonic matter relative to the critical density at
          each redshift.

        Raises
        ------
        ValueError
          If Ob0 is None.
        

## FLRW.Odm {doc}
 Return the density parameter for dark matter at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Odm : ndarray, or float if input scalar
          The density of non-relativistic dark matter relative to the critical
          density at each redshift.

        Raises
        ------
        ValueError
          If Ob0 is None.
        Notes
        -----
        This does not include neutrinos, even if non-relativistic
        at the redshift of interest.
        

## FLRW.Ok {doc}
 Return the equivalent density parameter for curvature
        at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Ok : ndarray, or float if input scalar
          The equivalent density parameter for curvature at each redshift.
        

## FLRW.Ok#if:isiterable(z)/if:self._Ok0 == 0 {lead}
Common enough case to be worth checking explicitly

## FLRW.Ode {doc}
 Return the density parameter for dark energy at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Ode : ndarray, or float if input scalar
          The density of non-relativistic matter relative to the critical
          density at each redshift.
        

## FLRW.Ode#if:isiterable(z)/if:self._Ode0 == 0 {lead}
Common case worth checking

## FLRW.Ogamma {doc}
 Return the density parameter for photons at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Ogamma : ndarray, or float if input scalar
          The energy density of photons relative to the critical
          density at each redshift.
        

## FLRW.Onu {doc}
 Return the density parameter for neutrinos at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Onu : ndarray, or float if input scalar
          The energy density of neutrinos relative to the critical
          density at each redshift.  Note that this includes their
          kinetic energy (if they have mass), so it is not equal to
          the commonly used :math:`\\sum \\frac{m_{\\nu}}{94 eV}`,
          which does not include kinetic energy.
        

## FLRW.Tcmb {doc}
 Return the CMB temperature at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Tcmb : `~astropy.units.Quantity`
          The temperature of the CMB in K.
        

## FLRW.Tnu {doc}
 Return the neutrino temperature at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        Tnu : `~astropy.units.Quantity`
          The temperature of the cosmic neutrino background in K.
        

## FLRW.nu_relative_density {doc}
 Neutrino density function relative to the energy density in
        photons.

        Parameters
        ----------
        z : array like
           Redshift

        Returns
        -------
         f : ndarray, or float if z is scalar
           The neutrino density scaling factor relative to the density
           in photons at each redshift

        Notes
        -----
        The density in neutrinos is given by

        .. math::

          \\rho_{\\nu} \\left(a\\right) = 0.2271 \\, N_{eff} \\,
          f\\left(m_{\\nu} a / T_{\\nu 0} \\right) \\,
          \\rho_{\\gamma} \\left( a \\right)

        where

        .. math::

          f \\left(y\\right) = \\frac{120}{7 \\pi^4}
          \\int_0^{\\infty} \\, dx \\frac{x^2 \\sqrt{x^2 + y^2}}
          {e^x + 1}

        assuming that all neutrino species have the same mass.
        If they have different masses, a similar term is calculated
        for each one. Note that f has the asymptotic behavior :math:`f(0) = 1`.
        This method returns :math:`0.2271 f` using an
        analytical fitting formula given in Komatsu et al. 2011, ApJS 192, 18.
        

## FLRW.nu_relative_density#assign:prefac {lead~1}
Note that there is also a scalar-z-only cython implementation of
this in scalar_inv_efuncs.pyx, so if you find a problem in this
you need to update there too.

## FLRW.nu_relative_density#assign:prefac {lead~2}
See Komatsu et al. 2011, eq 26 and the surrounding discussion
for an explanation of what we are doing here.
However, this is modified to handle multiple neutrino masses
by computing the above for each mass, then summing

## FLRW.nu_relative_density#assign:prefac {trail}
7/8 (4/11)^4/3 -- see any cosmo book

## FLRW.nu_relative_density#if:not self._massivenu {lead}
The massive and massless contribution must be handled separately
But check for common cases first

## FLRW.nu_relative_density#assign:p {lead}
These are purely fitting constants -- see the Komatsu paper

## FLRW.nu_relative_density#assign:invp {trail}
1.0 / p

## FLRW._w_integrand {doc}
 Internal convenience function for w(z) integral.

## FLRW._w_integrand#assign:z {lead}
See Linder 2003, PRL 90, 91301 eq (5)
Assumes scalar input, since this should only be called
inside an integral

## FLRW.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\rho(z) = \rho_0 I`,
        and is given by

        .. math::

            I = \exp \left( 3 \int_{a}^1 \frac{ da^{\prime} }{ a^{\prime} }
            \left[ 1 + w\left( a^{\prime} \right) \right] \right)

        It will generally helpful for subclasses to overload this method if
        the integral can be done analytically for the particular dark
        energy equation of state that they implement.
        

## FLRW.de_density_scale#import:scipy.integrate {lead}
This allows for an arbitrary w(z) following eq (5) of
Linder 2003, PRL 90, 91301.  The code here evaluates
the integral numerically.  However, most popular
forms of w(z) are designed to make this integral analytic,
so it is probably a good idea for subclasses to overload this
method if an analytic form is available.

The integral we actually use (the one given in Linder)
is rewritten in terms of z, so looks slightly different than the
one in the documentation string, but it's the same thing.

## FLRW.efunc {doc}
 Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H(z) = H_0 E`.

        It is not necessary to override this method, but if de_density_scale
        takes a particularly simple form, it may be advantageous to.
        

## FLRW.inv_efunc {doc}
Inverse of efunc.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the inverse Hubble constant.
        

## FLRW.inv_efunc#if:isiterable(z) {lead}
Avoid the function overhead by repeating code

## FLRW._lookback_time_integrand_scalar {doc}
 Integrand of the lookback time.

        Parameters
        ----------
        z : float
          Input redshift.

        Returns
        -------
        I : float
          The integrand for the lookback time

        References
        ----------
        Eqn 30 from Hogg 1999.
        

## FLRW.lookback_time_integrand {doc}
 Integrand of the lookback time.

        Parameters
        ----------
        z : float or array-like
          Input redshift.

        Returns
        -------
        I : float or array
          The integrand for the lookback time

        References
        ----------
        Eqn 30 from Hogg 1999.
        

## FLRW._abs_distance_integrand_scalar {doc}
 Integrand of the absorption distance.

        Parameters
        ----------
        z : float
          Input redshift.

        Returns
        -------
        X : float
          The integrand for the absorption distance

        References
        ----------
        See Hogg 1999 section 11.
        

## FLRW.abs_distance_integrand {doc}
 Integrand of the absorption distance.

        Parameters
        ----------
        z : float or array
          Input redshift.

        Returns
        -------
        X : float or array
          The integrand for the absorption distance

        References
        ----------
        See Hogg 1999 section 11.
        

## FLRW.H {doc}
 Hubble parameter (km/s/Mpc) at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        H : `~astropy.units.Quantity`
          Hubble parameter at each input redshift.
        

## FLRW.scale_factor {doc}
 Scale factor at redshift ``z``.

        The scale factor is defined as :math:`a = 1 / (1 + z)`.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        a : ndarray, or float if input scalar
          Scale factor at each input redshift.
        

## FLRW.lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to a lookback time.
        

## FLRW._lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.
        

## FLRW._integral_lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.
        

## FLRW.lookback_distance {doc}

        The lookback distance is the light travel time distance to a given
        redshift. It is simply c * lookback_time.  It may be used to calculate
        the proper distance between two redshifts, e.g. for the mean free path
        to ionizing radiation.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        d : `~astropy.units.Quantity`
          Lookback distance in Mpc
        

## FLRW.age {doc}
 Age of the universe in Gyr at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to an age.
        

## FLRW._age {doc}
 Age of the universe in Gyr at redshift ``z``.

        This internal function exists to be re-defined for optimizations.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.
        

## FLRW._integral_age {doc}
 Age of the universe in Gyr at redshift ``z``.

        Calculated using explicit integration.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to an age.
        

## FLRW.critical_density {doc}
 Critical density in grams per cubic cm at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        rho : `~astropy.units.Quantity`
          Critical density in g/cm^3 at each input redshift.
        

## FLRW.comoving_distance {doc}
 Comoving line-of-sight distance in Mpc at a given
        redshift.

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc to each input redshift.
        

## FLRW._comoving_distance_z1z2 {doc}
 Comoving line-of-sight distance in Mpc between objects at
        redshifts z1 and z2.

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc between each input redshift.
        

## FLRW._integral_comoving_distance_z1z2 {doc}
 Comoving line-of-sight distance in Mpc between objects at
        redshifts z1 and z2.

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc between each input redshift.
        

## FLRW.comoving_transverse_distance {doc}
 Comoving transverse distance in Mpc at a given redshift.

        This value is the transverse comoving distance at redshift ``z``
        corresponding to an angular separation of 1 radian. This is
        the same as the comoving distance if omega_k is zero (as in
        the current concordance lambda CDM model).

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving transverse distance in Mpc at each input redshift.

        Notes
        -----
        This quantity also called the 'proper motion distance' in some
        texts.
        

## FLRW._comoving_transverse_distance_z1z2 {doc}
Comoving transverse distance in Mpc between two redshifts.

        This value is the transverse comoving distance at redshift
        ``z2`` as seen from redshift ``z1`` corresponding to an
        angular separation of 1 radian. This is the same as the
        comoving distance if omega_k is zero (as in the current
        concordance lambda CDM model).

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving transverse distance in Mpc between input redshift.

        Notes
        -----
        This quantity is also called the 'proper motion distance' in
        some texts.

        

## FLRW.angular_diameter_distance {doc}
 Angular diameter distance in Mpc at a given redshift.

        This gives the proper (sometimes called 'physical') transverse
        distance corresponding to an angle of 1 radian for an object
        at redshift ``z``.

        Weinberg, 1972, pp 421-424; Weedman, 1986, pp 65-67; Peebles,
        1993, pp 325-327.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Angular diameter distance in Mpc at each input redshift.
        

## FLRW.luminosity_distance {doc}
 Luminosity distance in Mpc at redshift ``z``.

        This is the distance to use when converting between the
        bolometric flux from an object at redshift ``z`` and its
        bolometric luminosity.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Luminosity distance in Mpc at each input redshift.

        See Also
        --------
        z_at_value : Find the redshift corresponding to a luminosity distance.

        References
        ----------
        Weinberg, 1972, pp 420-424; Weedman, 1986, pp 60-62.
        

## FLRW.angular_diameter_distance_z1z2 {doc}
 Angular diameter distance between objects at 2 redshifts.
        Useful for gravitational lensing.

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts. z2 must be large than z1.

        Returns
        -------
        d : `~astropy.units.Quantity`, shape (N,) or single if input scalar
          The angular diameter distance between each input redshift
          pair.

        

## FLRW.absorption_distance {doc}
 Absorption distance at redshift ``z``.

        This is used to calculate the number of objects with some
        cross section of absorption and number density intersecting a
        sightline per unit redshift path.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : float or ndarray
          Absorption distance (dimensionless) at each input redshift.

        References
        ----------
        Hogg 1999 Section 11. (astro-ph/9905116)
        Bahcall, John N. and Peebles, P.J.E. 1969, ApJ, 156L, 7B
        

## FLRW.distmod {doc}
 Distance modulus at redshift ``z``.

        The distance modulus is defined as the (apparent magnitude -
        absolute magnitude) for an object at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        distmod : `~astropy.units.Quantity`
          Distance modulus at each input redshift, in magnitudes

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

        This is the volume of the universe encompassed by redshifts less
        than ``z``. For the case of omega_k = 0 it is a sphere of radius
        `comoving_distance` but it is less intuitive
        if omega_k is not 0.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        V : `~astropy.units.Quantity`
          Comoving volume in :math:`Mpc^3` at each input redshift.
        

## FLRW.comoving_volume#assign:dh {trail}
.value for speed

## FLRW.differential_comoving_volume {doc}
Differential comoving volume at redshift z.

        Useful for calculating the effective comoving volume.
        For example, allows for integration over a comoving volume
        that has a sensitivity function that changes with redshift.
        The total comoving volume is given by integrating
        differential_comoving_volume to redshift z
        and multiplying by a solid angle.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        dV : `~astropy.units.Quantity`
          Differential comoving volume per redshift per steradian at
          each input redshift.

## FLRW.kpc_comoving_per_arcmin {doc}
 Separation in transverse comoving kpc corresponding to an
        arcminute at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          The distance in comoving kpc corresponding to an arcmin at each
          input redshift.
        

## FLRW.kpc_proper_per_arcmin {doc}
 Separation in transverse proper kpc corresponding to an
        arcminute at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          The distance in proper kpc corresponding to an arcmin at each
          input redshift.
        

## FLRW.arcsec_per_kpc_comoving {doc}
 Angular separation in arcsec corresponding to a comoving kpc
        at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        theta : `~astropy.units.Quantity`
          The angular separation in arcsec corresponding to a comoving kpc
          at each input redshift.
        

## FLRW.arcsec_per_kpc_proper {doc}
 Angular separation in arcsec corresponding to a proper kpc at
        redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        theta : `~astropy.units.Quantity`
          The angular separation in arcsec corresponding to a proper kpc
          at each input redshift.
        

## LambdaCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## LambdaCDM.w {doc}
Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        ------
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.  Here this is
        :math:`w(z) = -1`.
        

## LambdaCDM.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\\rho(z) = \\rho_0 I`,
        and in this case is given by :math:`I = 1`.
        

## LambdaCDM.efunc {doc}
 Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H(z) = H_0 E`.
        

## LambdaCDM.efunc#assign:Om0, Ode0, Ok0 {lead}
We override this because it takes a particularly simple
form for a cosmological constant

## LambdaCDM.inv_efunc {doc}
 Function used to calculate :math:`\frac{1}{H_z}`.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The inverse redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H_z = H_0 /
        E`.
        

## FlatLambdaCDM._Ode0 {lead}
Do some twiddling after the fact to get flatness

## FlatLambdaCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## FlatLambdaCDM.__init__#if:self._Tcmb0.value == 0/if:self._Om0 == 0 {lead}
Call out Om0=1 (Einstein-de Sitter) and Om0=0 (de Sitter) cases.
The dS case is required because the hypergeometric case
   for Omega_M=0 would lead to an infinity in its argument.
The EdS case is three times faster than the hypergeometric.

## FlatLambdaCDM._dS_comoving_distance_z1z2 {doc}
 Comoving line-of-sight distance in Mpc between objects at redshifts
        z1 and z2 in a flat, Omega_Lambda=1 cosmology (de Sitter).

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        The de Sitter case has an analytic solution.

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc between each input redshift.
        

## FlatLambdaCDM._EdS_comoving_distance_z1z2 {doc}
 Comoving line-of-sight distance in Mpc between objects at redshifts
        z1 and z2 in a flat, Omega_M=1 cosmology (Einstein - de Sitter).

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        For OM=1, Omega_rad=0 the comoving distance has an analytic solution.

        Parameters
        ----------
        z1, z2 : array-like, shape (N,)
          Input redshifts.  Must be 1D or scalar.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc between each input redshift.
        

## FlatLambdaCDM._hypergeometric_comoving_distance_z1z2 {doc}
 Comoving line-of-sight distance in Mpc between objects at
        redshifts z1 and z2.

        The comoving distance along the line-of-sight between two
        objects remains constant with time for objects in the Hubble
        flow.

        For Omega_radiation = 0 the comoving distance can be directly calculated
        as a hypergeometric function.
        Equation here taken from
            Baes, Camps, Van De Putte, 2017, MNRAS, 468, 927.

        Parameters
        ----------
        z1, z2 : array-like
          Input redshifts.

        Returns
        -------
        d : `~astropy.units.Quantity`
          Comoving distance in Mpc between each input redshift.
        

## FlatLambdaCDM._hypergeometric_comoving_distance_z1z2#assign:prefactor {lead}
Use np.sqrt here to handle negative s (Om0>1).

## FlatLambdaCDM._T_hypergeometric {doc}
 Compute T_hypergeometric(x) using Gauss Hypergeometric function 2F1

        T(x) = 2 \\sqrt(x) _{2}F_{1} \\left(\\frac{1}{6}, \\frac{1}{2}; \\frac{7}{6}; -x^3)

        Note:
        The scipy.special.hyp2f1 code already implements the hypergeometric
        transformation suggested by
            Baes, Camps, Van De Putte, 2017, MNRAS, 468, 927.
        for use in actual numerical evaulations.

        

## FlatLambdaCDM._dS_age {doc}
 Age of the universe in Gyr at redshift ``z``.

        The age of a de Sitter Universe is infinite.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.
        

## FlatLambdaCDM._EdS_age {doc}
 Age of the universe in Gyr at redshift ``z``.

        For Omega_radiation = 0 (T_CMB = 0; massless neutrinos)
        the age can be directly calculated as an elliptic integral.
        See, e.g.,
            Thomas and Kantowski, arXiv:0003463

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.
        

## FlatLambdaCDM._analytic_age {doc}
 Age of the universe in Gyr at redshift ``z``.

        For Omega_radiation = 0 (T_CMB = 0; massless neutrinos)
        the age can be directly calculated as an elliptic integral.
        See, e.g.,
            Thomas and Kantowski, arXiv:0003463

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        t : `~astropy.units.Quantity`
          The age of the universe in Gyr at each input redshift.
        

## FlatLambdaCDM._analytic_age#assign:prefactor {lead}
Use np.sqrt, np.arcsinh instead of math.sqrt, math.asinh
to handle properly the complex numbers for 1 - Om0 < 0

## FlatLambdaCDM._EdS_lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        For Omega_radiation = 0 (T_CMB = 0; massless neutrinos)
        the age can be directly calculated as an elliptic integral.
        The lookback time is here calculated based on the age(0) - age(z)

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.
        

## FlatLambdaCDM._dS_lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        For Omega_radiation = 0 (T_CMB = 0; massless neutrinos)
        the age can be directly calculated.
        a = exp(H * t)   where t=0 at z=0
        t = (1/H) (ln 1 - ln a) = (1/H) (0 - ln (1/(1+z))) = (1/H) ln(1+z)

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.
        

## FlatLambdaCDM._analytic_lookback_time {doc}
 Lookback time in Gyr to redshift ``z``.

        The lookback time is the difference between the age of the
        Universe now and the age at redshift ``z``.

        For Omega_radiation = 0 (T_CMB = 0; massless neutrinos)
        the age can be directly calculated.
        The lookback time is here calculated based on the age(0) - age(z)

        Parameters
        ----------
        z : array-like
          Input redshifts.  Must be 1D or scalar

        Returns
        -------
        t : `~astropy.units.Quantity`
          Lookback time in Gyr to each input redshift.
        

## FlatLambdaCDM.efunc {doc}
 Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H(z) = H_0 E`.
        

## FlatLambdaCDM.efunc#assign:Om0, Ode0 {lead}
We override this because it takes a particularly simple
form for a cosmological constant

## FlatLambdaCDM.inv_efunc {doc}
Function used to calculate :math:`\frac{1}{H_z}`.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The inverse redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H_z = H_0 / E`.
        

## wCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## wCDM.w0 {doc}
 Dark energy equation of state

## wCDM.w {doc}
Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        ------
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.  Here this is
        :math:`w(z) = w_0`.
        

## wCDM.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\\rho(z) = \\rho_0 I`,
        and in this case is given by
        :math:`I = \\left(1 + z\\right)^{3\\left(1 + w_0\\right)}`
        

## wCDM.efunc {doc}
 Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H(z) = H_0 E`.
        

## wCDM.inv_efunc {doc}
 Function used to calculate :math:`\frac{1}{H_z}`.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The inverse redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H_z = H_0 / E`.
        

## FlatwCDM._Ode0 {lead}
Do some twiddling after the fact to get flatness

## FlatwCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## FlatwCDM.efunc {doc}
 Function used to calculate H(z), the Hubble parameter.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H(z) = H_0 E`.
        

## FlatwCDM.inv_efunc {doc}
 Function used to calculate :math:`\frac{1}{H_z}`.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        E : ndarray, or float if input scalar
          The inverse redshift scaling of the Hubble constant.

        Notes
        -----
        The return value, E, is defined such that :math:`H_z = H_0 / E`.
        

## w0waCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## w0waCDM.w0 {doc}
 Dark energy equation of state at z=0

## w0waCDM.wa {doc}
 Negative derivative of dark energy equation of state w.r.t. a

## w0waCDM.w {doc}
Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        ------
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.  Here this is
        :math:`w(z) = w_0 + w_a (1 - a) = w_0 + w_a \\frac{z}{1+z}`.
        

## w0waCDM.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\\rho(z) = \\rho_0 I`,
        and in this case is given by

        .. math::

          I = \left(1 + z\right)^{3 \left(1 + w_0 + w_a\right)}
          \exp \left(-3 w_a \frac{z}{1+z}\right)

        

## Flatw0waCDM._Ode0 {lead}
Do some twiddling after the fact to get flatness

## Flatw0waCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## wpwaCDM.__init__#assign:apiv {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## wpwaCDM.wp {doc}
 Dark energy equation of state at the pivot redshift zp

## wpwaCDM.wa {doc}
 Negative derivative of dark energy equation of state w.r.t. a

## wpwaCDM.zp {doc}
 The pivot redshift, where w(z) = wp

## wpwaCDM.w {doc}
Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        ------
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.  Here this is
        :math:`w(z) = w_p + w_a (a_p - a)` where :math:`a = 1/1+z`
        and :math:`a_p = 1 / 1 + z_p`.
        

## wpwaCDM.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\\rho(z) = \\rho_0 I`,
        and in this case is given by

        .. math::

          a_p = \frac{1}{1 + z_p}

          I = \left(1 + z\right)^{3 \left(1 + w_p + a_p w_a\right)}
          \exp \left(-3 w_a \frac{z}{1+z}\right)
        

## w0wzCDM.__init__#if:self._Tcmb0.value == 0 {lead}
Please see "Notes about speeding up integrals" for discussion
about what is being done here.

## w0wzCDM.w0 {doc}
 Dark energy equation of state at z=0

## w0wzCDM.wz {doc}
 Derivative of the dark energy equation of state w.r.t. z

## w0wzCDM.w {doc}
Returns dark energy equation of state at redshift ``z``.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        w : ndarray, or float if input scalar
          The dark energy equation of state

        Notes
        ------
        The dark energy equation of state is defined as
        :math:`w(z) = P(z)/\\rho(z)`, where :math:`P(z)` is the
        pressure at redshift z and :math:`\\rho(z)` is the density
        at redshift z, both in units where c=1.  Here this is given by
        :math:`w(z) = w_0 + w_z z`.
        

## w0wzCDM.de_density_scale {doc}
 Evaluates the redshift dependence of the dark energy density.

        Parameters
        ----------
        z : array-like
          Input redshifts.

        Returns
        -------
        I : ndarray, or float if input scalar
          The scaling of the energy density of dark energy with redshift.

        Notes
        -----
        The scaling factor, I, is defined by :math:`\\rho(z) = \\rho_0 I`,
        and in this case is given by

        .. math::

          I = \left(1 + z\right)^{3 \left(1 + w_0 - w_z\right)}
          \exp \left(-3 w_z z\right)
        

## _float_or_none {doc}
 Helper function to format a variable that can be a float or None

## vectorize_if_needed {doc}
 Helper function to vectorize functions on array inputs

## <module>#for:key in parameters.available {lead}
Pre-defined cosmologies. This loops over the parameter sets in the
parameters module and creates a LambdaCDM or FlatLambdaCDM instance
with the same name as the parameter set in the current module's namespace.
Note this assumes all the cosmologies in parameters are LambdaCDM,
which is true at least as of this writing.

## <module>#del:key, par, cosmo {lead}
don't leave these variables floating around in the namespace

## default_cosmology {lead}
\########################################################################
The science state below contains the current cosmology.
\########################################################################

## default_cosmology.get_cosmology_from_string {doc}
 Return a cosmology instance from a string.
        
