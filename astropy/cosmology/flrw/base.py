
from __future__ import annotations

import warnings
from abc import abstractmethod
from math import exp, floor, log, pi, sqrt
from numbers import Number
from typing import TYPE_CHECKING, Any, TypeVar

import numpy as np
from numpy import inf, sin

import astropy.constants as const
import astropy.units as u
from astropy.cosmology.core import Cosmology, FlatCosmologyMixin
from astropy.cosmology.parameter import (
    Parameter,
    _validate_non_negative,
    _validate_with_unit,
)
from astropy.cosmology.utils import aszarr, vectorize_redshift_method
from astropy.utils.compat.optional_deps import HAS_SCIPY
from astropy.utils.decorators import lazyproperty
from astropy.utils.exceptions import AstropyUserWarning

__all__ = ["FLRW", "FlatFLRWMixin"]

__doctest_requires__ = {"*": ["scipy"]}


if TYPE_CHECKING:
    from collections.abc import Mapping

# isort: split
if HAS_SCIPY:
    from scipy.integrate import quad
else:

    def quad(*args, **kwargs):
        raise ModuleNotFoundError("No module named 'scipy.integrate'")



_H0units_to_invs = (u.km / (u.s * u.Mpc)).to(1.0 / u.s)
_sec_to_Gyr = u.s.to(u.Gyr)
_critdens_const = (3 / (8 * pi * const.G)).cgs.value
_radian_in_arcsec = (1 * u.rad).to(u.arcsec)
_radian_in_arcmin = (1 * u.rad).to(u.arcmin)
_a_B_c2 = (4 * const.sigma_sb / const.c**3).cgs.value
_kB_evK = const.k_B.to(u.eV / u.K)


_FLRWT = TypeVar("_FLRWT", bound="FLRW")
_FlatFLRWMixinT = TypeVar("_FlatFLRWMixinT", bound="FlatFLRWMixin")



