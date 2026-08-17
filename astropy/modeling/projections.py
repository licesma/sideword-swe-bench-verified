# pylint: disable=invalid-name


import abc
from itertools import chain, product

import numpy as np

from astropy import units as u
from astropy import wcs

from .core import Model
from .parameters import InputParameterError, Parameter
from .utils import _to_orig_unit, _to_radian

_PROJ_NAME_CODE = [
    ("ZenithalPerspective", "AZP"),
    ("SlantZenithalPerspective", "SZP"),
    ("Gnomonic", "TAN"),
    ("Stereographic", "STG"),
    ("SlantOrthographic", "SIN"),
    ("ZenithalEquidistant", "ARC"),
    ("ZenithalEqualArea", "ZEA"),
    ("Airy", "AIR"),
    ("CylindricalPerspective", "CYP"),
    ("CylindricalEqualArea", "CEA"),
    ("PlateCarree", "CAR"),
    ("Mercator", "MER"),
    ("SansonFlamsteed", "SFL"),
    ("Parabolic", "PAR"),
    ("Molleweide", "MOL"),
    ("HammerAitoff", "AIT"),
    ("ConicPerspective", "COP"),
    ("ConicEqualArea", "COE"),
    ("ConicEquidistant", "COD"),
    ("ConicOrthomorphic", "COO"),
    ("BonneEqualArea", "BON"),
    ("Polyconic", "PCO"),
    ("TangentialSphericalCube", "TSC"),
    ("COBEQuadSphericalCube", "CSC"),
    ("QuadSphericalCube", "QSC"),
    ("HEALPix", "HPX"),
    ("HEALPixPolar", "XPH"),
]

_NOT_SUPPORTED_PROJ_CODES = ["ZPN"]

_PROJ_NAME_CODE_MAP = dict(_PROJ_NAME_CODE)

projcodes = [code for _, code in _PROJ_NAME_CODE]


__all__ = [
    "Projection",
    "Pix2SkyProjection",
    "Sky2PixProjection",
    "Zenithal",
    "Cylindrical",
    "PseudoCylindrical",
    "Conic",
    "PseudoConic",
    "QuadCube",
    "HEALPix",
    "AffineTransformation2D",
    "projcodes",
] + list(map("_".join, product(["Pix2Sky", "Sky2Pix"], chain(*_PROJ_NAME_CODE))))


class _ParameterDS(Parameter):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dirty = True

    def validate(self, value):
        super().validate(value)
        self.dirty = True


class Projection(Model):

    r0 = 180 * u.deg / np.pi

    _separable = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._prj = wcs.Prjprm()

    @property
    @abc.abstractmethod
    def inverse(self):
        pass

    @property
    def prjprm(self):
        self._update_prj()
        return self._prj

    def _update_prj(self):
        if not self.param_names:
            return

        pv = []
        dirty = False

        for p in self.param_names:
            param = getattr(self, p)
            pv.append(float(param.value))
            dirty |= param.dirty
            param.dirty = False

        if dirty:
            self._prj.pv = None, *pv
            self._prj.set()


class Pix2SkyProjection(Projection):

    n_inputs = 2
    n_outputs = 2

    _input_units_strict = True
    _input_units_allow_dimensionless = True

    def __new__(cls, *args, **kwargs):
        long_name = cls.name.split("_")[1]
        cls.prj_code = _PROJ_NAME_CODE_MAP[long_name]
        return super().__new__(cls)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._prj.code = self.prj_code
        self._update_prj()
        if not self.param_names:
            self._prj.set()

        self.inputs = ("x", "y")
        self.outputs = ("phi", "theta")

    @property
    def input_units(self):
        return {self.inputs[0]: u.deg, self.inputs[1]: u.deg}

    @property
    def return_units(self):
        return {self.outputs[0]: u.deg, self.outputs[1]: u.deg}

    def evaluate(self, x, y, *args, **kwargs):
        self._update_prj()
        return self._prj.prjx2s(x, y)

    @property
    def inverse(self):
        pv = [getattr(self, param).value for param in self.param_names]
        return self._inv_cls(*pv)


class Sky2PixProjection(Projection):

    n_inputs = 2
    n_outputs = 2

    _input_units_strict = True
    _input_units_allow_dimensionless = True

    def __new__(cls, *args, **kwargs):
        long_name = cls.name.split("_")[1]
        cls.prj_code = _PROJ_NAME_CODE_MAP[long_name]
        return super().__new__(cls)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._prj.code = self.prj_code
        self._update_prj()
        if not self.param_names:
            self._prj.set()

        self.inputs = ("phi", "theta")
        self.outputs = ("x", "y")

    @property
    def input_units(self):
        return {self.inputs[0]: u.deg, self.inputs[1]: u.deg}

    @property
    def return_units(self):
        return {self.outputs[0]: u.deg, self.outputs[1]: u.deg}

    def evaluate(self, phi, theta, *args, **kwargs):
        self._update_prj()
        return self._prj.prjs2x(phi, theta)

    @property
    def inverse(self):
        pv = [getattr(self, param).value for param in self.param_names]
        return self._inv_cls(*pv)


