# pylint: disable=invalid-name, no-member

import warnings

import numpy as np

from astropy import constants as const
from astropy import units as u
from astropy.utils.exceptions import AstropyUserWarning

from .core import Fittable1DModel
from .parameters import InputParameterError, Parameter

__all__ = ["BlackBody", "Drude1D", "Plummer1D", "NFW"]


class BlackBody(Fittable1DModel):
    """
    Blackbody model using the Planck function.

    Parameters
    ----------
    temperature : `~astropy.units.Quantity` ['temperature']
        Blackbody temperature.

    scale : float or `~astropy.units.Quantity` ['dimensionless']
        Scale factor.  If dimensionless, input units will assumed
        to be in Hz and output units in (erg / (cm ** 2 * s * Hz * sr).
        If not dimensionless, must be equivalent to either
        (erg / (cm ** 2 * s * Hz * sr) or erg / (cm ** 2 * s * AA * sr),
        in which case the result will be returned in the requested units and
        the scale will be stripped of units (with the float value applied).

    Notes
    -----
    Model formula:

        .. math:: B_{\\nu}(T) = A \\frac{2 h \\nu^{3} / c^{2}}{exp(h \\nu / k T) - 1}

    Examples
    --------
    >>> from astropy.modeling import models
    >>> from astropy import units as u
    >>> bb = models.BlackBody(temperature=5000*u.K)
    >>> bb(6000 * u.AA)  # doctest: +FLOAT_CMP
    <Quantity 1.53254685e-05 erg / (Hz s sr cm2)>

    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import BlackBody
        from astropy import units as u
        from astropy.visualization import quantity_support

        bb = BlackBody(temperature=5778*u.K)
        wav = np.arange(1000, 110000) * u.AA
        flux = bb(wav)

        with quantity_support():
            plt.figure()
            plt.semilogx(wav, flux)
            plt.axvline(bb.nu_max.to(u.AA, equivalencies=u.spectral()).value, ls='--')
            plt.show()
    """

    temperature = Parameter(
        default=5000.0, min=0, unit=u.K, description="Blackbody temperature"
    )
    scale = Parameter(default=1.0, min=0, description="Scale factor")

    _input_units_allow_dimensionless = True

    input_units_equivalencies = {"x": u.spectral()}

    _native_units = u.erg / (u.cm**2 * u.s * u.Hz * u.sr)

    _native_output_units = {
        "SNU": u.erg / (u.cm**2 * u.s * u.Hz * u.sr),
        "SLAM": u.erg / (u.cm**2 * u.s * u.AA * u.sr),
    }

    def __init__(self, *args, **kwargs):
        scale = kwargs.get("scale", None)

        if hasattr(scale, "unit") and not scale.unit.is_equivalent(
            u.dimensionless_unscaled
        ):
            output_units = scale.unit
            if not output_units.is_equivalent(
                self._native_units, u.spectral_density(1 * u.AA)
            ):
                raise ValueError(
                    "scale units not dimensionless or in "
                    f"surface brightness: {output_units}"
                )

            kwargs["scale"] = scale.value
            self._output_units = output_units
        else:
            self._output_units = self._native_units

        return super().__init__(*args, **kwargs)

    def evaluate(self, x, temperature, scale):
        if not isinstance(temperature, u.Quantity):
            in_temp = u.Quantity(temperature, u.K)
        else:
            in_temp = temperature

        if not isinstance(x, u.Quantity):
            in_x = u.Quantity(x, self.input_units["x"])
        else:
            in_x = x

        with u.add_enabled_equivalencies(u.spectral() + u.temperature()):
            freq = u.Quantity(in_x, u.Hz, dtype=np.float64)
            temp = u.Quantity(in_temp, u.K)

        if np.any(temp < 0):
            raise ValueError(f"Temperature should be positive: {temp}")
        if not np.all(np.isfinite(freq)) or np.any(freq <= 0):
            warnings.warn(
                "Input contains invalid wavelength/frequency value(s)",
                AstropyUserWarning,
            )

        log_boltz = const.h * freq / (const.k_B * temp)
        boltzm1 = np.expm1(log_boltz)

        bb_nu = 2.0 * const.h * freq**3 / (const.c**2 * boltzm1) / u.sr

        if self.scale.unit is not None:
            if not hasattr(scale, "unit"):
                scale = scale * self.scale.unit
            scale = scale.to(u.dimensionless_unscaled).value

        y = scale * bb_nu.to(self._output_units, u.spectral_density(freq))

        if hasattr(temperature, "unit"):
            return y
        return y.value

    @property
    def input_units(self):
        if self._output_units.is_equivalent(self._native_output_units["SNU"]):
            return {self.inputs[0]: u.Hz}
        else:
            return {self.inputs[0]: u.AA}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"temperature": u.K}

    @property
    def bolometric_flux(self):
        if self.scale.unit is not None:
            scale = self.scale.quantity.to(u.dimensionless_unscaled)
        else:
            scale = self.scale.value

        native_bolflux = scale * const.sigma_sb * self.temperature**4 / np.pi
        return native_bolflux.to(u.erg / (u.cm**2 * u.s))

    @property
    def lambda_max(self):
        return const.b_wien / self.temperature

    @property
    def nu_max(self):
        return 2.8214391 * const.k_B * self.temperature / const.h


