
# pylint: disable=line-too-long, too-many-lines, too-many-arguments, invalid-name
import warnings

import numpy as np

from astropy import units as u
from astropy.units import Quantity, UnitsError
from astropy.utils.compat.optional_deps import HAS_SCIPY
from astropy.utils.exceptions import AstropyDeprecationWarning

from .core import Fittable1DModel, Fittable2DModel
from .parameters import InputParameterError, Parameter
from .utils import ellipse_extent

__all__ = [
    "AiryDisk2D",
    "Moffat1D",
    "Moffat2D",
    "Box1D",
    "Box2D",
    "Const1D",
    "Const2D",
    "Ellipse2D",
    "Disk2D",
    "Gaussian1D",
    "Gaussian2D",
    "Linear1D",
    "Lorentz1D",
    "RickerWavelet1D",
    "RickerWavelet2D",
    "RedshiftScaleFactor",
    "Multiply",
    "Planar2D",
    "Scale",
    "Sersic1D",
    "Sersic2D",
    "Shift",
    "Sine1D",
    "Cosine1D",
    "Tangent1D",
    "ArcSine1D",
    "ArcCosine1D",
    "ArcTangent1D",
    "Trapezoid1D",
    "TrapezoidDisk2D",
    "Ring2D",
    "Voigt1D",
    "KingProjectedAnalytic1D",
    "Exponential1D",
    "Logarithmic1D",
]

TWOPI = 2 * np.pi
FLOAT_EPSILON = float(np.finfo(np.float32).tiny)

GAUSSIAN_SIGMA_TO_FWHM = 2.0 * np.sqrt(2.0 * np.log(2.0))