class Zenithal(Projection):
    pass


class Pix2Sky_ZenithalPerspective(Pix2SkyProjection, Zenithal):

    mu = _ParameterDS(
        default=0.0, description="Distance from point of projection to center of sphere"
    )
    gamma = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="Look angle γ in degrees (Default = 0°)",
    )

    @mu.validator
    def mu(self, value):
        if np.any(np.equal(value, -1.0)):
            raise InputParameterError(
                "Zenithal perspective projection is not defined for mu = -1"
            )


class Sky2Pix_ZenithalPerspective(Sky2PixProjection, Zenithal):

    mu = _ParameterDS(
        default=0.0, description="Distance from point of projection to center of sphere"
    )
    gamma = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="Look angle γ in degrees (Default=0°)",
    )

    @mu.validator
    def mu(self, value):
        if np.any(np.equal(value, -1.0)):
            raise InputParameterError(
                "Zenithal perspective projection is not defined for mu = -1"
            )


class Pix2Sky_SlantZenithalPerspective(Pix2SkyProjection, Zenithal):

    mu = _ParameterDS(
        default=0.0, description="Distance from point of projection to center of sphere"
    )
    phi0 = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="The longitude φ₀ of the reference point in degrees (Default=0°)",
    )
    theta0 = _ParameterDS(
        default=90.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="The latitude θ₀ of the reference point, in degrees (Default=0°)",
    )

    @mu.validator
    def mu(self, value):
        if np.any(np.equal(value, -1.0)):
            raise InputParameterError(
                "Zenithal perspective projection is not defined for mu = -1"
            )


class Sky2Pix_SlantZenithalPerspective(Sky2PixProjection, Zenithal):

    mu = _ParameterDS(
        default=0.0, description="Distance from point of projection to center of sphere"
    )
    phi0 = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="The longitude φ₀ of the reference point in degrees",
    )
    theta0 = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="The latitude θ₀ of the reference point, in degrees",
    )

    @mu.validator
    def mu(self, value):
        if np.any(np.equal(value, -1.0)):
            raise InputParameterError(
                "Zenithal perspective projection is not defined for mu = -1"
            )


class Pix2Sky_Gnomonic(Pix2SkyProjection, Zenithal):
    pass


class Sky2Pix_Gnomonic(Sky2PixProjection, Zenithal):
    pass


class Pix2Sky_Stereographic(Pix2SkyProjection, Zenithal):
    pass


class Sky2Pix_Stereographic(Sky2PixProjection, Zenithal):
    pass


class Pix2Sky_SlantOrthographic(Pix2SkyProjection, Zenithal):

    xi = _ParameterDS(default=0.0, description="Obliqueness parameter")
    eta = _ParameterDS(default=0.0, description="Obliqueness parameter")


class Sky2Pix_SlantOrthographic(Sky2PixProjection, Zenithal):

    xi = _ParameterDS(default=0.0)
    eta = _ParameterDS(default=0.0)


class Pix2Sky_ZenithalEquidistant(Pix2SkyProjection, Zenithal):
    pass


class Sky2Pix_ZenithalEquidistant(Sky2PixProjection, Zenithal):
    pass


class Pix2Sky_ZenithalEqualArea(Pix2SkyProjection, Zenithal):
    pass


class Sky2Pix_ZenithalEqualArea(Sky2PixProjection, Zenithal):
    pass


class Pix2Sky_Airy(Pix2SkyProjection, Zenithal):

    theta_b = _ParameterDS(default=90.0)


class Sky2Pix_Airy(Sky2PixProjection, Zenithal):

    theta_b = _ParameterDS(
        default=90.0,
        description="The latitude at which to minimize the error,in degrees",
    )


class Cylindrical(Projection):

    _separable = True


class Pix2Sky_CylindricalPerspective(Pix2SkyProjection, Cylindrical):

    mu = _ParameterDS(default=1.0)
    lam = _ParameterDS(default=1.0)

    @mu.validator
    def mu(self, value):
        if np.any(value == -self.lam):
            raise InputParameterError("CYP projection is not defined for mu = -lambda")

    @lam.validator
    def lam(self, value):
        if np.any(value == -self.mu):
            raise InputParameterError("CYP projection is not defined for lambda = -mu")


