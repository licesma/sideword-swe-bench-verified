
from abc import ABCMeta, abstractmethod

import numpy as np

from astropy.units import (
    Quantity,
    Unit,
    UnitBase,
    UnitConversionError,
    UnitsError,
    UnitTypeError,
    dimensionless_unscaled,
)

__all__ = ["FunctionUnitBase", "FunctionQuantity"]

SUPPORTED_UFUNCS = {
    getattr(np.core.umath, ufunc)
    for ufunc in (
        "isfinite",
        "isinf",
        "isnan",
        "sign",
        "signbit",
        "rint",
        "floor",
        "ceil",
        "trunc",
        "_ones_like",
        "ones_like",
        "positive",
    )
    if hasattr(np.core.umath, ufunc)
}


SUPPORTED_FUNCTIONS = {
    getattr(np, function)
    for function in ("clip", "trace", "mean", "min", "max", "round")
}


class FunctionUnitBase(metaclass=ABCMeta):

    @property
    @abstractmethod
    def _default_function_unit(self):
        pass

    @property
    @abstractmethod
    def _quantity_class(self):
        pass

    @abstractmethod
    def from_physical(self, x):
        pass

    @abstractmethod
    def to_physical(self, x):
        pass


    __array_priority__ = 30000

    def __init__(self, physical_unit=None, function_unit=None):
        if physical_unit is None:
            physical_unit = dimensionless_unscaled
        else:
            physical_unit = Unit(physical_unit)
            if not isinstance(physical_unit, UnitBase) or physical_unit.is_equivalent(
                self._default_function_unit
            ):
                raise UnitConversionError(f"{physical_unit} is not a physical unit.")

        if function_unit is None:
            function_unit = self._default_function_unit
        else:
            function_unit = Unit(getattr(function_unit, "function_unit", function_unit))
            if not function_unit.is_equivalent(self._default_function_unit):
                raise UnitConversionError(
                    f"Cannot initialize '{self.__class__.__name__}' instance with "
                    f"function unit '{function_unit}', as it is not equivalent to "
                    f"default function unit '{self._default_function_unit}'."
                )
        self._physical_unit = physical_unit
        self._function_unit = function_unit

    def _copy(self, physical_unit=None):
        if physical_unit is None:
            physical_unit = self.physical_unit
        return self.__class__(physical_unit, self.function_unit)

    @property
    def physical_unit(self):
        return self._physical_unit

    @property
    def function_unit(self):
        return self._function_unit

    @property
    def equivalencies(self):
        return [(self, self.physical_unit, self.to_physical, self.from_physical)]

    def decompose(self, bases=set()):
        return self._copy(self.physical_unit.decompose(bases))

    @property
    def si(self):
        return self._copy(self.physical_unit.si)

    @property
    def cgs(self):
        return self._copy(self.physical_unit.cgs)

    def _get_physical_type_id(self):
        return self.physical_unit._get_physical_type_id()

    @property
    def physical_type(self):
        return self.physical_unit.physical_type

    def is_equivalent(self, other, equivalencies=[]):
        if isinstance(other, tuple):
            return any(self.is_equivalent(u, equivalencies) for u in other)

        other_physical_unit = getattr(
            other,
            "physical_unit",
            (
                dimensionless_unscaled
                if self.function_unit.is_equivalent(other)
                else other
            ),
        )

        return self.physical_unit.is_equivalent(other_physical_unit, equivalencies)

    def to(self, other, value=1.0, equivalencies=[]):
        if other is self.physical_unit:
            return self.to_physical(value)

        other_function_unit = getattr(other, "function_unit", other)
        if self.function_unit.is_equivalent(other_function_unit):
            other_physical_unit = getattr(
                other, "physical_unit", dimensionless_unscaled
            )
            if self.physical_unit != other_physical_unit:
                value_other_physical = self.physical_unit.to(
                    other_physical_unit, self.to_physical(value), equivalencies
                )
                value = self.from_physical(value_other_physical)

            return self.function_unit.to(other_function_unit, value)

        else:
            try:
                return self.physical_unit.to(
                    other, self.to_physical(value), equivalencies
                )
            except UnitConversionError as e:
                if self.function_unit == Unit("mag"):
                    msg = "Did you perhaps subtract magnitudes so the unit got lost?"
                    e.args += (msg,)
                    raise e
                else:
                    raise

    def is_unity(self):
        return False

    def __eq__(self, other):
        return self.physical_unit == getattr(
            other, "physical_unit", dimensionless_unscaled
        ) and self.function_unit == getattr(other, "function_unit", other)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __rlshift__(self, other):
        try:
            return self._quantity_class(other, self, copy=False, subok=True)
        except Exception:
            return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (str, UnitBase, FunctionUnitBase)):
            if self.physical_unit == dimensionless_unscaled:
                return self.function_unit * other
            else:
                raise UnitsError(
                    "Cannot multiply a function unit with a physical dimension "
                    "with any unit."
                )
        else:
            try:
                return self._quantity_class(other, unit=self)
            except Exception:
                return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if isinstance(other, (str, UnitBase, FunctionUnitBase)):
            if self.physical_unit == dimensionless_unscaled:
                return self.function_unit / other
            else:
                raise UnitsError(
                    "Cannot divide a function unit with a physical dimension "
                    "by any unit."
                )
        else:
            try:
                return self._quantity_class(1.0 / other, unit=self)
            except Exception:
                return NotImplemented

    def __rtruediv__(self, other):
        if isinstance(other, (str, UnitBase, FunctionUnitBase)):
            if self.physical_unit == dimensionless_unscaled:
                return other / self.function_unit
            else:
                raise UnitsError(
                    "Cannot divide a function unit with a physical dimension "
                    "into any unit"
                )
        else:
            return NotImplemented

    def __pow__(self, power):
        if power == 0:
            return dimensionless_unscaled
        elif power == 1:
            return self._copy()

        if self.physical_unit == dimensionless_unscaled:
            return self.function_unit**power

        raise UnitsError(
            "Cannot raise a function unit with a physical dimension "
            "to any power but 0 or 1."
        )

    def __pos__(self):
        return self._copy()

    def to_string(self, format="generic", **kwargs):
        supported_formats = (
            "generic",
            "unscaled",
            "latex",
            "latex_inline",
            "unicode",
            "console",
        )
        if format not in supported_formats:
            raise ValueError(
                f"Function units cannot be written in {format} "
                f"format. Only {', '.join(supported_formats)} are supported."
            )
        self_str = self.function_unit.to_string(format, **kwargs)
        pu_str = self.physical_unit.to_string(format, **kwargs)
        if pu_str == "":
            pu_str = "1"
        if format.startswith("latex"):
            self_str += rf"$\mathrm{{\left( {pu_str[1:-1]} \right)}}$"
        else:
            pu_lines = pu_str.splitlines()
            if len(pu_lines) == 1:
                self_str += f"({pu_str})"
            else:
                f = f"{{0:^{len(self_str)+1}s}}{{1:s}}"
                lines = [
                    f.format("", pu_lines[0]),
                    f.format(f"{self_str}(", f"{pu_lines[1]})"),
                ] + [f.format("", line) for line in pu_lines[2:]]
                self_str = "\n".join(lines)
        return self_str

    def __format__(self, format_spec):
        try:
            return self.to_string(format=format_spec)
        except ValueError:
            return format(str(self), format_spec)

    def __str__(self):
        self_str = str(self.function_unit)
        pu_str = str(self.physical_unit)
        if pu_str:
            self_str += f"({pu_str})"
        return self_str

    def __repr__(self):
        if callable(self.function_unit):
            return f'Unit("{self.to_string()}")'

        else:
            return '{}("{}"{})'.format(
                self.__class__.__name__,
                self.physical_unit,
                ""
                if self.function_unit is self._default_function_unit
                else f', unit="{self.function_unit}"',
            )

    def _repr_latex_(self):
        return self.to_string("latex")

    def __hash__(self):
        return hash((self.function_unit, self.physical_unit))