class Gaussian1D(Fittable1DModel):
    """
    One dimensional Gaussian model.

    Parameters
    ----------
    amplitude : float or `~astropy.units.Quantity`.
        Amplitude (peak value) of the Gaussian - for a normalized profile
        (integrating to 1), set amplitude = 1 / (stddev * np.sqrt(2 * np.pi))
    mean : float or `~astropy.units.Quantity`.
        Mean of the Gaussian.
    stddev : float or `~astropy.units.Quantity`.
        Standard deviation of the Gaussian with FWHM = 2 * stddev * np.sqrt(2 * np.log(2)).

    Notes
    -----
    Either all or none of input ``x``, ``mean`` and ``stddev`` must be provided
    consistently with compatible units or as unitless numbers.

    Model formula:

        .. math:: f(x) = A e^{- \\frac{\\left(x - x_{0}\\right)^{2}}{2 \\sigma^{2}}}

    Examples
    --------
    >>> from astropy.modeling import models
    >>> def tie_center(model):
    ...         mean = 50 * model.stddev
    ...         return mean
    >>> tied_parameters = {'mean': tie_center}

    Specify that 'mean' is a tied parameter in one of two ways:

    >>> g1 = models.Gaussian1D(amplitude=10, mean=5, stddev=.3,
    ...                             tied=tied_parameters)

    or

    >>> g1 = models.Gaussian1D(amplitude=10, mean=5, stddev=.3)
    >>> g1.mean.tied
    False
    >>> g1.mean.tied = tie_center
    >>> g1.mean.tied
    <function tie_center at 0x...>

    Fixed parameters:

    >>> g1 = models.Gaussian1D(amplitude=10, mean=5, stddev=.3,
    ...                        fixed={'stddev': True})
    >>> g1.stddev.fixed
    True

    or

    >>> g1 = models.Gaussian1D(amplitude=10, mean=5, stddev=.3)
    >>> g1.stddev.fixed
    False
    >>> g1.stddev.fixed = True
    >>> g1.stddev.fixed
    True

    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt

        from astropy.modeling.models import Gaussian1D

        plt.figure()
        s1 = Gaussian1D()
        r = np.arange(-5, 5, .01)

        for factor in range(1, 4):
            s1.amplitude = factor
            plt.plot(r, s1(r), color=str(0.25 * factor), lw=2)

        plt.axis([-5, 5, -1, 4])
        plt.show()

    See Also
    --------
    Gaussian2D, Box1D, Moffat1D, Lorentz1D
    """

    amplitude = Parameter(
        default=1, description="Amplitude (peak value) of the Gaussian"
    )
    mean = Parameter(default=0, description="Position of peak (Gaussian)")

    stddev = Parameter(
        default=1,
        bounds=(FLOAT_EPSILON, None),
        description="Standard deviation of the Gaussian",
    )

    def bounding_box(self, factor=5.5):
        """
        Tuple defining the default ``bounding_box`` limits,
        ``(x_low, x_high)``.

        Parameters
        ----------
        factor : float
            The multiple of `stddev` used to define the limits.
            The default is 5.5, corresponding to a relative error < 1e-7.

        Examples
        --------
        >>> from astropy.modeling.models import Gaussian1D
        >>> model = Gaussian1D(mean=0, stddev=2)
        >>> model.bounding_box
        ModelBoundingBox(
            intervals={
                x: Interval(lower=-11.0, upper=11.0)
            }
            model=Gaussian1D(inputs=('x',))
            order='C'
        )

        This range can be set directly (see: `Model.bounding_box
        <astropy.modeling.Model.bounding_box>`) or by using a different factor,
        like:

        >>> model.bounding_box = model.bounding_box(factor=2)
        >>> model.bounding_box
        ModelBoundingBox(
            intervals={
                x: Interval(lower=-4.0, upper=4.0)
            }
            model=Gaussian1D(inputs=('x',))
            order='C'
        )
        """
        x0 = self.mean
        dx = factor * self.stddev

        return (x0 - dx, x0 + dx)

    @property
    def fwhm(self):
        return self.stddev * GAUSSIAN_SIGMA_TO_FWHM

    @staticmethod
    def evaluate(x, amplitude, mean, stddev):
        return amplitude * np.exp(-0.5 * (x - mean) ** 2 / stddev**2)

    @staticmethod
    def fit_deriv(x, amplitude, mean, stddev):
        d_amplitude = np.exp(-0.5 / stddev**2 * (x - mean) ** 2)
        d_mean = amplitude * d_amplitude * (x - mean) / stddev**2
        d_stddev = amplitude * d_amplitude * (x - mean) ** 2 / stddev**3
        return [d_amplitude, d_mean, d_stddev]

    @property
    def input_units(self):
        if self.mean.input_unit is None:
            return None
        return {self.inputs[0]: self.mean.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "mean": inputs_unit[self.inputs[0]],
            "stddev": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Gaussian2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Amplitude of the Gaussian")
    x_mean = Parameter(
        default=0, description="Peak position (along x axis) of Gaussian"
    )
    y_mean = Parameter(
        default=0, description="Peak position (along y axis) of Gaussian"
    )
    x_stddev = Parameter(
        default=1, description="Standard deviation of the Gaussian (along x axis)"
    )
    y_stddev = Parameter(
        default=1, description="Standard deviation of the Gaussian (along y axis)"
    )
    theta = Parameter(
        default=0.0,
        description=(
            "Rotation angle either as a "
            "float (in radians) or a "
            "|Quantity| angle (optional)"
        ),
    )

    def __init__(
        self,
        amplitude=amplitude.default,
        x_mean=x_mean.default,
        y_mean=y_mean.default,
        x_stddev=None,
        y_stddev=None,
        theta=None,
        cov_matrix=None,
        **kwargs,
    ):
        if cov_matrix is None:
            if x_stddev is None:
                x_stddev = self.__class__.x_stddev.default
            if y_stddev is None:
                y_stddev = self.__class__.y_stddev.default
            if theta is None:
                theta = self.__class__.theta.default
        else:
            if x_stddev is not None or y_stddev is not None or theta is not None:
                raise InputParameterError(
                    "Cannot specify both cov_matrix and x/y_stddev/theta"
                )
            cov_matrix = np.array(cov_matrix)

            if cov_matrix.shape != (2, 2):
                raise ValueError("Covariance matrix must be 2x2")

            eig_vals, eig_vecs = np.linalg.eig(cov_matrix)
            x_stddev, y_stddev = np.sqrt(eig_vals)
            y_vec = eig_vecs[:, 0]
            theta = np.arctan2(y_vec[1], y_vec[0])

        kwargs.setdefault("bounds", {})
        kwargs["bounds"].setdefault("x_stddev", (FLOAT_EPSILON, None))
        kwargs["bounds"].setdefault("y_stddev", (FLOAT_EPSILON, None))

        super().__init__(
            amplitude=amplitude,
            x_mean=x_mean,
            y_mean=y_mean,
            x_stddev=x_stddev,
            y_stddev=y_stddev,
            theta=theta,
            **kwargs,
        )

    @property
    def x_fwhm(self):
        return self.x_stddev * GAUSSIAN_SIGMA_TO_FWHM

    @property
    def y_fwhm(self):
        return self.y_stddev * GAUSSIAN_SIGMA_TO_FWHM

    def bounding_box(self, factor=5.5):
        """
        Tuple defining the default ``bounding_box`` limits in each dimension,
        ``((y_low, y_high), (x_low, x_high))``.

        The default offset from the mean is 5.5-sigma, corresponding
        to a relative error < 1e-7. The limits are adjusted for rotation.

        Parameters
        ----------
        factor : float, optional
            The multiple of `x_stddev` and `y_stddev` used to define the limits.
            The default is 5.5.

        Examples
        --------
        >>> from astropy.modeling.models import Gaussian2D
        >>> model = Gaussian2D(x_mean=0, y_mean=0, x_stddev=1, y_stddev=2)
        >>> model.bounding_box
        ModelBoundingBox(
            intervals={
                x: Interval(lower=-5.5, upper=5.5)
                y: Interval(lower=-11.0, upper=11.0)
            }
            model=Gaussian2D(inputs=('x', 'y'))
            order='C'
        )

        This range can be set directly (see: `Model.bounding_box
        <astropy.modeling.Model.bounding_box>`) or by using a different factor
        like:

        >>> model.bounding_box = model.bounding_box(factor=2)
        >>> model.bounding_box
        ModelBoundingBox(
            intervals={
                x: Interval(lower=-2.0, upper=2.0)
                y: Interval(lower=-4.0, upper=4.0)
            }
            model=Gaussian2D(inputs=('x', 'y'))
            order='C'
        )
        """
        a = factor * self.x_stddev
        b = factor * self.y_stddev
        dx, dy = ellipse_extent(a, b, self.theta)

        return (
            (self.y_mean - dy, self.y_mean + dy),
            (self.x_mean - dx, self.x_mean + dx),
        )

    @staticmethod
    def evaluate(x, y, amplitude, x_mean, y_mean, x_stddev, y_stddev, theta):
        cost2 = np.cos(theta) ** 2
        sint2 = np.sin(theta) ** 2
        sin2t = np.sin(2.0 * theta)
        xstd2 = x_stddev**2
        ystd2 = y_stddev**2
        xdiff = x - x_mean
        ydiff = y - y_mean
        a = 0.5 * ((cost2 / xstd2) + (sint2 / ystd2))
        b = 0.5 * ((sin2t / xstd2) - (sin2t / ystd2))
        c = 0.5 * ((sint2 / xstd2) + (cost2 / ystd2))
        return amplitude * np.exp(
            -((a * xdiff**2) + (b * xdiff * ydiff) + (c * ydiff**2))
        )

    @staticmethod
    def fit_deriv(x, y, amplitude, x_mean, y_mean, x_stddev, y_stddev, theta):
        cost = np.cos(theta)
        sint = np.sin(theta)
        cost2 = np.cos(theta) ** 2
        sint2 = np.sin(theta) ** 2
        cos2t = np.cos(2.0 * theta)
        sin2t = np.sin(2.0 * theta)
        xstd2 = x_stddev**2
        ystd2 = y_stddev**2
        xstd3 = x_stddev**3
        ystd3 = y_stddev**3
        xdiff = x - x_mean
        ydiff = y - y_mean
        xdiff2 = xdiff**2
        ydiff2 = ydiff**2
        a = 0.5 * ((cost2 / xstd2) + (sint2 / ystd2))
        b = 0.5 * ((sin2t / xstd2) - (sin2t / ystd2))
        c = 0.5 * ((sint2 / xstd2) + (cost2 / ystd2))
        g = amplitude * np.exp(-((a * xdiff2) + (b * xdiff * ydiff) + (c * ydiff2)))
        da_dtheta = sint * cost * ((1.0 / ystd2) - (1.0 / xstd2))
        da_dx_stddev = -cost2 / xstd3
        da_dy_stddev = -sint2 / ystd3
        db_dtheta = (cos2t / xstd2) - (cos2t / ystd2)
        db_dx_stddev = -sin2t / xstd3
        db_dy_stddev = sin2t / ystd3
        dc_dtheta = -da_dtheta
        dc_dx_stddev = -sint2 / xstd3
        dc_dy_stddev = -cost2 / ystd3
        dg_dA = g / amplitude
        dg_dx_mean = g * ((2.0 * a * xdiff) + (b * ydiff))
        dg_dy_mean = g * ((b * xdiff) + (2.0 * c * ydiff))
        dg_dx_stddev = g * (
            -(
                da_dx_stddev * xdiff2
                + db_dx_stddev * xdiff * ydiff
                + dc_dx_stddev * ydiff2
            )
        )
        dg_dy_stddev = g * (
            -(
                da_dy_stddev * xdiff2
                + db_dy_stddev * xdiff * ydiff
                + dc_dy_stddev * ydiff2
            )
        )
        dg_dtheta = g * (
            -(da_dtheta * xdiff2 + db_dtheta * xdiff * ydiff + dc_dtheta * ydiff2)
        )
        return [dg_dA, dg_dx_mean, dg_dy_mean, dg_dx_stddev, dg_dy_stddev, dg_dtheta]

    @property
    def input_units(self):
        x_unit = self.x_mean.input_unit
        y_unit = self.y_mean.input_unit

        if x_unit is None and y_unit is None:
            return None

        return {self.inputs[0]: x_unit, self.inputs[1]: y_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_mean": inputs_unit[self.inputs[0]],
            "y_mean": inputs_unit[self.inputs[0]],
            "x_stddev": inputs_unit[self.inputs[0]],
            "y_stddev": inputs_unit[self.inputs[0]],
            "theta": u.rad,
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Shift(Fittable1DModel):

    offset = Parameter(default=0, description="Offset to add to a model")
    linear = True

    _has_inverse_bounding_box = True

    @property
    def input_units(self):
        if self.offset.input_unit is None:
            return None
        return {self.inputs[0]: self.offset.input_unit}

    @property
    def inverse(self):
        inv = self.copy()
        inv.offset *= -1

        try:
            self.bounding_box
        except NotImplementedError:
            pass
        else:
            inv.bounding_box = tuple(
                self.evaluate(x, self.offset) for x in self.bounding_box
            )

        return inv

    @staticmethod
    def evaluate(x, offset):
        return x + offset

    @staticmethod
    def sum_of_implicit_terms(x):
        return x

    @staticmethod
    def fit_deriv(x, *params):
        d_offset = np.ones_like(x)
        return [d_offset]

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"offset": outputs_unit[self.outputs[0]]}


class Scale(Fittable1DModel):

    factor = Parameter(default=1, description="Factor by which to scale a model")
    linear = True
    fittable = True

    _input_units_strict = True
    _input_units_allow_dimensionless = True

    _has_inverse_bounding_box = True

    @property
    def input_units(self):
        if self.factor.input_unit is None:
            return None
        return {self.inputs[0]: self.factor.input_unit}

    @property
    def inverse(self):
        inv = self.copy()
        inv.factor = 1 / self.factor

        try:
            self.bounding_box
        except NotImplementedError:
            pass
        else:
            inv.bounding_box = tuple(
                self.evaluate(x, self.factor) for x in self.bounding_box.bounding_box()
            )

        return inv

    @staticmethod
    def evaluate(x, factor):
        if isinstance(factor, u.Quantity):
            factor = factor.value

        return factor * x

    @staticmethod
    def fit_deriv(x, *params):
        d_factor = x
        return [d_factor]

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"factor": outputs_unit[self.outputs[0]]}