class Sky2Pix_CylindricalPerspective(Sky2PixProjection, Cylindrical):

    mu = _ParameterDS(
        default=1.0, description="Distance from center of sphere in spherical radii"
    )
    lam = _ParameterDS(
        default=1.0, description="Radius of the cylinder in spherical radii"
    )

    @mu.validator
    def mu(self, value):
        if np.any(value == -self.lam):
            raise InputParameterError("CYP projection is not defined for mu = -lambda")

    @lam.validator
    def lam(self, value):
        if np.any(value == -self.mu):
            raise InputParameterError("CYP projection is not defined for lambda = -mu")


class Pix2Sky_CylindricalEqualArea(Pix2SkyProjection, Cylindrical):

    lam = _ParameterDS(default=1)


class Sky2Pix_CylindricalEqualArea(Sky2PixProjection, Cylindrical):

    lam = _ParameterDS(default=1)


class Pix2Sky_PlateCarree(Pix2SkyProjection, Cylindrical):

    @staticmethod
    def evaluate(x, y):
        phi = np.array(x)
        theta = np.array(y)
        return phi, theta


class Sky2Pix_PlateCarree(Sky2PixProjection, Cylindrical):

    @staticmethod
    def evaluate(phi, theta):
        x = np.array(phi)
        y = np.array(theta)
        return x, y


class Pix2Sky_Mercator(Pix2SkyProjection, Cylindrical):
    pass


class Sky2Pix_Mercator(Sky2PixProjection, Cylindrical):
    pass


class PseudoCylindrical(Projection):

    _separable = True


class Pix2Sky_SansonFlamsteed(Pix2SkyProjection, PseudoCylindrical):
    pass


class Sky2Pix_SansonFlamsteed(Sky2PixProjection, PseudoCylindrical):
    pass


class Pix2Sky_Parabolic(Pix2SkyProjection, PseudoCylindrical):
    pass


class Sky2Pix_Parabolic(Sky2PixProjection, PseudoCylindrical):
    pass


class Pix2Sky_Molleweide(Pix2SkyProjection, PseudoCylindrical):
    pass


class Sky2Pix_Molleweide(Sky2PixProjection, PseudoCylindrical):
    pass


class Pix2Sky_HammerAitoff(Pix2SkyProjection, PseudoCylindrical):
    pass


class Sky2Pix_HammerAitoff(Sky2PixProjection, PseudoCylindrical):
    pass


class Conic(Projection):

    sigma = _ParameterDS(default=90.0, getter=_to_orig_unit, setter=_to_radian)
    delta = _ParameterDS(default=0.0, getter=_to_orig_unit, setter=_to_radian)


class Pix2Sky_ConicPerspective(Pix2SkyProjection, Conic):
    pass


class Sky2Pix_ConicPerspective(Sky2PixProjection, Conic):
    pass


class Pix2Sky_ConicEqualArea(Pix2SkyProjection, Conic):
    pass


class Sky2Pix_ConicEqualArea(Sky2PixProjection, Conic):
    pass


class Pix2Sky_ConicEquidistant(Pix2SkyProjection, Conic):
    pass


class Sky2Pix_ConicEquidistant(Sky2PixProjection, Conic):
    pass


class Pix2Sky_ConicOrthomorphic(Pix2SkyProjection, Conic):
    pass


class Sky2Pix_ConicOrthomorphic(Sky2PixProjection, Conic):
    pass


class PseudoConic(Projection):
    pass


class Pix2Sky_BonneEqualArea(Pix2SkyProjection, PseudoConic):

    _separable = True

    theta1 = _ParameterDS(default=0.0, getter=_to_orig_unit, setter=_to_radian)


class Sky2Pix_BonneEqualArea(Sky2PixProjection, PseudoConic):

    _separable = True

    theta1 = _ParameterDS(
        default=0.0,
        getter=_to_orig_unit,
        setter=_to_radian,
        description="Bonne conformal latitude, in degrees",
    )


class Pix2Sky_Polyconic(Pix2SkyProjection, PseudoConic):
    pass


class Sky2Pix_Polyconic(Sky2PixProjection, PseudoConic):
    pass


class QuadCube(Projection):
    pass


class Pix2Sky_TangentialSphericalCube(Pix2SkyProjection, QuadCube):
    pass


class Sky2Pix_TangentialSphericalCube(Sky2PixProjection, QuadCube):
    pass


class Pix2Sky_COBEQuadSphericalCube(Pix2SkyProjection, QuadCube):
    pass


class Sky2Pix_COBEQuadSphericalCube(Sky2PixProjection, QuadCube):
    pass


class Pix2Sky_QuadSphericalCube(Pix2SkyProjection, QuadCube):
    pass


class Sky2Pix_QuadSphericalCube(Sky2PixProjection, QuadCube):
    pass