class Drude1D(Fittable1DModel):

    amplitude = Parameter(default=1.0, description="Peak Value")
    x_0 = Parameter(default=1.0, description="Position of the peak")
    fwhm = Parameter(default=1.0, description="Full width at half maximum")

    @staticmethod
    def evaluate(x, amplitude, x_0, fwhm):
        return (
            amplitude
            * ((fwhm / x_0) ** 2)
            / ((x / x_0 - x_0 / x) ** 2 + (fwhm / x_0) ** 2)
        )

    @staticmethod
    def fit_deriv(x, amplitude, x_0, fwhm):
        d_amplitude = (fwhm / x_0) ** 2 / ((x / x_0 - x_0 / x) ** 2 + (fwhm / x_0) ** 2)
        d_x_0 = (
            -2
            * amplitude
            * d_amplitude
            * (
                (1 / x_0)
                + d_amplitude
                * (x_0**2 / fwhm**2)
                * (
                    (-x / x_0 - 1 / x) * (x / x_0 - x_0 / x)
                    - (2 * fwhm**2 / x_0**3)
                )
            )
        )
        d_fwhm = (2 * amplitude * d_amplitude / fwhm) * (1 - d_amplitude)
        return [d_amplitude, d_x_0, d_fwhm]

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "fwhm": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }

    @property
    def return_units(self):
        if self.amplitude.unit is None:
            return None
        return {self.outputs[0]: self.amplitude.unit}

    @x_0.validator
    def x_0(self, val):
        if np.any(val == 0):
            raise InputParameterError("0 is not an allowed value for x_0")

    def bounding_box(self, factor=50):
        x0 = self.x_0
        dx = factor * self.fwhm

        return (x0 - dx, x0 + dx)


class Plummer1D(Fittable1DModel):

    mass = Parameter(default=1.0, description="Total mass of cluster")
    r_plum = Parameter(
        default=1.0,
        description="Scale parameter which sets the size of the cluster core",
    )

    @staticmethod
    def evaluate(x, mass, r_plum):
        return (
            (3 * mass) / (4 * np.pi * r_plum**3) * (1 + (x / r_plum) ** 2) ** (-5 / 2)
        )

    @staticmethod
    def fit_deriv(x, mass, r_plum):
        d_mass = 3 / ((4 * np.pi * r_plum**3) * (((x / r_plum) ** 2 + 1) ** (5 / 2)))
        d_r_plum = (6 * mass * x**2 - 9 * mass * r_plum**2) / (
            (4 * np.pi * r_plum**6) * (1 + (x / r_plum) ** 2) ** (7 / 2)
        )
        return [d_mass, d_r_plum]

    @property
    def input_units(self):
        mass_unit = self.mass.input_unit
        r_plum_unit = self.r_plum.input_unit

        if mass_unit is None and r_plum_unit is None:
            return None

        return {self.inputs[0]: r_plum_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "mass": outputs_unit[self.outputs[0]] * inputs_unit[self.inputs[0]] ** 3,
            "r_plum": inputs_unit[self.inputs[0]],
        }