class Multiply(Fittable1DModel):

    factor = Parameter(default=1, description="Factor by which to multiply a model")
    linear = True
    fittable = True

    _has_inverse_bounding_box = True

    @property
    def inverse(self):
        inv = self.copy()
        inv.factor = 1 / self.factor

        try:
            self.bounding_box
        except NotImplementedError:
            pass
        else:
            inv.bounding_box = tuple(
                self.evaluate(x, self.factor) for x in self.bounding_box.bounding_box()
            )

        return inv

    @staticmethod
    def evaluate(x, factor):
        return factor * x

    @staticmethod
    def fit_deriv(x, *params):
        d_factor = x
        return [d_factor]

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"factor": outputs_unit[self.outputs[0]]}


class RedshiftScaleFactor(Fittable1DModel):

    z = Parameter(description="Redshift", default=0)

    _has_inverse_bounding_box = True

    @staticmethod
    def evaluate(x, z):
        return (1 + z) * x

    @staticmethod
    def fit_deriv(x, z):
        d_z = x
        return [d_z]

    @property
    def inverse(self):
        inv = self.copy()
        inv.z = 1.0 / (1.0 + self.z) - 1.0

        try:
            self.bounding_box
        except NotImplementedError:
            pass
        else:
            inv.bounding_box = tuple(
                self.evaluate(x, self.z) for x in self.bounding_box.bounding_box()
            )

        return inv


class Sersic1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Surface brightness at r_eff")
    r_eff = Parameter(default=1, description="Effective (half-light) radius")
    n = Parameter(default=4, description="Sersic Index")
    _gammaincinv = None

    @classmethod
    def evaluate(cls, r, amplitude, r_eff, n):
        if cls._gammaincinv is None:
            from scipy.special import gammaincinv

            cls._gammaincinv = gammaincinv

        return amplitude * np.exp(
            -cls._gammaincinv(2 * n, 0.5) * ((r / r_eff) ** (1 / n) - 1)
        )

    @property
    def input_units(self):
        if self.r_eff.input_unit is None:
            return None
        return {self.inputs[0]: self.r_eff.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "r_eff": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class _Trigonometric1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Oscillation amplitude")
    frequency = Parameter(default=1, description="Oscillation frequency")
    phase = Parameter(default=0, description="Oscillation phase")

    @property
    def input_units(self):
        if self.frequency.input_unit is None:
            return None
        return {self.inputs[0]: 1.0 / self.frequency.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "frequency": inputs_unit[self.inputs[0]] ** -1,
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Sine1D(_Trigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):
        argument = TWOPI * (frequency * x + phase)
        if isinstance(argument, Quantity):
            argument = argument.value
        return amplitude * np.sin(argument)

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        d_amplitude = np.sin(TWOPI * frequency * x + TWOPI * phase)
        d_frequency = (
            TWOPI * x * amplitude * np.cos(TWOPI * frequency * x + TWOPI * phase)
        )
        d_phase = TWOPI * amplitude * np.cos(TWOPI * frequency * x + TWOPI * phase)
        return [d_amplitude, d_frequency, d_phase]

    @property
    def inverse(self):
        return ArcSine1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )


class Cosine1D(_Trigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):
        argument = TWOPI * (frequency * x + phase)
        if isinstance(argument, Quantity):
            argument = argument.value
        return amplitude * np.cos(argument)

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        d_amplitude = np.cos(TWOPI * frequency * x + TWOPI * phase)
        d_frequency = -(
            TWOPI * x * amplitude * np.sin(TWOPI * frequency * x + TWOPI * phase)
        )
        d_phase = -(TWOPI * amplitude * np.sin(TWOPI * frequency * x + TWOPI * phase))
        return [d_amplitude, d_frequency, d_phase]

    @property
    def inverse(self):
        return ArcCosine1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )


class Tangent1D(_Trigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):
        argument = TWOPI * (frequency * x + phase)
        if isinstance(argument, Quantity):
            argument = argument.value
        return amplitude * np.tan(argument)

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        sec = 1 / (np.cos(TWOPI * frequency * x + TWOPI * phase)) ** 2

        d_amplitude = np.tan(TWOPI * frequency * x + TWOPI * phase)
        d_frequency = TWOPI * x * amplitude * sec
        d_phase = TWOPI * amplitude * sec
        return [d_amplitude, d_frequency, d_phase]

    @property
    def inverse(self):
        return ArcTangent1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )

    def bounding_box(self):
        bbox = [
            (-1 / 4 - self.phase) / self.frequency,
            (1 / 4 - self.phase) / self.frequency,
        ]

        if self.frequency.unit is not None:
            bbox = bbox / self.frequency.unit

        return bbox


class _InverseTrigonometric1D(_Trigonometric1D):

    @property
    def input_units(self):
        if self.amplitude.input_unit is None:
            return None
        return {self.inputs[0]: self.amplitude.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "frequency": outputs_unit[self.outputs[0]] ** -1,
            "amplitude": inputs_unit[self.inputs[0]],
        }


class ArcSine1D(_InverseTrigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):

        argument = x / amplitude
        if isinstance(argument, Quantity):
            argument = argument.value
        arc_sine = np.arcsin(argument) / TWOPI

        return (arc_sine - phase) / frequency

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        d_amplitude = -x / (
            TWOPI * frequency * amplitude**2 * np.sqrt(1 - (x / amplitude) ** 2)
        )
        d_frequency = (phase - (np.arcsin(x / amplitude) / TWOPI)) / frequency**2
        d_phase = -1 / frequency * np.ones(x.shape)
        return [d_amplitude, d_frequency, d_phase]

    def bounding_box(self):
        return -1 * self.amplitude, 1 * self.amplitude

    @property
    def inverse(self):
        return Sine1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )


class ArcCosine1D(_InverseTrigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):

        argument = x / amplitude
        if isinstance(argument, Quantity):
            argument = argument.value
        arc_cos = np.arccos(argument) / TWOPI

        return (arc_cos - phase) / frequency

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        d_amplitude = x / (
            TWOPI * frequency * amplitude**2 * np.sqrt(1 - (x / amplitude) ** 2)
        )
        d_frequency = (phase - (np.arccos(x / amplitude) / TWOPI)) / frequency**2
        d_phase = -1 / frequency * np.ones(x.shape)
        return [d_amplitude, d_frequency, d_phase]

    def bounding_box(self):
        return -1 * self.amplitude, 1 * self.amplitude

    @property
    def inverse(self):
        return Cosine1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )


class ArcTangent1D(_InverseTrigonometric1D):

    @staticmethod
    def evaluate(x, amplitude, frequency, phase):

        argument = x / amplitude
        if isinstance(argument, Quantity):
            argument = argument.value
        arc_cos = np.arctan(argument) / TWOPI

        return (arc_cos - phase) / frequency

    @staticmethod
    def fit_deriv(x, amplitude, frequency, phase):
        d_amplitude = -x / (
            TWOPI * frequency * amplitude**2 * (1 + (x / amplitude) ** 2)
        )
        d_frequency = (phase - (np.arctan(x / amplitude) / TWOPI)) / frequency**2
        d_phase = -1 / frequency * np.ones(x.shape)
        return [d_amplitude, d_frequency, d_phase]

    @property
    def inverse(self):
        return Tangent1D(
            amplitude=self.amplitude, frequency=self.frequency, phase=self.phase
        )


class Linear1D(Fittable1DModel):

    slope = Parameter(default=1, description="Slope of the straight line")
    intercept = Parameter(default=0, description="Intercept of the straight line")
    linear = True

    @staticmethod
    def evaluate(x, slope, intercept):
        return slope * x + intercept

    @staticmethod
    def fit_deriv(x, *params):
        d_slope = x
        d_intercept = np.ones_like(x)
        return [d_slope, d_intercept]

    @property
    def inverse(self):
        new_slope = self.slope**-1
        new_intercept = -self.intercept / self.slope
        return self.__class__(slope=new_slope, intercept=new_intercept)

    @property
    def input_units(self):
        if self.intercept.input_unit is None and self.slope.input_unit is None:
            return None
        return {self.inputs[0]: self.intercept.input_unit / self.slope.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "intercept": outputs_unit[self.outputs[0]],
            "slope": outputs_unit[self.outputs[0]] / inputs_unit[self.inputs[0]],
        }


class Planar2D(Fittable2DModel):

    slope_x = Parameter(default=1, description="Slope of the plane in X")
    slope_y = Parameter(default=1, description="Slope of the plane in Y")
    intercept = Parameter(default=0, description="Z-intercept of the plane")
    linear = True

    @staticmethod
    def evaluate(x, y, slope_x, slope_y, intercept):
        return slope_x * x + slope_y * y + intercept

    @staticmethod
    def fit_deriv(x, y, *params):
        d_slope_x = x
        d_slope_y = y
        d_intercept = np.ones_like(x)
        return [d_slope_x, d_slope_y, d_intercept]

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "intercept": outputs_unit["z"],
            "slope_x": outputs_unit["z"] / inputs_unit["x"],
            "slope_y": outputs_unit["z"] / inputs_unit["y"],
        }


class Lorentz1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Peak value")
    x_0 = Parameter(default=0, description="Position of the peak")
    fwhm = Parameter(default=1, description="Full width at half maximum")

    @staticmethod
    def evaluate(x, amplitude, x_0, fwhm):
        return amplitude * ((fwhm / 2.0) ** 2) / ((x - x_0) ** 2 + (fwhm / 2.0) ** 2)

    @staticmethod
    def fit_deriv(x, amplitude, x_0, fwhm):
        d_amplitude = fwhm**2 / (fwhm**2 + (x - x_0) ** 2)
        d_x_0 = (
            amplitude * d_amplitude * (2 * x - 2 * x_0) / (fwhm**2 + (x - x_0) ** 2)
        )
        d_fwhm = 2 * amplitude * d_amplitude / fwhm * (1 - d_amplitude)
        return [d_amplitude, d_x_0, d_fwhm]

    def bounding_box(self, factor=25):
        x0 = self.x_0
        dx = factor * self.fwhm

        return (x0 - dx, x0 + dx)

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


