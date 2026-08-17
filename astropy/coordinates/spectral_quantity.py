import numpy as np

from astropy.units import Unit
from astropy.units import equivalencies as eq
from astropy.units import si
from astropy.units.decorators import quantity_input
from astropy.units.quantity import Quantity, SpecificTypeQuantity

__all__ = ["SpectralQuantity"]

__doctest_skip__ = ["SpectralQuantity.*"]

KMS = si.km / si.s

SPECTRAL_UNITS = (si.Hz, si.m, si.J, si.m**-1, KMS)

DOPPLER_CONVENTIONS = {
    "radio": eq.doppler_radio,
    "optical": eq.doppler_optical,
    "relativistic": eq.doppler_relativistic,
}


class SpectralQuantity(SpecificTypeQuantity):

    _equivalent_unit = SPECTRAL_UNITS

    _include_easy_conversion_members = True

    def __new__(
        cls, value, unit=None, doppler_rest=None, doppler_convention=None, **kwargs
    ):
        obj = super().__new__(cls, value, unit=unit, **kwargs)

        if doppler_rest is None:
            doppler_rest = getattr(value, "doppler_rest", None)
        if doppler_convention is None:
            doppler_convention = getattr(value, "doppler_convention", None)

        obj._doppler_rest = doppler_rest
        obj._doppler_convention = doppler_convention

        return obj

    def __array_finalize__(self, obj):
        super().__array_finalize__(obj)
        self._doppler_rest = getattr(obj, "_doppler_rest", None)
        self._doppler_convention = getattr(obj, "_doppler_convention", None)

    def __quantity_subclass__(self, unit):
        if unit is self.unit:
            return SpectralQuantity, True
        else:
            return Quantity, False

    def __array_ufunc__(self, function, method, *inputs, **kwargs):
        result = super().__array_ufunc__(function, method, *inputs, **kwargs)
        if (
            (
                function is np.multiply
                or function is np.true_divide
                and inputs[0] is self
            )
            and result.unit == self.unit
            or (
                function in (np.minimum, np.maximum, np.fmax, np.fmin)
                and method in ("reduce", "reduceat")
            )
        ):
            result = result.view(self.__class__)
            result.__array_finalize__(self)
        else:
            if result is self:
                raise TypeError(
                    "Cannot store the result of this operation in"
                    f" {self.__class__.__name__}"
                )
            if result.dtype.kind == "b":
                result = result.view(np.ndarray)
            else:
                result = result.view(Quantity)
        return result

    @property
    def doppler_rest(self):
        return self._doppler_rest

    @doppler_rest.setter
    @quantity_input(value=SPECTRAL_UNITS)
    def doppler_rest(self, value):
        if self._doppler_rest is not None:
            raise AttributeError(
                "doppler_rest has already been set, and cannot be changed. Use the"
                " ``to`` method to convert the spectral values(s) to use a different"
                " rest value"
            )
        self._doppler_rest = value

    @property
    def doppler_convention(self):
        return self._doppler_convention

    @doppler_convention.setter
    def doppler_convention(self, value):
        if self._doppler_convention is not None:
            raise AttributeError(
                "doppler_convention has already been set, and cannot be changed. Use"
                " the ``to`` method to convert the spectral values(s) to use a"
                " different convention"
            )

        if value is not None and value not in DOPPLER_CONVENTIONS:
            raise ValueError(
                "doppler_convention should be one of"
                f" {'/'.join(sorted(DOPPLER_CONVENTIONS))}"
            )

        self._doppler_convention = value

    @quantity_input(doppler_rest=SPECTRAL_UNITS)
    def to(self, unit, equivalencies=[], doppler_rest=None, doppler_convention=None):
        unit = Unit(unit)

        if equivalencies is None:
            result = super().to(unit, equivalencies=None)
            result = result.view(self.__class__)
            result.__array_finalize__(self)
            return result


        if doppler_rest is None:
            doppler_rest = self._doppler_rest

        if doppler_convention is None:
            doppler_convention = self._doppler_convention
        elif doppler_convention not in DOPPLER_CONVENTIONS:
            raise ValueError(
                "doppler_convention should be one of"
                f" {'/'.join(sorted(DOPPLER_CONVENTIONS))}"
            )

        if self.unit.is_equivalent(KMS) and unit.is_equivalent(KMS):

            if doppler_convention is not None and self._doppler_convention is None:
                raise ValueError("Original doppler_convention not set")

            if doppler_rest is not None and self._doppler_rest is None:
                raise ValueError("Original doppler_rest not set")

            if doppler_rest is None and doppler_convention is None:
                result = super().to(unit, equivalencies=equivalencies)
                result = result.view(self.__class__)
                result.__array_finalize__(self)
                return result

            elif (doppler_rest is None) is not (doppler_convention is None):
                raise ValueError(
                    "Either both or neither doppler_rest and doppler_convention should"
                    " be defined for velocity conversions"
                )

            vel_equiv1 = DOPPLER_CONVENTIONS[self._doppler_convention](
                self._doppler_rest
            )

            freq = super().to(si.Hz, equivalencies=equivalencies + vel_equiv1)

            vel_equiv2 = DOPPLER_CONVENTIONS[doppler_convention](doppler_rest)

            result = freq.to(unit, equivalencies=equivalencies + vel_equiv2)

        else:
            additional_equivalencies = eq.spectral()

            if self.unit.is_equivalent(KMS) or unit.is_equivalent(KMS):
                if doppler_convention is None:
                    raise ValueError(
                        "doppler_convention not set, cannot convert to/from velocities"
                    )

                if doppler_rest is None:
                    raise ValueError(
                        "doppler_rest not set, cannot convert to/from velocities"
                    )

                additional_equivalencies = (
                    additional_equivalencies
                    + DOPPLER_CONVENTIONS[doppler_convention](doppler_rest)
                )

            result = super().to(
                unit, equivalencies=equivalencies + additional_equivalencies
            )

        result = result.view(self.__class__)
        result.__array_finalize__(self)
        result._doppler_convention = doppler_convention
        result._doppler_rest = doppler_rest

        return result

    def to_value(self, unit=None, *args, **kwargs):
        if unit is None:
            return self.view(np.ndarray)

        return self.to(unit, *args, **kwargs).value
