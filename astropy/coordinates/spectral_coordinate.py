import warnings
from textwrap import indent

import numpy as np

import astropy.units as u
from astropy.constants import c
from astropy.coordinates import (
    ICRS,
    CartesianDifferential,
    CartesianRepresentation,
    SkyCoord,
)
from astropy.coordinates.baseframe import BaseCoordinateFrame, frame_transform_graph
from astropy.coordinates.spectral_quantity import SpectralQuantity
from astropy.utils.exceptions import AstropyUserWarning

__all__ = ["SpectralCoord"]


class NoVelocityWarning(AstropyUserWarning):
    pass


class NoDistanceWarning(AstropyUserWarning):
    pass


KMS = u.km / u.s
ZERO_VELOCITIES = CartesianDifferential([0, 0, 0] * KMS)

DEFAULT_DISTANCE = 1e6 * u.kpc

__doctest_skip__ = ["SpectralCoord.*"]


def _apply_relativistic_doppler_shift(scoord, velocity):
    squantity = scoord.view(SpectralQuantity)

    beta = velocity / c
    doppler_factor = np.sqrt((1 + beta) / (1 - beta))

    if squantity.unit.is_equivalent(u.m):
        return squantity * doppler_factor
    elif (
        squantity.unit.is_equivalent(u.Hz)
        or squantity.unit.is_equivalent(u.eV)
        or squantity.unit.is_equivalent(1 / u.m)
    ):
        return squantity / doppler_factor
    elif squantity.unit.is_equivalent(KMS):
        return (squantity.to(u.Hz) / doppler_factor).to(squantity.unit)
    else:  # pragma: no cover
        raise RuntimeError(
            f"Unexpected units in velocity shift: {squantity.unit}. This should not"
            " happen, so please report this in the astropy issue tracker!"
        )


def update_differentials_to_match(
    original, velocity_reference, preserve_observer_frame=False
):
    if not velocity_reference.data.differentials:
        raise ValueError("Reference frame has no velocities")

    if "obstime" in velocity_reference.frame_attributes and hasattr(
        original, "obstime"
    ):
        velocity_reference = velocity_reference.replicate(obstime=original.obstime)


    original_icrs = original.transform_to(ICRS())
    velocity_reference_icrs = velocity_reference.transform_to(ICRS())

    differentials = velocity_reference_icrs.data.represent_as(
        CartesianRepresentation, CartesianDifferential
    ).differentials

    data_with_differentials = original_icrs.data.represent_as(
        CartesianRepresentation
    ).with_differentials(differentials)

    final_icrs = original_icrs.realize_frame(data_with_differentials)

    if preserve_observer_frame:
        final = final_icrs.transform_to(original)
    else:
        final = final_icrs.transform_to(velocity_reference)

    return final.replicate(
        representation_type=CartesianRepresentation,
        differential_type=CartesianDifferential,
    )


def attach_zero_velocities(coord):
    new_data = coord.cartesian.with_differentials(ZERO_VELOCITIES)
    return coord.realize_frame(new_data)


def _get_velocities(coord):
    if "s" in coord.data.differentials:
        return coord.velocity
    else:
        return ZERO_VELOCITIES