class Voigt1D(Fittable1DModel):

    x_0 = Parameter(default=0, description="Position of the peak")
    amplitude_L = Parameter(default=1, description="The Lorentzian amplitude")
    fwhm_L = Parameter(
        default=2 / np.pi, description="The Lorentzian full width at half maximum"
    )
    fwhm_G = Parameter(
        default=np.log(2), description="The Gaussian full width at half maximum"
    )

    sqrt_pi = np.sqrt(np.pi)
    sqrt_ln2 = np.sqrt(np.log(2))
    sqrt_ln2pi = np.sqrt(np.log(2) * np.pi)
    _last_z = np.zeros(1, dtype=complex)
    _last_w = np.zeros(1, dtype=float)
    _faddeeva = None

    def __init__(
        self,
        x_0=x_0.default,
        amplitude_L=amplitude_L.default,
        fwhm_L=fwhm_L.default,
        fwhm_G=fwhm_G.default,
        method=None,
        **kwargs,
    ):
        if str(method).lower() == "humlicek2" and HAS_SCIPY:
            warnings.warn(
                f"{method} has been deprecated since Astropy 5.3 and will be removed in a future version.\n"
                "It is recommended to always use the `~scipy.special.wofz` implementation "
                "when `scipy` is installed.",
                AstropyDeprecationWarning,
            )

        if method is None:
            if HAS_SCIPY:
                method = "wofz"
            else:
                method = "humlicek2"

        if str(method).lower() in ("wofz", "scipy"):
            from scipy.special import wofz

            self._faddeeva = wofz
        elif str(method).lower() == "humlicek2":
            self._faddeeva = self._hum2zpf16c
        else:
            raise ValueError(
                f"Not a valid method for Voigt1D Faddeeva function: {method}."
            )
        self.method = self._faddeeva.__name__

        super().__init__(
            x_0=x_0, amplitude_L=amplitude_L, fwhm_L=fwhm_L, fwhm_G=fwhm_G, **kwargs
        )

    def _wrap_wofz(self, z):
        if z.shape == self._last_z.shape and np.allclose(
            z, self._last_z, rtol=1.0e-14, atol=1.0e-15
        ):
            return self._last_w

        self._last_z = (
            z.to_value(u.dimensionless_unscaled) if isinstance(z, u.Quantity) else z
        )
        self._last_w = self._faddeeva(self._last_z)

        return self._last_w

    def evaluate(self, x, x_0, amplitude_L, fwhm_L, fwhm_G):
        z = np.atleast_1d(2 * (x - x_0) + 1j * fwhm_L) * self.sqrt_ln2 / fwhm_G
        return self._wrap_wofz(z).real * self.sqrt_ln2pi / fwhm_G * fwhm_L * amplitude_L

    def fit_deriv(self, x, x_0, amplitude_L, fwhm_L, fwhm_G):
        s = self.sqrt_ln2 / fwhm_G
        z = np.atleast_1d(2 * (x - x_0) + 1j * fwhm_L) * s
        w = self._wrap_wofz(z) * s * fwhm_L * amplitude_L * self.sqrt_pi

        dwdz = -2 * z * w + 2j * s * fwhm_L * amplitude_L

        return [
            -dwdz.real * 2 * s,
            w.real / amplitude_L,
            w.real / fwhm_L - dwdz.imag * s,
            (-w.real - s * (2 * (x - x_0) * dwdz.real - fwhm_L * dwdz.imag)) / fwhm_G,
        ]

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "fwhm_L": inputs_unit[self.inputs[0]],
            "fwhm_G": inputs_unit[self.inputs[0]],
            "amplitude_L": outputs_unit[self.outputs[0]],
        }

    @staticmethod
    def _hum2zpf16c(z, s=10.0):

        # fmt: off
        AA = np.array(
            [
                +46236.3358828121,   -147726.58393079657j,
                -206562.80451354137,  281369.1590631087j,
                +183092.74968253175, -184787.96830696272j,
                -66155.39578477248,   57778.05827983565j,
                +11682.770904216826, -9442.402767960672j,
                -1052.8438624933142,  814.0996198624186j,
                +45.94499030751872,  -34.59751573708725j,
                -0.7616559377907136,  0.5641895835476449j,
            ]
        )

        bb = np.array(
            [
                +7918.06640624997,
                -126689.0625,
                +295607.8125,
                -236486.25,
                +84459.375,
                -15015.0,
                +1365.0,
                -60.0,
                +1.0,
            ]
        )
        # fmt: on

        sqrt_piinv = 1.0 / np.sqrt(np.pi)

        zz = z * z
        w = 1j * (z * (zz * sqrt_piinv - 1.410474)) / (0.75 + zz * (zz - 3.0))

        if np.any(z.imag < s):
            mask = abs(z.real) + z.imag < s

            Z = z[np.where(mask)] + 1.35j
            ZZ = Z * Z

            # fmt: off
            numer = (((((((((((((((AA[15]*Z + AA[14])*Z + AA[13])*Z + AA[12])*Z + AA[11])*Z +
                               AA[10])*Z + AA[9])*Z + AA[8])*Z + AA[7])*Z + AA[6])*Z +
                          AA[5])*Z + AA[4])*Z+AA[3])*Z + AA[2])*Z + AA[1])*Z + AA[0])

            denom = (((((((ZZ + bb[7])*ZZ + bb[6])*ZZ + bb[5])*ZZ+bb[4])*ZZ + bb[3])*ZZ +
                      bb[2])*ZZ + bb[1])*ZZ + bb[0]
            # fmt: on

            np.place(w, mask, numer / denom)

        return w


class Const1D(Fittable1DModel):

    amplitude = Parameter(
        default=1, description="Value of the constant function", mag=True
    )
    linear = True

    @staticmethod
    def evaluate(x, amplitude):
        if amplitude.size == 1:
            x = np.empty_like(amplitude, shape=x.shape, dtype=x.dtype)
            x.fill(amplitude.item())
        else:
            x = amplitude * np.ones_like(x, subok=False)

        if isinstance(amplitude, Quantity):
            return Quantity(x, unit=amplitude.unit, copy=False, subok=True)
        return x

    @staticmethod
    def fit_deriv(x, amplitude):
        d_amplitude = np.ones_like(x)
        return [d_amplitude]

    @property
    def input_units(self):
        return None

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"amplitude": outputs_unit[self.outputs[0]]}


class Const2D(Fittable2DModel):

    amplitude = Parameter(
        default=1, description="Value of the constant function", mag=True
    )
    linear = True

    @staticmethod
    def evaluate(x, y, amplitude):
        if amplitude.size == 1:
            x = np.empty_like(amplitude, shape=x.shape, dtype=x.dtype)
            x.fill(amplitude.item())
        else:
            x = amplitude * np.ones_like(x, subok=False)

        if isinstance(amplitude, Quantity):
            return Quantity(x, unit=amplitude.unit, copy=False, subok=True)
        return x

    @property
    def input_units(self):
        return None

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {"amplitude": outputs_unit[self.outputs[0]]}