class HEALPix(Projection):
    pass


class Pix2Sky_HEALPix(Pix2SkyProjection, HEALPix):

    _separable = True

    H = _ParameterDS(
        default=4.0, description="The number of facets in longitude direction."
    )
    X = _ParameterDS(
        default=3.0, description="The number of facets in latitude direction."
    )


class Sky2Pix_HEALPix(Sky2PixProjection, HEALPix):

    _separable = True

    H = _ParameterDS(
        default=4.0, description="The number of facets in longitude direction."
    )
    X = _ParameterDS(
        default=3.0, description="The number of facets in latitude direction."
    )


class Pix2Sky_HEALPixPolar(Pix2SkyProjection, HEALPix):
    pass


class Sky2Pix_HEALPixPolar(Sky2PixProjection, HEALPix):
    pass


class AffineTransformation2D(Model):

    n_inputs = 2
    n_outputs = 2

    standard_broadcasting = False

    _separable = False

    matrix = Parameter(default=[[1.0, 0.0], [0.0, 1.0]])
    translation = Parameter(default=[0.0, 0.0])

    @matrix.validator
    def matrix(self, value):
        if np.shape(value) != (2, 2):
            raise InputParameterError(
                "Expected transformation matrix to be a 2x2 array"
            )

    @translation.validator
    def translation(self, value):
        if not (
            (np.ndim(value) == 1 and np.shape(value) == (2,))
            or (np.ndim(value) == 2 and np.shape(value) == (1, 2))
        ):
            raise InputParameterError(
                "Expected translation vector to be a 2 element row or column "
                "vector array"
            )

    def __init__(self, matrix=matrix, translation=translation, **kwargs):
        super().__init__(matrix=matrix, translation=translation, **kwargs)
        self.inputs = ("x", "y")
        self.outputs = ("x", "y")

    @property
    def inverse(self):
        det = np.linalg.det(self.matrix.value)

        if det == 0:
            raise InputParameterError(
                f"Transformation matrix is singular; {self.__class__.__name__} model"
                " does not have an inverse"
            )

        matrix = np.linalg.inv(self.matrix.value)
        if self.matrix.unit is not None:
            matrix = matrix * self.matrix.unit
        translation = -np.dot(matrix, self.translation.value)
        return self.__class__(matrix=matrix, translation=translation)

    @classmethod
    def evaluate(cls, x, y, matrix, translation):
        if x.shape != y.shape:
            raise ValueError("Expected input arrays to have the same shape")

        shape = x.shape or (1,)
        inarr = np.vstack(
            [np.asarray(x).ravel(), np.asarray(y).ravel(), np.ones(x.size, x.dtype)]
        )

        if inarr.shape[0] != 3 or inarr.ndim != 2:
            raise ValueError("Incompatible input shapes")

        augmented_matrix = cls._create_augmented_matrix(matrix, translation)
        result = np.dot(augmented_matrix, inarr)
        x, y = result[0], result[1]
        x.shape = y.shape = shape

        return x, y

    @staticmethod
    def _create_augmented_matrix(matrix, translation):
        unit = None
        if any([hasattr(translation, "unit"), hasattr(matrix, "unit")]):
            if not all([hasattr(translation, "unit"), hasattr(matrix, "unit")]):
                raise ValueError(
                    "To use AffineTransformation with quantities, "
                    "both matrix and unit need to be quantities."
                )
            unit = translation.unit
            if not (matrix.unit / translation.unit) == u.dimensionless_unscaled:
                raise ValueError("matrix and translation must have the same units.")

        augmented_matrix = np.empty((3, 3), dtype=float)
        augmented_matrix[0:2, 0:2] = matrix
        augmented_matrix[0:2, 2:].flat = translation
        augmented_matrix[2] = [0, 0, 1]
        if unit is not None:
            return augmented_matrix * unit
        return augmented_matrix

    @property
    def input_units(self):
        translation_unit = self.translation.input_unit
        matrix_unit = self.matrix.input_unit

        if translation_unit is None and matrix_unit is None:
            return None
        elif translation_unit is not None:
            return dict(zip(self.inputs, [translation_unit] * 2))
        else:
            return dict(zip(self.inputs, [matrix_unit] * 2))


for long_name, short_name in _PROJ_NAME_CODE:
    globals()["Pix2Sky_" + short_name] = globals()["Pix2Sky_" + long_name]
    globals()["Sky2Pix_" + short_name] = globals()["Sky2Pix_" + long_name]
    globals()["Pix2Sky_" + long_name]._inv_cls = globals()["Sky2Pix_" + long_name]
    globals()["Sky2Pix_" + long_name]._inv_cls = globals()["Pix2Sky_" + long_name]