class FLRW(Cosmology):

    H0 = Parameter(
        doc="Hubble constant as an `~astropy.units.Quantity` at z=0.",
        unit="km/(s Mpc)",
        fvalidate="scalar",
    )
    Om0 = Parameter(
        doc="Omega matter; matter density/critical density at z=0.",
        fvalidate="non-negative",
    )
    Ode0 = Parameter(
        doc="Omega dark energy; dark energy density/critical density at z=0.",
        fvalidate="float",
    )
    Tcmb0 = Parameter(
        doc="Temperature of the CMB as `~astropy.units.Quantity` at z=0.",
        unit="Kelvin",
        fvalidate="scalar",
    )
    Neff = Parameter(
        doc="Number of effective neutrino species.", fvalidate="non-negative"
    )
    m_nu = Parameter(
        doc="Mass of neutrino species.", unit="eV", equivalencies=u.mass_energy()
    )
    Ob0 = Parameter(
        doc="Omega baryon; baryonic matter density/critical density at z=0."
    )

    def __init__(
        self,
        H0,
        Om0,
        Ode0,
        Tcmb0=0.0 * u.K,
        Neff=3.04,
        m_nu=0.0 * u.eV,
        Ob0=None,
        *,
        name=None,
        meta=None,
    ):
        super().__init__(name=name, meta=meta)

        self.H0 = H0
        self.Om0 = Om0
        self.Ode0 = Ode0
        self.Tcmb0 = Tcmb0
        self.Neff = Neff
        self.m_nu = m_nu
        self.Ob0 = Ob0

        self._Odm0 = None if Ob0 is None else (self._Om0 - self._Ob0)

        self._h = self._H0.value / 100.0
        self._hubble_distance = (const.c / self._H0).to(u.Mpc)
        H0_s = self._H0.value * _H0units_to_invs
        self._hubble_time = (_sec_to_Gyr / H0_s) << u.Gyr

        cd0value = _critdens_const * H0_s**2
        self._critical_density0 = cd0value << u.g / u.cm**3

        self._Ogamma0 = _a_B_c2 * self._Tcmb0.value**4 / self._critical_density0.value

        self._Tnu0 = 0.7137658555036082 * self._Tcmb0

        if self._m_nu is None:
            self._nneutrinos = 0
            self._neff_per_nu = None
            self._massivenu = False
            self._massivenu_mass = None
            self._nmassivenu = self._nmasslessnu = None
        else:
            self._nneutrinos = floor(self._Neff)

            self._neff_per_nu = self._Neff / self._nneutrinos

            massive = np.nonzero(self._m_nu.value > 0)[0]
            self._massivenu = massive.size > 0
            self._nmassivenu = len(massive)
            self._massivenu_mass = (
                self._m_nu[massive].value if self._massivenu else None
            )
            self._nmasslessnu = self._nneutrinos - self._nmassivenu

        if self._massivenu:
            nu_y = self._massivenu_mass / (_kB_evK * self._Tnu0)
            self._nu_y = nu_y.value
            self._nu_y_list = self._nu_y.tolist()
            self._Onu0 = self._Ogamma0 * self.nu_relative_density(0)
        else:
            self._Onu0 = 0.22710731766 * self._Neff * self._Ogamma0
            self._nu_y = self._nu_y_list = None

        self._Ok0 = 1.0 - self._Om0 - self._Ode0 - self._Ogamma0 - self._Onu0

        self._inv_efunc_scalar = self.inv_efunc
        self._inv_efunc_scalar_args = ()


    @Ob0.validator
    def Ob0(self, param, value):
        if value is None:
            return value

        value = _validate_non_negative(self, param, value)
        if value > self.Om0:
            raise ValueError(
                "baryonic density can not be larger than total matter density."
            )
        return value

    @m_nu.validator
    def m_nu(self, param, value):
        if (nneutrinos := floor(self._Neff)) == 0 or self._Tcmb0.value == 0:
            return None

        value = _validate_with_unit(self, param, value)

        if value.shape not in ((), (nneutrinos,)):
            raise ValueError(
                "unexpected number of neutrino masses — "
                f"expected {nneutrinos}, got {len(value)}."
            )
        elif np.any(value.value < 0):
            raise ValueError("invalid (negative) neutrino mass encountered.")

        if value.isscalar:
            value = np.full_like(value, value, shape=nneutrinos)

        return value


    @property
    def is_flat(self):
        return bool((self._Ok0 == 0.0) and (self.Otot0 == 1.0))

    @property
    def Otot0(self):
        return self._Om0 + self._Ogamma0 + self._Onu0 + self._Ode0 + self._Ok0

    @property
    def Odm0(self):
        return self._Odm0

    @property
    def Ok0(self):
        return self._Ok0

    @property
    def Tnu0(self):
        return self._Tnu0

    @property
    def has_massive_nu(self):
        if self._Tnu0.value == 0:
            return False
        return self._massivenu

    @property
    def h(self):
        return self._h

    @property
    def hubble_time(self):
        return self._hubble_time

    @property
    def hubble_distance(self):
        return self._hubble_distance

    @property
    def critical_density0(self):
        return self._critical_density0

    @property
    def Ogamma0(self):
        return self._Ogamma0

    @property
    def Onu0(self):
        return self._Onu0


    @abstractmethod
    def w(self, z):
        raise NotImplementedError("w(z) is not implemented")

    def Otot(self, z):
        return self.Om(z) + self.Ogamma(z) + self.Onu(z) + self.Ode(z) + self.Ok(z)

    def Om(self, z):
        z = aszarr(z)
        return self._Om0 * (z + 1.0) ** 3 * self.inv_efunc(z) ** 2

    def Ob(self, z):
        if self._Ob0 is None:
            raise ValueError("Baryon density not set for this cosmology")
        z = aszarr(z)
        return self._Ob0 * (z + 1.0) ** 3 * self.inv_efunc(z) ** 2

    def Odm(self, z):
        if self._Odm0 is None:
            raise ValueError(
                "Baryonic density not set for this cosmology, "
                "unclear meaning of dark matter density"
            )
        z = aszarr(z)
        return self._Odm0 * (z + 1.0) ** 3 * self.inv_efunc(z) ** 2

    def Ok(self, z):
        z = aszarr(z)
        if self._Ok0 == 0:
            return np.zeros(z.shape) if hasattr(z, "shape") else 0.0
        return self._Ok0 * (z + 1.0) ** 2 * self.inv_efunc(z) ** 2

    def Ode(self, z):
        z = aszarr(z)
        if self._Ode0 == 0:
            return np.zeros(z.shape) if hasattr(z, "shape") else 0.0
        return self._Ode0 * self.de_density_scale(z) * self.inv_efunc(z) ** 2

    def Ogamma(self, z):
        z = aszarr(z)
        return self._Ogamma0 * (z + 1.0) ** 4 * self.inv_efunc(z) ** 2

    def Onu(self, z):
        z = aszarr(z)
        if self._Onu0 == 0:
            return np.zeros(z.shape) if hasattr(z, "shape") else 0.0
        return self.Ogamma(z) * self.nu_relative_density(z)

    def Tcmb(self, z):
        return self._Tcmb0 * (aszarr(z) + 1.0)

    def Tnu(self, z):
        return self._Tnu0 * (aszarr(z) + 1.0)

    def nu_relative_density(self, z):

        prefac = 0.22710731766

        z = aszarr(z)
        if not self._massivenu:
            return (
                prefac * self._Neff * (np.ones(z.shape) if hasattr(z, "shape") else 1.0)
            )

        p = 1.83
        invp = 0.54644808743
        k = 0.3173

        curr_nu_y = self._nu_y / (1.0 + np.expand_dims(z, axis=-1))
        rel_mass_per = (1.0 + (k * curr_nu_y) ** p) ** invp
        rel_mass = rel_mass_per.sum(-1) + self._nmasslessnu

        return prefac * self._neff_per_nu * rel_mass

    def _w_integrand(self, ln1pz):
        return 1.0 + self.w(exp(ln1pz) - 1.0)

    def de_density_scale(self, z):
        z = aszarr(z)
        if not isinstance(z, (Number, np.generic)):
            ival = np.array(
                [quad(self._w_integrand, 0, log(1 + redshift))[0] for redshift in z]
            )
            return np.exp(3 * ival)
        else:
            ival = quad(self._w_integrand, 0, log(z + 1.0))[0]
            return exp(3 * ival)

    def efunc(self, z):
        Or = self._Ogamma0 + (
            self._Onu0
            if not self._massivenu
            else self._Ogamma0 * self.nu_relative_density(z)
        )
        zp1 = aszarr(z) + 1.0

        return np.sqrt(
            zp1**2 * ((Or * zp1 + self._Om0) * zp1 + self._Ok0)
            + self._Ode0 * self.de_density_scale(z)
        )

    def inv_efunc(self, z):
        Or = self._Ogamma0 + (
            self._Onu0
            if not self._massivenu
            else self._Ogamma0 * self.nu_relative_density(z)
        )
        zp1 = aszarr(z) + 1.0

        return (
            zp1**2 * ((Or * zp1 + self._Om0) * zp1 + self._Ok0)
            + self._Ode0 * self.de_density_scale(z)
        ) ** (-0.5)

    def _lookback_time_integrand_scalar(self, z):
        return self._inv_efunc_scalar(z, *self._inv_efunc_scalar_args) / (z + 1.0)

    def lookback_time_integrand(self, z):
        z = aszarr(z)
        return self.inv_efunc(z) / (z + 1.0)

    def _abs_distance_integrand_scalar(self, z):
        args = self._inv_efunc_scalar_args
        return (z + 1.0) ** 2 * self._inv_efunc_scalar(z, *args)

    def abs_distance_integrand(self, z):
        z = aszarr(z)
        return (z + 1.0) ** 2 * self.inv_efunc(z)

    def H(self, z):
        return self._H0 * self.efunc(z)

    def scale_factor(self, z):
        return 1.0 / (aszarr(z) + 1.0)

    def lookback_time(self, z):
        return self._lookback_time(z)

    def _lookback_time(self, z):
        return self._hubble_time * self._integral_lookback_time(z)

    @vectorize_redshift_method
    def _integral_lookback_time(self, z, /):
        return quad(self._lookback_time_integrand_scalar, 0, z)[0]

    def lookback_distance(self, z):
        return (self.lookback_time(z) * const.c).to(u.Mpc)

    def age(self, z):
        return self._age(z)

    def _age(self, z):
        return self._hubble_time * self._integral_age(z)

    @vectorize_redshift_method
    def _integral_age(self, z, /):
        return quad(self._lookback_time_integrand_scalar, z, inf)[0]

    def critical_density(self, z):
        return self._critical_density0 * (self.efunc(z)) ** 2

    def comoving_distance(self, z):
        return self._comoving_distance_z1z2(0, z)

    def _comoving_distance_z1z2(self, z1, z2):
        return self._integral_comoving_distance_z1z2(z1, z2)

    @vectorize_redshift_method(nin=2)
    def _integral_comoving_distance_z1z2_scalar(self, z1, z2, /):
        return quad(self._inv_efunc_scalar, z1, z2, args=self._inv_efunc_scalar_args)[0]

    def _integral_comoving_distance_z1z2(self, z1, z2):
        return self._hubble_distance * self._integral_comoving_distance_z1z2_scalar(z1, z2)  # fmt: skip

    def comoving_transverse_distance(self, z):
        return self._comoving_transverse_distance_z1z2(0, z)

    def _comoving_transverse_distance_z1z2(self, z1, z2):
        Ok0 = self._Ok0
        dc = self._comoving_distance_z1z2(z1, z2)
        if Ok0 == 0:
            return dc
        sqrtOk0 = sqrt(abs(Ok0))
        dh = self._hubble_distance
        if Ok0 > 0:
            return dh / sqrtOk0 * np.sinh(sqrtOk0 * dc.value / dh.value)
        else:
            return dh / sqrtOk0 * sin(sqrtOk0 * dc.value / dh.value)

    def angular_diameter_distance(self, z):
        z = aszarr(z)
        return self.comoving_transverse_distance(z) / (z + 1.0)

    def luminosity_distance(self, z):
        z = aszarr(z)
        return (z + 1.0) * self.comoving_transverse_distance(z)

    def angular_diameter_distance_z1z2(self, z1, z2):
        z1, z2 = aszarr(z1), aszarr(z2)
        if np.any(z2 < z1):
            warnings.warn(
                f"Second redshift(s) z2 ({z2}) is less than first "
                f"redshift(s) z1 ({z1}).",
                AstropyUserWarning,
            )
        return self._comoving_transverse_distance_z1z2(z1, z2) / (z2 + 1.0)

    @vectorize_redshift_method
    def absorption_distance(self, z, /):
        return quad(self._abs_distance_integrand_scalar, 0, z)[0]

    def distmod(self, z):
        val = 5.0 * np.log10(abs(self.luminosity_distance(z).value)) + 25.0
        return u.Quantity(val, u.mag)

    def comoving_volume(self, z):
        Ok0 = self._Ok0
        if Ok0 == 0:
            return 4.0 / 3.0 * pi * self.comoving_distance(z) ** 3

        dh = self._hubble_distance.value
        dm = self.comoving_transverse_distance(z).value
        term1 = 4.0 * pi * dh**3 / (2.0 * Ok0) * u.Mpc**3
        term2 = dm / dh * np.sqrt(1 + Ok0 * (dm / dh) ** 2)
        term3 = sqrt(abs(Ok0)) * dm / dh

        if Ok0 > 0:
            return term1 * (term2 - 1.0 / sqrt(abs(Ok0)) * np.arcsinh(term3))
        else:
            return term1 * (term2 - 1.0 / sqrt(abs(Ok0)) * np.arcsin(term3))

    def differential_comoving_volume(self, z):
        dm = self.comoving_transverse_distance(z)
        return self._hubble_distance * (dm**2.0) / (self.efunc(z) << u.steradian)

    def kpc_comoving_per_arcmin(self, z):
        return self.comoving_transverse_distance(z).to(u.kpc) / _radian_in_arcmin

    def kpc_proper_per_arcmin(self, z):
        return self.angular_diameter_distance(z).to(u.kpc) / _radian_in_arcmin

    def arcsec_per_kpc_comoving(self, z):
        return _radian_in_arcsec / self.comoving_transverse_distance(z).to(u.kpc)

    def arcsec_per_kpc_proper(self, z):
        return _radian_in_arcsec / self.angular_diameter_distance(z).to(u.kpc)