class Ellipse2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Value of the ellipse", mag=True)
    x_0 = Parameter(default=0, description="X position of the center of the disk.")
    y_0 = Parameter(default=0, description="Y position of the center of the disk.")
    a = Parameter(default=1, description="The length of the semimajor axis")
    b = Parameter(default=1, description="The length of the semiminor axis")
    theta = Parameter(
        default=0.0,
        description=(
            "Rotation angle either as a float (in radians) or a |Quantity| angle"
        ),
    )

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, a, b, theta):
        xx = x - x_0
        yy = y - y_0
        cost = np.cos(theta)
        sint = np.sin(theta)
        numerator1 = (xx * cost) + (yy * sint)
        numerator2 = -(xx * sint) + (yy * cost)
        in_ellipse = ((numerator1 / a) ** 2 + (numerator2 / b) ** 2) <= 1.0
        result = np.select([in_ellipse], [amplitude])

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        a = self.a
        b = self.b
        theta = self.theta
        dx, dy = ellipse_extent(a, b, theta)

        return ((self.y_0 - dy, self.y_0 + dy), (self.x_0 - dx, self.x_0 + dx))

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "a": inputs_unit[self.inputs[0]],
            "b": inputs_unit[self.inputs[0]],
            "theta": u.rad,
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Disk2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Value of disk function", mag=True)
    x_0 = Parameter(default=0, description="X position of center of the disk")
    y_0 = Parameter(default=0, description="Y position of center of the disk")
    R_0 = Parameter(default=1, description="Radius of the disk")

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, R_0):
        rr = (x - x_0) ** 2 + (y - y_0) ** 2
        result = np.select([rr <= R_0**2], [amplitude])

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        return (
            (self.y_0 - self.R_0, self.y_0 + self.R_0),
            (self.x_0 - self.R_0, self.x_0 + self.R_0),
        )

    @property
    def input_units(self):
        x_unit = self.x_0.input_unit
        y_unit = self.y_0.input_unit

        if x_unit is None and y_unit is None:
            return None
        return {self.inputs[0]: x_unit, self.inputs[1]: y_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "R_0": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Ring2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Value of the disk function", mag=True)
    x_0 = Parameter(default=0, description="X position of center of disc")
    y_0 = Parameter(default=0, description="Y position of center of disc")
    r_in = Parameter(default=1, description="Inner radius of the ring")
    width = Parameter(default=1, description="Width of the ring")

    def __init__(
        self,
        amplitude=amplitude.default,
        x_0=x_0.default,
        y_0=y_0.default,
        r_in=None,
        width=None,
        r_out=None,
        **kwargs,
    ):
        if (r_in is None) and (r_out is None) and (width is None):
            r_in = self.r_in.default
            width = self.width.default
        elif (r_in is not None) and (r_out is None) and (width is None):
            width = self.width.default
        elif (r_in is None) and (r_out is not None) and (width is None):
            r_in = self.r_in.default
            width = r_out - r_in
        elif (r_in is None) and (r_out is None) and (width is not None):
            r_in = self.r_in.default
        elif (r_in is not None) and (r_out is not None) and (width is None):
            width = r_out - r_in
        elif (r_in is None) and (r_out is not None) and (width is not None):
            r_in = r_out - width
        elif (r_in is not None) and (r_out is not None) and (width is not None):
            if np.any(width != (r_out - r_in)):
                raise InputParameterError("Width must be r_out - r_in")

        if np.any(r_in < 0) or np.any(width < 0):
            raise InputParameterError(f"{r_in=} and {width=} must both be >=0")

        super().__init__(
            amplitude=amplitude, x_0=x_0, y_0=y_0, r_in=r_in, width=width, **kwargs
        )

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, r_in, width):
        rr = (x - x_0) ** 2 + (y - y_0) ** 2
        r_range = np.logical_and(rr >= r_in**2, rr <= (r_in + width) ** 2)
        result = np.select([r_range], [amplitude])

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        dr = self.r_in + self.width

        return ((self.y_0 - dr, self.y_0 + dr), (self.x_0 - dr, self.x_0 + dr))

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "r_in": inputs_unit[self.inputs[0]],
            "width": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Box1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Amplitude A", mag=True)
    x_0 = Parameter(default=0, description="Position of center of box function")
    width = Parameter(default=1, description="Width of the box")

    @staticmethod
    def evaluate(x, amplitude, x_0, width):
        inside = np.logical_and(x >= x_0 - width / 2.0, x <= x_0 + width / 2.0)
        return np.select([inside], [amplitude], 0)

    @property
    def bounding_box(self):
        dx = self.width / 2

        return (self.x_0 - dx, self.x_0 + dx)

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    @property
    def return_units(self):
        if self.amplitude.unit is None:
            return None
        return {self.outputs[0]: self.amplitude.unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "width": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Box2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Amplitude", mag=True)
    x_0 = Parameter(
        default=0, description="X position of the center of the box function"
    )
    y_0 = Parameter(
        default=0, description="Y position of the center of the box function"
    )
    x_width = Parameter(default=1, description="Width in x direction of the box")
    y_width = Parameter(default=1, description="Width in y direction of the box")

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, x_width, y_width):
        x_range = np.logical_and(x >= x_0 - x_width / 2.0, x <= x_0 + x_width / 2.0)
        y_range = np.logical_and(y >= y_0 - y_width / 2.0, y <= y_0 + y_width / 2.0)

        result = np.select([np.logical_and(x_range, y_range)], [amplitude], 0)

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        dx = self.x_width / 2
        dy = self.y_width / 2

        return ((self.y_0 - dy, self.y_0 + dy), (self.x_0 - dx, self.x_0 + dx))

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[1]],
            "x_width": inputs_unit[self.inputs[0]],
            "y_width": inputs_unit[self.inputs[1]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Trapezoid1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Amplitude of the trapezoid")
    x_0 = Parameter(default=0, description="Center position of the trapezoid")
    width = Parameter(default=1, description="Width of constant part of the trapezoid")
    slope = Parameter(default=1, description="Slope of the tails of trapezoid")

    @staticmethod
    def evaluate(x, amplitude, x_0, width, slope):
        x2 = x_0 - width / 2.0
        x3 = x_0 + width / 2.0
        x1 = x2 - amplitude / slope
        x4 = x3 + amplitude / slope

        range_a = np.logical_and(x >= x1, x < x2)
        range_b = np.logical_and(x >= x2, x < x3)
        range_c = np.logical_and(x >= x3, x < x4)
        val_a = slope * (x - x1)
        val_b = amplitude
        val_c = slope * (x4 - x)
        result = np.select([range_a, range_b, range_c], [val_a, val_b, val_c])

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        dx = self.width / 2 + self.amplitude / self.slope

        return (self.x_0 - dx, self.x_0 + dx)

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "width": inputs_unit[self.inputs[0]],
            "slope": outputs_unit[self.outputs[0]] / inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class TrapezoidDisk2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Amplitude of the trapezoid")
    x_0 = Parameter(default=0, description="X position of the center of the trapezoid")
    y_0 = Parameter(default=0, description="Y position of the center of the trapezoid")
    R_0 = Parameter(default=1, description="Radius of constant part of trapezoid")
    slope = Parameter(
        default=1, description="Slope of tails of trapezoid in x direction"
    )

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, R_0, slope):
        r = np.sqrt((x - x_0) ** 2 + (y - y_0) ** 2)
        range_1 = r <= R_0
        range_2 = np.logical_and(r > R_0, r <= R_0 + amplitude / slope)
        val_1 = amplitude
        val_2 = amplitude + slope * (R_0 - r)
        result = np.select([range_1, range_2], [val_1, val_2])

        if isinstance(amplitude, Quantity):
            return Quantity(result, unit=amplitude.unit, copy=False, subok=True)
        return result

    @property
    def bounding_box(self):
        dr = self.R_0 + self.amplitude / self.slope

        return ((self.y_0 - dr, self.y_0 + dr), (self.x_0 - dr, self.x_0 + dr))

    @property
    def input_units(self):
        x_unit = self.x_0.input_unit
        y_unit = self.y_0.input_unit

        if x_unit is None and y_unit is None:
            return None

        return {self.inputs[0]: x_unit, self.inputs[1]: y_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit["x"] != inputs_unit["y"]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "R_0": inputs_unit[self.inputs[0]],
            "slope": outputs_unit[self.outputs[0]] / inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class RickerWavelet1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Amplitude (peak) value")
    x_0 = Parameter(default=0, description="Position of the peak")
    sigma = Parameter(default=1, description="Width of the Ricker wavelet")

    @staticmethod
    def evaluate(x, amplitude, x_0, sigma):
        xx_ww = (x - x_0) ** 2 / (2 * sigma**2)
        return amplitude * (1 - 2 * xx_ww) * np.exp(-xx_ww)

    def bounding_box(self, factor=10.0):
        x0 = self.x_0
        dx = factor * self.sigma

        return (x0 - dx, x0 + dx)

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "sigma": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class RickerWavelet2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Amplitude (peak) value")
    x_0 = Parameter(default=0, description="X position of the peak")
    y_0 = Parameter(default=0, description="Y position of the peak")
    sigma = Parameter(default=1, description="Width of the Ricker wavelet")

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, sigma):
        rr_ww = ((x - x_0) ** 2 + (y - y_0) ** 2) / (2 * sigma**2)
        return amplitude * (1 - rr_ww) * np.exp(-rr_ww)

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "sigma": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class AiryDisk2D(Fittable2DModel):

    amplitude = Parameter(
        default=1, description="Amplitude (peak value) of the Airy function"
    )
    x_0 = Parameter(default=0, description="X position of the peak")
    y_0 = Parameter(default=0, description="Y position of the peak")
    radius = Parameter(
        default=1,
        description="The radius of the Airy disk (radius of first zero crossing)",
    )
    _rz = None
    _j1 = None

    @classmethod
    def evaluate(cls, x, y, amplitude, x_0, y_0, radius):
        if cls._rz is None:
            from scipy.special import j1, jn_zeros

            cls._rz = jn_zeros(1, 1)[0] / np.pi
            cls._j1 = j1

        r = np.sqrt((x - x_0) ** 2 + (y - y_0) ** 2) / (radius / cls._rz)

        if isinstance(r, Quantity):
            r = r.to_value(u.dimensionless_unscaled)

        z = np.ones(r.shape)
        rt = np.pi * r[r > 0]
        z[r > 0] = (2.0 * cls._j1(rt) / rt) ** 2

        if isinstance(amplitude, Quantity):
            z = Quantity(z, u.dimensionless_unscaled, copy=False, subok=True)

        z *= amplitude
        return z

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "radius": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Moffat1D(Fittable1DModel):

    amplitude = Parameter(default=1, description="Amplitude of the model")
    x_0 = Parameter(default=0, description="X position of maximum of Moffat model")
    gamma = Parameter(default=1, description="Core width of Moffat model")
    alpha = Parameter(default=1, description="Power index of the Moffat model")

    @property
    def fwhm(self):
        return 2.0 * np.abs(self.gamma) * np.sqrt(2.0 ** (1.0 / self.alpha) - 1.0)

    @staticmethod
    def evaluate(x, amplitude, x_0, gamma, alpha):
        return amplitude * (1 + ((x - x_0) / gamma) ** 2) ** (-alpha)

    @staticmethod
    def fit_deriv(x, amplitude, x_0, gamma, alpha):
        fac = 1 + (x - x_0) ** 2 / gamma**2
        d_A = fac ** (-alpha)
        d_x_0 = 2 * amplitude * alpha * (x - x_0) * d_A / (fac * gamma**2)
        d_gamma = 2 * amplitude * alpha * (x - x_0) ** 2 * d_A / (fac * gamma**3)
        d_alpha = -amplitude * d_A * np.log(fac)
        return [d_A, d_x_0, d_gamma, d_alpha]

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {self.inputs[0]: self.x_0.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "gamma": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Moffat2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Amplitude (peak value) of the model")
    x_0 = Parameter(
        default=0, description="X position of the maximum of the Moffat model"
    )
    y_0 = Parameter(
        default=0, description="Y position of the maximum of the Moffat model"
    )
    gamma = Parameter(default=1, description="Core width of the Moffat model")
    alpha = Parameter(default=1, description="Power index of the Moffat model")

    @property
    def fwhm(self):
        return 2.0 * np.abs(self.gamma) * np.sqrt(2.0 ** (1.0 / self.alpha) - 1.0)

    @staticmethod
    def evaluate(x, y, amplitude, x_0, y_0, gamma, alpha):
        rr_gg = ((x - x_0) ** 2 + (y - y_0) ** 2) / gamma**2
        return amplitude * (1 + rr_gg) ** (-alpha)

    @staticmethod
    def fit_deriv(x, y, amplitude, x_0, y_0, gamma, alpha):
        rr_gg = ((x - x_0) ** 2 + (y - y_0) ** 2) / gamma**2
        d_A = (1 + rr_gg) ** (-alpha)
        d_x_0 = 2 * amplitude * alpha * d_A * (x - x_0) / (gamma**2 * (1 + rr_gg))
        d_y_0 = 2 * amplitude * alpha * d_A * (y - y_0) / (gamma**2 * (1 + rr_gg))
        d_alpha = -amplitude * d_A * np.log(1 + rr_gg)
        d_gamma = 2 * amplitude * alpha * d_A * rr_gg / (gamma * (1 + rr_gg))
        return [d_A, d_x_0, d_y_0, d_gamma, d_alpha]

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        else:
            return {
                self.inputs[0]: self.x_0.input_unit,
                self.inputs[1]: self.y_0.input_unit,
            }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "gamma": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Sersic2D(Fittable2DModel):

    amplitude = Parameter(default=1, description="Surface brightness at r_eff")
    r_eff = Parameter(default=1, description="Effective (half-light) radius")
    n = Parameter(default=4, description="Sersic Index")
    x_0 = Parameter(default=0, description="X position of the center")
    y_0 = Parameter(default=0, description="Y position of the center")
    ellip = Parameter(default=0, description="Ellipticity")
    theta = Parameter(
        default=0.0,
        description=(
            "Rotation angle either as a float (in radians) or a |Quantity| angle"
        ),
    )
    _gammaincinv = None

    @classmethod
    def evaluate(cls, x, y, amplitude, r_eff, n, x_0, y_0, ellip, theta):
        if cls._gammaincinv is None:
            from scipy.special import gammaincinv

            cls._gammaincinv = gammaincinv

        bn = cls._gammaincinv(2.0 * n, 0.5)
        a, b = r_eff, (1 - ellip) * r_eff
        cos_theta, sin_theta = np.cos(theta), np.sin(theta)
        x_maj = (x - x_0) * cos_theta + (y - y_0) * sin_theta
        x_min = -(x - x_0) * sin_theta + (y - y_0) * cos_theta
        z = np.sqrt((x_maj / a) ** 2 + (x_min / b) ** 2)

        return amplitude * np.exp(-bn * (z ** (1 / n) - 1))

    @property
    def input_units(self):
        if self.x_0.input_unit is None:
            return None
        return {
            self.inputs[0]: self.x_0.input_unit,
            self.inputs[1]: self.y_0.input_unit,
        }

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        if inputs_unit[self.inputs[0]] != inputs_unit[self.inputs[1]]:
            raise UnitsError("Units of 'x' and 'y' inputs should match")
        return {
            "x_0": inputs_unit[self.inputs[0]],
            "y_0": inputs_unit[self.inputs[0]],
            "r_eff": inputs_unit[self.inputs[0]],
            "theta": u.rad,
            "amplitude": outputs_unit[self.outputs[0]],
        }


class KingProjectedAnalytic1D(Fittable1DModel):

    amplitude = Parameter(
        default=1,
        bounds=(FLOAT_EPSILON, None),
        description="Amplitude or scaling factor",
    )
    r_core = Parameter(
        default=1, bounds=(FLOAT_EPSILON, None), description="Core Radius"
    )
    r_tide = Parameter(
        default=2, bounds=(FLOAT_EPSILON, None), description="Tidal Radius"
    )

    @property
    def concentration(self):
        return np.log10(np.abs(self.r_tide / self.r_core))

    @staticmethod
    def _core_func(x, r_core, r_tide, power=1):
        return (
            1.0 / np.sqrt(x**2 + r_core**2) ** power
            - 1.0 / np.sqrt(r_tide**2 + r_core**2) ** power
        )

    @staticmethod
    def _filter(x, r_tide, result):
        bounds = (x >= r_tide) | (x < 0)
        result[bounds] = result[bounds] * 0.0

    def evaluate(self, x, amplitude, r_core, r_tide):
        result = amplitude * r_core**2 * self._core_func(x, r_core, r_tide) ** 2
        self._filter(x, r_tide, result)

        return result

    def fit_deriv(self, x, amplitude, r_core, r_tide):
        d_amplitude = r_core**2 * self._core_func(x, r_core, r_tide) ** 2
        self._filter(x, r_tide, d_amplitude)

        d_r_core = (
            -2.0
            * amplitude
            * r_core**3
            * self._core_func(x, r_core, r_tide, power=3)
            * self._core_func(x, r_core, r_tide)
            + 2 * amplitude * r_core * self._core_func(x, r_core, r_tide) ** 2
        )
        self._filter(x, r_tide, d_r_core)

        d_r_tide = (
            2 * amplitude * r_core**2 * r_tide * self._core_func(x, r_core, r_tide)
        ) / (r_core**2 + r_tide**2) ** (3 / 2)
        self._filter(x, r_tide, d_r_tide)

        return [d_amplitude, d_r_core, d_r_tide]

    @property
    def bounding_box(self):
        return (0 * self.r_tide, 1 * self.r_tide)

    @property
    def input_units(self):
        if self.r_core.input_unit is None:
            return None
        return {self.inputs[0]: self.r_core.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "r_core": inputs_unit[self.inputs[0]],
            "r_tide": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Logarithmic1D(Fittable1DModel):

    amplitude = Parameter(default=1)
    tau = Parameter(default=1)

    @staticmethod
    def evaluate(x, amplitude, tau):
        return amplitude * np.log(x / tau)

    @staticmethod
    def fit_deriv(x, amplitude, tau):
        d_amplitude = np.log(x / tau)
        d_tau = np.zeros(x.shape) - (amplitude / tau)
        return [d_amplitude, d_tau]

    @property
    def inverse(self):
        new_amplitude = self.tau
        new_tau = self.amplitude
        return Exponential1D(amplitude=new_amplitude, tau=new_tau)

    @tau.validator
    def tau(self, val):
        if np.all(val == 0):
            raise ValueError("0 is not an allowed value for tau")

    @property
    def input_units(self):
        if self.tau.input_unit is None:
            return None
        return {self.inputs[0]: self.tau.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "tau": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }


class Exponential1D(Fittable1DModel):

    amplitude = Parameter(default=1)
    tau = Parameter(default=1)

    @staticmethod
    def evaluate(x, amplitude, tau):
        return amplitude * np.exp(x / tau)

    @staticmethod
    def fit_deriv(x, amplitude, tau):
        d_amplitude = np.exp(x / tau)
        d_tau = -amplitude * (x / tau**2) * np.exp(x / tau)
        return [d_amplitude, d_tau]

    @property
    def inverse(self):
        new_amplitude = self.tau
        new_tau = self.amplitude
        return Logarithmic1D(amplitude=new_amplitude, tau=new_tau)

    @tau.validator
    def tau(self, val):
        if np.all(val == 0):
            raise ValueError("0 is not an allowed value for tau")

    @property
    def input_units(self):
        if self.tau.input_unit is None:
            return None
        return {self.inputs[0]: self.tau.input_unit}

    def _parameter_units_for_data_units(self, inputs_unit, outputs_unit):
        return {
            "tau": inputs_unit[self.inputs[0]],
            "amplitude": outputs_unit[self.outputs[0]],
        }