class NFW(Fittable1DModel):


    mass = Parameter(
        default=1.0,
        min=1.0,
        unit=u.M_sun,
        description="Peak mass within specified overdensity radius",
    )

    concentration = Parameter(default=1.0, min=1.0, description="Concentration")

    redshift = Parameter(default=0.0, min=0.0, description="Redshift")

    _input_units_allow_dimensionless = True

    def __init__(
        self,
        mass=u.Quantity(mass.default, mass.unit),
        concentration=concentration.default,
        redshift=redshift.default,
        massfactor=("critical", 200),
        cosmo=None,
        **kwargs,
    ):
        if cosmo is None:
            from astropy.cosmology import default_cosmology

            cosmo = default_cosmology.get()

        self._density_delta(massfactor, cosmo, redshift)

        if not isinstance(mass, u.Quantity):
            in_mass = u.Quantity(mass, u.M_sun)
        else:
            in_mass = mass

        self._radius_s(mass, concentration)

        self._density_s(mass, concentration)

        super().__init__(
            mass=in_mass, concentration=concentration, redshift=redshift, **kwargs
        )

    def evaluate(self, r, mass, concentration, redshift):
        if hasattr(r, "unit"):
            in_r = r
        else:
            in_r = u.Quantity(r, u.kpc)

        radius_reduced = in_r / self._radius_s(mass, concentration).to(in_r.unit)

        density = self._density_s(mass, concentration) / (
            radius_reduced * (u.Quantity(1.0) + radius_reduced) ** 2
        )

        if hasattr(mass, "unit"):
            return density
        else:
            return density.value

    def _density_delta(self, massfactor, cosmo, redshift):
        if isinstance(massfactor, tuple):
            if massfactor[0].lower() == "virial":
                delta = None
                masstype = massfactor[0].lower()
            elif massfactor[0].lower() == "critical":
                delta = float(massfactor[1])
                masstype = "c"
            elif massfactor[0].lower() == "mean":
                delta = float(massfactor[1])
                masstype = "m"
            else:
                raise ValueError(
                    f"Massfactor '{massfactor[0]}' not one of 'critical', "
                    "'mean', or 'virial'"
                )
        else:
            try:
                if massfactor.lower() == "virial":
                    delta = None
                    masstype = massfactor.lower()
                elif massfactor[-1].lower() == "c" or massfactor[-1].lower() == "m":
                    delta = float(massfactor[0:-1])
                    masstype = massfactor[-1].lower()
                else:
                    raise ValueError(
                        f"Massfactor {massfactor} string not of the form "
                        "'#m', '#c', or 'virial'"
                    )
            except (AttributeError, TypeError):
                raise TypeError(f"Massfactor {massfactor} not a tuple or string")

        if masstype == "virial":
            Om_c = cosmo.Om(redshift) - 1.0
            d_c = 18.0 * np.pi**2 + 82.0 * Om_c - 39.0 * Om_c**2
            self.density_delta = d_c * cosmo.critical_density(redshift)
        elif masstype == "c":
            self.density_delta = delta * cosmo.critical_density(redshift)
        elif masstype == "m":
            self.density_delta = (
                delta * cosmo.critical_density(redshift) * cosmo.Om(redshift)
            )

        return self.density_delta

    @staticmethod
    def A_NFW(y):
        return np.log(1.0 + y) - (y / (1.0 + y))

    def _density_s(self, mass, concentration):
        if not isinstance(mass, u.Quantity):
            in_mass = u.Quantity(mass, u.M_sun)
        else:
            in_mass = mass

        self.density_s = in_mass / (
            4.0
            * np.pi
            * self._radius_s(in_mass, concentration) ** 3
            * self.A_NFW(concentration)
        )

        return self.density_s

    @property
    def rho_scale(self):
        return self.density_s

    def _radius_s(self, mass, concentration):
        if not isinstance(mass, u.Quantity):
            in_mass = u.Quantity(mass, u.M_sun)
        else:
            in_mass = mass

        self.radius_s = (
            ((3.0 * in_mass) / (4.0 * np.pi * self.density_delta)) ** (1.0 / 3.0)
        ) / concentration

        return self.radius_s.to(u.kpc)

    @property
    def r_s(self):
        return self.radius_s

    @property
    def r_virial(self):
        return self.r_s * self.concentration

    @property
    def r_max(self):
        return self.r_s * 2.16258

    @property
    def v_max(self):
        return self.circular_velocity(self.r_max)

    def circular_velocity(self, r):
        if hasattr(r, "unit"):
            in_r = r
        else:
            in_r = u.Quantity(r, u.kpc)

        v_profile = np.sqrt(
            self.mass
            * const.G.to(in_r.unit**3 / (self.mass.unit * u.s**2))
            / self.r_virial
        )

        reduced_radius = in_r / self.r_virial.to(in_r.unit)

        velocity = np.sqrt(
            (v_profile**2 * self.A_NFW(self.concentration * reduced_radius))
            / (reduced_radius * self.A_NFW(self.concentration))
        )

        return velocity.to(u.km / u.s)

    @property
    def input_units(self):
        return {self.inputs[0]: u.kpc}

    @property
    def return_units(self):

        if self.mass.unit is None:
            return {self.outputs[0]: u.M_sun / self.input_units[self.inputs[0]] ** 3}
        else:
            return {
                self.outputs[0]: self.mass.unit / self.input_units[self.inputs[0]] ** 3
            }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"mass": u.M_sun, "concentration": None, "redshift": None}