class FlatFLRWMixin(FlatCosmologyMixin):

    Ode0 = FLRW.Ode0.clone(derived=True)

    def __init_subclass__(cls):
        super().__init_subclass__()
        if "Ode0" in cls._init_signature.parameters:
            raise TypeError(
                "subclasses of `FlatFLRWMixin` cannot have `Ode0` in `__init__`"
            )

    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self._Ok0 = 0.0
        self._Ode0 = 1.0 - (self._Om0 + self._Ogamma0 + self._Onu0 + self._Ok0)

    @lazyproperty
    def nonflat(self: _FlatFLRWMixinT) -> _FLRWT:
        ba = self.__nonflatclass__._init_signature.bind_partial(
            **self._init_arguments, Ode0=self.Ode0
        )
        inst = self.__nonflatclass__(*ba.args, **ba.kwargs)
        for n in inst.__all_parameters__ + ("Ok0",):
            setattr(inst, "_" + n, getattr(self, n))

        return inst

    def clone(
        self, *, meta: Mapping | None = None, to_nonflat: bool = None, **kwargs: Any
    ):
        """Returns a copy of this object with updated parameters, as specified.

        This cannot be used to change the type of the cosmology, except for
        changing to the non-flat version of this cosmology.

        Parameters
        ----------
        meta : mapping or None (optional, keyword-only)
            Metadata that will update the current metadata.
        to_nonflat : bool or None, optional keyword-only
            Whether to change to the non-flat version of this cosmology.
        **kwargs
            Cosmology parameter (and name) modifications. If any parameter is
            changed and a new name is not given, the name will be set to "[old
            name] (modified)".

        Returns
        -------
        newcosmo : `~astropy.cosmology.Cosmology` subclass instance
            A new instance of this class with updated parameters as specified.
            If no arguments are given, then a reference to this object is
            returned instead of copy.

        Examples
        --------
        To make a copy of the ``Planck13`` cosmology with a different matter
        density (``Om0``), and a new name:

            >>> from astropy.cosmology import Planck13
            >>> Planck13.clone(name="Modified Planck 2013", Om0=0.35)
            FlatLambdaCDM(name="Modified Planck 2013", H0=67.77 km / (Mpc s),
              Om0=0.35, ...

        If no name is specified, the new name will note the modification.

            >>> Planck13.clone(Om0=0.35).name
            'Planck13 (modified)'

        The keyword 'to_nonflat' can be used to clone on the non-flat equivalent
        cosmology.

            >>> Planck13.clone(to_nonflat=True)
            LambdaCDM(name="Planck13", ...

            >>> Planck13.clone(H0=70, to_nonflat=True)
            LambdaCDM(name="Planck13 (modified)", H0=70.0 km / (Mpc s), ...

        With 'to_nonflat' `True`, ``Ode0`` can be modified.

            >>> Planck13.clone(to_nonflat=True, Ode0=1)
            LambdaCDM(name="Planck13 (modified)", H0=67.77 km / (Mpc s),
                      Om0=0.30712, Ode0=1.0, ...
        """
        return super().clone(meta=meta, to_nonflat=to_nonflat, **kwargs)

    @property
    def Otot0(self):
        return 1.0

    def Otot(self, z):
        return (
            1.0 if isinstance(z, (Number, np.generic)) else np.ones_like(z, subok=False)
        )