class FunctionQuantity(Quantity):

    _unit_class = None
    """Default `~astropy.units.FunctionUnitBase` subclass.

    This should be overridden by subclasses.
    """

    __array_priority__ = 40000

    _supported_ufuncs = SUPPORTED_UFUNCS
    _supported_functions = SUPPORTED_FUNCTIONS

    def __new__(
        cls,
        value,
        unit=None,
        dtype=np.inexact,
        copy=True,
        order=None,
        subok=False,
        ndmin=0,
    ):
        if unit is not None:
            unit = Unit(unit)

        if not isinstance(unit, FunctionUnitBase):
            value_unit = getattr(value, "unit", None)
            if value_unit is None:
                try:
                    value_unit = value[0].unit
                except Exception:
                    pass
            physical_unit = getattr(value_unit, "physical_unit", value_unit)
            unit = cls._unit_class(physical_unit, function_unit=unit)

        return super().__new__(
            cls,
            value,
            unit,
            dtype=dtype,
            copy=copy,
            order=order,
            subok=subok,
            ndmin=ndmin,
        )

    @property
    def physical(self):
        return self.to(self.unit.physical_unit)

    @property
    def _function_view(self):
        return self._new_view(unit=self.unit.function_unit)

    @property
    def si(self):
        return self.__class__(self.physical.si)

    @property
    def cgs(self):
        return self.__class__(self.physical.cgs)

    def decompose(self, bases=[]):
        return self.__class__(self.physical.decompose(bases))

    def __quantity_subclass__(self, unit):
        if isinstance(unit, FunctionUnitBase):
            return self.__class__, True
        else:
            return super().__quantity_subclass__(unit)[0], False

    def _set_unit(self, unit):
        if not isinstance(unit, self._unit_class):
            try:
                unit = self._unit_class(function_unit=unit or "nonsense")
            except Exception:
                raise UnitTypeError(
                    f"{type(self).__name__} instances require"
                    f" {self._unit_class.__name__} function units, so cannot set it to"
                    f" '{unit}'."
                )

        self._unit = unit

    def __array_ufunc__(self, function, method, *inputs, **kwargs):
        if function not in self._supported_ufuncs:
            raise UnitTypeError(
                f"Cannot use ufunc '{function.__name__}' with function quantities"
            )

        return super().__array_ufunc__(function, method, *inputs, **kwargs)

    def _maybe_new_view(self, result):
        if isinstance(result, Quantity) and result.unit == self.unit:
            return self._new_view(result)
        else:
            return result

    def __mul__(self, other):
        if self.unit.physical_unit == dimensionless_unscaled:
            return self._maybe_new_view(self._function_view * other)

        raise UnitTypeError(
            "Cannot multiply function quantities which are not dimensionless "
            "with anything."
        )

    def __truediv__(self, other):
        if self.unit.physical_unit == dimensionless_unscaled:
            return self._maybe_new_view(self._function_view / other)

        raise UnitTypeError(
            "Cannot divide function quantities which are not dimensionless by anything."
        )

    def __rtruediv__(self, other):
        if self.unit.physical_unit == dimensionless_unscaled:
            return self._maybe_new_view(self._function_view.__rtruediv__(other))

        raise UnitTypeError(
            "Cannot divide function quantities which are not dimensionless "
            "into anything."
        )

    def _comparison(self, other, comparison_func):
        try:
            other_in_own_unit = self._to_own_unit(other, check_precision=False)
        except UnitsError as exc:
            if self.unit.physical_unit != dimensionless_unscaled:
                raise exc

            try:
                other_in_own_unit = self._function_view._to_own_unit(
                    other, check_precision=False
                )
            except Exception:
                raise exc

        except Exception:
            return NotImplemented

        return comparison_func(other_in_own_unit)

    def __eq__(self, other):
        try:
            return self._comparison(other, self.value.__eq__)
        except UnitsError:
            return False

    def __ne__(self, other):
        try:
            return self._comparison(other, self.value.__ne__)
        except UnitsError:
            return True

    def __gt__(self, other):
        return self._comparison(other, self.value.__gt__)

    def __ge__(self, other):
        return self._comparison(other, self.value.__ge__)

    def __lt__(self, other):
        return self._comparison(other, self.value.__lt__)

    def __le__(self, other):
        return self._comparison(other, self.value.__le__)

    def __lshift__(self, other):
        try:
            other = Unit(other, parse_strict="silent")
        except UnitTypeError:
            return NotImplemented

        return self.__class__(self, other, copy=False, subok=True)

    def _wrap_function(self, function, *args, **kwargs):
        if function in self._supported_functions:
            return super()._wrap_function(function, *args, **kwargs)

        if all(
            arg.unit.physical_unit == dimensionless_unscaled
            for arg in (self,) + args
            if (hasattr(arg, "unit") and hasattr(arg.unit, "physical_unit"))
        ):
            args = tuple(getattr(arg, "_function_view", arg) for arg in args)
            return self._function_view._wrap_function(function, *args, **kwargs)

        raise TypeError(
            f"Cannot use method that uses function '{function.__name__}' with "
            "function quantities that are not dimensionless."
        )

    def max(self, axis=None, out=None, keepdims=False):
        return self._wrap_function(np.max, axis, out=out, keepdims=keepdims)

    def min(self, axis=None, out=None, keepdims=False):
        return self._wrap_function(np.min, axis, out=out, keepdims=keepdims)

    def sum(self, axis=None, dtype=None, out=None, keepdims=False):
        return self._wrap_function(np.sum, axis, dtype, out=out, keepdims=keepdims)

    def cumsum(self, axis=None, dtype=None, out=None):
        return self._wrap_function(np.cumsum, axis, dtype, out=out)

    def clip(self, a_min, a_max, out=None):
        return self._wrap_function(
            np.clip, self._to_own_unit(a_min), self._to_own_unit(a_max), out=out
        )