class SpectralCoord(SpectralQuantity):

    @u.quantity_input(radial_velocity=u.km / u.s)
    def __new__(
        cls,
        value,
        unit=None,
        observer=None,
        target=None,
        radial_velocity=None,
        redshift=None,
        **kwargs,
    ):
        obj = super().__new__(cls, value, unit=unit, **kwargs)

        if target is not None and observer is not None:
            if radial_velocity is not None or redshift is not None:
                raise ValueError(
                    "Cannot specify radial velocity or redshift if both "
                    "target and observer are specified"
                )

        if redshift is not None:
            if radial_velocity is not None:
                raise ValueError("Cannot set both a radial velocity and redshift")
            redshift = u.Quantity(redshift)
            if not redshift.unit.is_equivalent(u.one):
                raise u.UnitsError("redshift should be dimensionless")
            radial_velocity = redshift.to(u.km / u.s, u.doppler_redshift())

        if observer is None:
            observer = getattr(value, "observer", None)
        if target is None:
            target = getattr(value, "target", None)

        if observer is None or target is None:
            if radial_velocity is None:
                radial_velocity = getattr(value, "radial_velocity", None)

        obj._radial_velocity = radial_velocity
        obj._observer = cls._validate_coordinate(observer, label="observer")
        obj._target = cls._validate_coordinate(target, label="target")

        return obj

    def __array_finalize__(self, obj):
        super().__array_finalize__(obj)
        self._radial_velocity = getattr(obj, "_radial_velocity", None)
        self._observer = getattr(obj, "_observer", None)
        self._target = getattr(obj, "_target", None)

    @staticmethod
    def _validate_coordinate(coord, label=""):
        if coord is None:
            return

        if not issubclass(coord.__class__, BaseCoordinateFrame):
            if isinstance(coord, SkyCoord):
                coord = coord.frame
            else:
                raise TypeError(
                    f"{label} must be a SkyCoord or coordinate frame instance"
                )

        with np.errstate(all="ignore"):
            distance = getattr(coord, "distance", None)
        if distance is not None and distance.unit.physical_type == "dimensionless":
            coord = SkyCoord(coord, distance=DEFAULT_DISTANCE)
            warnings.warn(
                "Distance on coordinate object is dimensionless, an "
                f"arbitrary distance value of {DEFAULT_DISTANCE} will be set instead.",
                NoDistanceWarning,
            )

        if "s" not in coord.data.differentials:
            warnings.warn(
                f"No velocity defined on frame, assuming {ZERO_VELOCITIES}.",
                NoVelocityWarning,
            )

            coord = attach_zero_velocities(coord)

        return coord

    def replicate(
        self,
        value=None,
        unit=None,
        observer=None,
        target=None,
        radial_velocity=None,
        redshift=None,
        doppler_convention=None,
        doppler_rest=None,
        copy=False,
    ):
        if isinstance(value, u.Quantity):
            if unit is not None:
                raise ValueError(
                    "Cannot specify value as a Quantity and also specify unit"
                )
            else:
                value, unit = value.value, value.unit

        value = value if value is not None else self.value
        unit = unit or self.unit
        observer = self._validate_coordinate(observer) or self.observer
        target = self._validate_coordinate(target) or self.target
        doppler_convention = doppler_convention or self.doppler_convention
        doppler_rest = doppler_rest or self.doppler_rest

        if copy:
            value = value.copy()

        if (
            (self.observer is None or self.target is None)
            and radial_velocity is None
            and redshift is None
        ):
            radial_velocity = self.radial_velocity

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", NoVelocityWarning)
            return self.__class__(
                value=value,
                unit=unit,
                observer=observer,
                target=target,
                radial_velocity=radial_velocity,
                redshift=redshift,
                doppler_convention=doppler_convention,
                doppler_rest=doppler_rest,
                copy=False,
            )

    @property
    def quantity(self):
        return self.view(u.Quantity)

    @property
    def observer(self):
        return self._observer

    @observer.setter
    def observer(self, value):
        if self.observer is not None:
            raise ValueError("observer has already been set")

        self._observer = self._validate_coordinate(value, label="observer")

        if self._target is not None:
            self._radial_velocity = None

    @property
    def target(self):
        return self._target

    @target.setter
    def target(self, value):
        if self.target is not None:
            raise ValueError("target has already been set")

        self._target = self._validate_coordinate(value, label="target")

        if self._observer is not None:
            self._radial_velocity = None

    @property
    def radial_velocity(self):
        if self._observer is None or self._target is None:
            if self._radial_velocity is None:
                return 0 * KMS
            else:
                return self._radial_velocity
        else:
            return self._calculate_radial_velocity(
                self._observer, self._target, as_scalar=True
            )

    @property
    def redshift(self):
        return self.radial_velocity.to(u.dimensionless_unscaled, u.doppler_redshift())

    @staticmethod
    def _calculate_radial_velocity(observer, target, as_scalar=False):
        observer_icrs = observer.transform_to(ICRS())
        target_icrs = target.transform_to(ICRS())

        pos_hat = SpectralCoord._normalized_position_vector(observer_icrs, target_icrs)

        d_vel = target_icrs.velocity - observer_icrs.velocity

        vel_mag = pos_hat.dot(d_vel)

        if as_scalar:
            return vel_mag
        else:
            return vel_mag * pos_hat

    @staticmethod
    def _normalized_position_vector(observer, target):
        d_pos = (
            target.cartesian.without_differentials()
            - observer.cartesian.without_differentials()
        )

        dp_norm = d_pos.norm()

        dp_norm[dp_norm == 0] = 1 * dp_norm.unit

        pos_hat = d_pos / dp_norm

        return pos_hat

    @u.quantity_input(velocity=u.km / u.s)
    def with_observer_stationary_relative_to(
        self, frame, velocity=None, preserve_observer_frame=False
    ):
        if self.observer is None or self.target is None:
            raise ValueError(
                "This method can only be used if both observer "
                "and target are defined on the SpectralCoord."
            )

        if isinstance(frame, SkyCoord):
            frame = frame.frame

        if isinstance(frame, BaseCoordinateFrame):
            if not frame.has_data:
                frame = frame.realize_frame(
                    CartesianRepresentation(0 * u.km, 0 * u.km, 0 * u.km)
                )

            if frame.data.differentials:
                if velocity is not None:
                    raise ValueError(
                        "frame already has differentials, cannot also specify velocity"
                    )
            else:
                if velocity is None:
                    differentials = ZERO_VELOCITIES
                else:
                    differentials = CartesianDifferential(velocity)
                frame = frame.realize_frame(
                    frame.data.with_differentials(differentials)
                )

        if isinstance(frame, (type, str)):
            if isinstance(frame, type):
                frame_cls = frame
            elif isinstance(frame, str):
                frame_cls = frame_transform_graph.lookup_name(frame)
            if velocity is None:
                velocity = 0 * u.m / u.s, 0 * u.m / u.s, 0 * u.m / u.s
            elif velocity.shape != (3,):
                raise ValueError("velocity should be a Quantity vector with 3 elements")
            frame = frame_cls(
                0 * u.m,
                0 * u.m,
                0 * u.m,
                *velocity,
                representation_type="cartesian",
                differential_type="cartesian",
            )

        observer = update_differentials_to_match(
            self.observer, frame, preserve_observer_frame=preserve_observer_frame
        )

        init_obs_vel = self._calculate_radial_velocity(
            self.observer, self.target, as_scalar=True
        )
        fin_obs_vel = self._calculate_radial_velocity(
            observer, self.target, as_scalar=True
        )

        new_data = _apply_relativistic_doppler_shift(self, fin_obs_vel - init_obs_vel)

        new_coord = self.replicate(value=new_data, observer=observer)

        return new_coord

    def with_radial_velocity_shift(self, target_shift=None, observer_shift=None):
        if observer_shift is not None and (
            self.target is None or self.observer is None
        ):
            raise ValueError(
                "Both an observer and target must be defined "
                "before applying a velocity shift."
            )

        for arg in [x for x in [target_shift, observer_shift] if x is not None]:
            if isinstance(arg, u.Quantity) and not arg.unit.is_equivalent((u.one, KMS)):
                raise u.UnitsError(
                    "Argument must have unit physical type 'speed' for radial velocty"
                    " or 'dimensionless' for redshift."
                )


        if target_shift is None:
            if self._observer is None or self._target is None:
                return self.replicate()
            target_shift = 0 * KMS
        else:
            target_shift = u.Quantity(target_shift)
            if target_shift.unit.physical_type == "dimensionless":
                target_shift = target_shift.to(u.km / u.s, u.doppler_redshift())
            if self._observer is None or self._target is None:
                return self.replicate(
                    value=_apply_relativistic_doppler_shift(self, target_shift),
                    radial_velocity=self.radial_velocity + target_shift,
                )

        if observer_shift is None:
            observer_shift = 0 * KMS
        else:
            observer_shift = u.Quantity(observer_shift)
            if observer_shift.unit.physical_type == "dimensionless":
                observer_shift = observer_shift.to(u.km / u.s, u.doppler_redshift())

        target_icrs = self._target.transform_to(ICRS())
        observer_icrs = self._observer.transform_to(ICRS())

        pos_hat = SpectralCoord._normalized_position_vector(observer_icrs, target_icrs)

        target_velocity = _get_velocities(target_icrs) + target_shift * pos_hat
        observer_velocity = _get_velocities(observer_icrs) + observer_shift * pos_hat

        target_velocity = CartesianDifferential(target_velocity.xyz)
        observer_velocity = CartesianDifferential(observer_velocity.xyz)

        new_target = target_icrs.realize_frame(
            target_icrs.cartesian.with_differentials(target_velocity)
        ).transform_to(self._target)

        new_observer = observer_icrs.realize_frame(
            observer_icrs.cartesian.with_differentials(observer_velocity)
        ).transform_to(self._observer)

        init_obs_vel = self._calculate_radial_velocity(
            observer_icrs, target_icrs, as_scalar=True
        )
        fin_obs_vel = self._calculate_radial_velocity(
            new_observer, new_target, as_scalar=True
        )

        new_data = _apply_relativistic_doppler_shift(self, fin_obs_vel - init_obs_vel)

        return self.replicate(value=new_data, observer=new_observer, target=new_target)

    def to_rest(self):
        if self.observer is not None and self.target is not None:
            return self.with_observer_stationary_relative_to(self.target)

        result = _apply_relativistic_doppler_shift(self, -self.radial_velocity)

        return self.replicate(value=result, radial_velocity=0.0 * KMS, redshift=None)

    def __repr__(self):
        prefixstr = "<" + self.__class__.__name__ + " "

        try:
            radial_velocity = self.radial_velocity
            redshift = self.redshift
        except ValueError:
            radial_velocity = redshift = "Undefined"

        repr_items = [f"{prefixstr}"]

        if self.observer is not None:
            observer_repr = indent(repr(self.observer), 14 * " ").lstrip()
            repr_items.append(f"    observer: {observer_repr}")

        if self.target is not None:
            target_repr = indent(repr(self.target), 12 * " ").lstrip()
            repr_items.append(f"    target: {target_repr}")

        if (
            self._observer is not None and self._target is not None
        ) or self._radial_velocity is not None:
            if self.observer is not None and self.target is not None:
                repr_items.append("    observer to target (computed from above):")
            else:
                repr_items.append("    observer to target:")
            repr_items.append(f"      radial_velocity={radial_velocity}")
            repr_items.append(f"      redshift={redshift}")

        if self.doppler_rest is not None or self.doppler_convention is not None:
            repr_items.append(f"    doppler_rest={self.doppler_rest}")
            repr_items.append(f"    doppler_convention={self.doppler_convention}")

        arrstr = np.array2string(self.view(np.ndarray), separator=", ", prefix="  ")

        if len(repr_items) == 1:
            repr_items[0] += f"{arrstr}{self._unitstr:s}"
        else:
            repr_items[1] = "   (" + repr_items[1].lstrip()
            repr_items[-1] += ")"
            repr_items.append(f"  {arrstr}{self._unitstr:s}")

        return "\n".join(repr_items) + ">"
