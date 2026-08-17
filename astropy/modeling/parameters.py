# pylint: disable=invalid-name



import functools
import numbers
import operator

import numpy as np

from astropy.units import MagUnit, Quantity
from astropy.utils import isiterable

from .utils import array_repr_oneline, get_inputs_and_params

__all__ = ["Parameter", "InputParameterError", "ParameterError"]


class ParameterError(Exception):
    pass


class InputParameterError(ValueError, ParameterError):
    pass


class ParameterDefinitionError(ParameterError):
    pass


def _tofloat(value):
    if isiterable(value):
        try:
            value = np.asanyarray(value, dtype=float)
        except (TypeError, ValueError):
            raise InputParameterError(
                f"Parameter of {type(value)} could not be converted to float"
            )
    elif isinstance(value, Quantity):
        pass
    elif isinstance(value, np.ndarray):
        value = float(value.item())
    elif isinstance(value, (numbers.Number, np.number)) and not isinstance(value, bool):
        value = float(value)
    elif isinstance(value, bool):
        raise InputParameterError(
            "Expected parameter to be of numerical type, not boolean"
        )
    else:
        raise InputParameterError(
            f"Don't know how to convert parameter of {type(value)} to float"
        )
    return value




def _binary_arithmetic_operation(op, reflected=False):
    @functools.wraps(op)
    def wrapper(self, val):
        if self.unit is not None:
            self_value = Quantity(self.value, self.unit)
        else:
            self_value = self.value

        if reflected:
            return op(val, self_value)
        else:
            return op(self_value, val)

    return wrapper


def _binary_comparison_operation(op):
    @functools.wraps(op)
    def wrapper(self, val):
        if self.unit is not None:
            self_value = Quantity(self.value, self.unit)
        else:
            self_value = self.value

        return op(self_value, val)

    return wrapper


def _unary_arithmetic_operation(op):
    @functools.wraps(op)
    def wrapper(self):
        if self.unit is not None:
            self_value = Quantity(self.value, self.unit)
        else:
            self_value = self.value

        return op(self_value)

    return wrapper


class Parameter:

    constraints = ("fixed", "tied", "bounds")
    """
    Types of constraints a parameter can have.  Excludes 'min' and 'max'
    which are just aliases for the first and second elements of the 'bounds'
    constraint (which is represented as a 2-tuple). 'prior' and 'posterior'
    are available for use by user fitters but are not used by any built-in
    fitters as of this writing.
    """

    def __init__(
        self,
        name="",
        description="",
        default=None,
        unit=None,
        getter=None,
        setter=None,
        fixed=False,
        tied=False,
        min=None,
        max=None,
        bounds=None,
        prior=None,
        posterior=None,
        mag=False,
    ):
        super().__init__()

        self._model = None
        self._model_required = False
        self._setter = self._create_value_wrapper(setter, None)
        self._getter = self._create_value_wrapper(getter, None)
        self._name = name
        self.__doc__ = self._description = description.strip()

        if isinstance(default, Quantity):
            if unit is not None and not unit.is_equivalent(default.unit):
                raise ParameterDefinitionError(
                    f"parameter default {default} does not have units equivalent to "
                    f"the required unit {unit}"
                )
            unit = default.unit
            default = default.value

        self._default = default

        self._mag = mag
        self._set_unit(unit, force=True)
        self._internal_unit = None
        if not self._model_required:
            if self._default is not None:
                self.value = self._default
            else:
                self._value = None

        if bounds is not None:
            if min is not None or max is not None:
                raise ValueError(
                    "bounds may not be specified simultaneously with min or "
                    f"max when instantiating Parameter {name}"
                )
        else:
            bounds = (min, max)

        self._fixed = fixed
        self._tied = tied
        self._bounds = bounds
        self._order = None

        self._validator = None
        self._prior = prior
        self._posterior = posterior

        self._std = None

    def __set_name__(self, owner, name):
        self._name = name

    def __len__(self):
        val = self.value
        if val.shape == ():
            return 1
        else:
            return val.shape[0]

    def __getitem__(self, key):
        value = self.value
        if len(value.shape) == 0:
            value = [value]
        return value[key]

    def __setitem__(self, key, value):
        oldvalue = self.value
        if isinstance(key, slice):
            if len(oldvalue[key]) == 0:
                raise InputParameterError(
                    "Slice assignment outside the parameter dimensions for "
                    f"'{self.name}'"
                )
            for idx, val in zip(range(*key.indices(len(self))), value):
                self.__setitem__(idx, val)
        else:
            try:
                oldvalue[key] = value
            except IndexError:
                raise InputParameterError(
                    f"Input dimension {key} invalid for {self.name!r} parameter with "
                    f"dimension {value.shape[0]}"
                )

    def __repr__(self):
        args = f"'{self._name}'"
        args += f", value={self.value}"

        if self.unit is not None:
            args += f", unit={self.unit}"

        for cons in self.constraints:
            val = getattr(self, cons)
            if val not in (None, False, (None, None)):
                args += f", {cons}={val}"

        return f"{self.__class__.__name__}({args})"

    @property
    def name(self):
        return self._name

    @property
    def default(self):
        return self._default

    @property
    def value(self):
        if self._getter is None and self._setter is None:
            return np.float64(self._value)
        else:
            if self.internal_unit:
                return np.float64(
                    self._getter(
                        self._internal_value, self.internal_unit, self.unit
                    ).value
                )
            elif self._getter:
                return np.float64(self._getter(self._internal_value))
            elif self._setter:
                return np.float64(self._internal_value)

    @value.setter
    def value(self, value):
        if isinstance(value, Quantity):
            raise TypeError(
                "The .value property on parameters should be set"
                " to unitless values, not Quantity objects. To set"
                "a parameter to a quantity simply set the "
                "parameter directly without using .value"
            )
        if self._setter is None:
            self._value = np.array(value, dtype=np.float64)
        else:
            self._internal_value = np.array(self._setter(value), dtype=np.float64)

    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, unit):
        if self.unit is None:
            raise ValueError(
                "Cannot attach units to parameters that were "
                "not initially specified with units"
            )
        else:
            raise ValueError(
                "Cannot change the unit attribute directly, "
                "instead change the parameter to a new quantity"
            )

    def _set_unit(self, unit, force=False):
        if force:
            if isinstance(unit, MagUnit) and not self._mag:
                raise ValueError(
                    "This parameter does not support the magnitude units such as"
                    f" {unit}"
                )
            self._unit = unit
        else:
            self.unit = unit

    @property
    def internal_unit(self):
        return self._internal_unit

    @internal_unit.setter
    def internal_unit(self, internal_unit):
        self._internal_unit = internal_unit

    @property
    def input_unit(self):
        if self.internal_unit is not None:
            return self.internal_unit
        elif self.unit is not None:
            return self.unit
        else:
            return None

    @property
    def quantity(self):
        if self.unit is None:
            return None
        return self.value * self.unit

    @quantity.setter
    def quantity(self, quantity):
        if not isinstance(quantity, Quantity):
            raise TypeError(
                "The .quantity attribute should be set to a Quantity object"
            )
        self.value = quantity.value
        self._set_unit(quantity.unit, force=True)

    @property
    def shape(self):
        if self._setter is None:
            return self._value.shape
        return self._internal_value.shape

    @shape.setter
    def shape(self, value):
        if isinstance(self.value, np.generic):
            if value not in ((), (1,)):
                raise ValueError("Cannot assign this shape to a scalar quantity")
        else:
            self.value.shape = value

    @property
    def size(self):
        return np.size(self.value)

    @property
    def std(self):
        return self._std

    @std.setter
    def std(self, value):
        self._std = value

    @property
    def prior(self):
        return self._prior

    @prior.setter
    def prior(self, val):
        self._prior = val

    @property
    def posterior(self):
        return self._posterior

    @posterior.setter
    def posterior(self, val):
        self._posterior = val

    @property
    def fixed(self):
        return self._fixed

    @fixed.setter
    def fixed(self, value):
        if not isinstance(value, bool):
            raise ValueError("Value must be boolean")
        self._fixed = value

    @property
    def tied(self):
        return self._tied

    @tied.setter
    def tied(self, value):
        if not callable(value) and value not in (False, None):
            raise TypeError("Tied must be a callable or set to False or None")
        self._tied = value

    @property
    def bounds(self):
        return self._bounds

    @bounds.setter
    def bounds(self, value):
        _min, _max = value
        if _min is not None:
            if not isinstance(_min, (numbers.Number, Quantity)):
                raise TypeError("Min value must be a number or a Quantity")
            if isinstance(_min, Quantity):
                _min = float(_min.value)
            else:
                _min = float(_min)

        if _max is not None:
            if not isinstance(_max, (numbers.Number, Quantity)):
                raise TypeError("Max value must be a number or a Quantity")
            if isinstance(_max, Quantity):
                _max = float(_max.value)
            else:
                _max = float(_max)

        self._bounds = (_min, _max)

    @property
    def min(self):
        return self.bounds[0]

    @min.setter
    def min(self, value):
        self.bounds = (value, self.max)

    @property
    def max(self):
        return self.bounds[1]

    @max.setter
    def max(self, value):
        self.bounds = (self.min, value)

    @property
    def validator(self):

        def validator(func, self=self):
            if callable(func):
                self._validator = func
                return self
            else:
                raise ValueError(
                    "This decorator method expects a callable.\n"
                    "The use of this method as a direct validator is\n"
                    "deprecated; use the new validate method instead\n"
                )

        return validator

    def validate(self, value):
        if self._validator is not None and self._model is not None:
            self._validator(self._model, value)

    def copy(
        self,
        name=None,
        description=None,
        default=None,
        unit=None,
        getter=None,
        setter=None,
        fixed=False,
        tied=False,
        min=None,
        max=None,
        bounds=None,
        prior=None,
        posterior=None,
    ):
        kwargs = locals().copy()
        del kwargs["self"]

        for key, value in kwargs.items():
            if value is None:
                if key in ("min", "max"):
                    continue
                else:
                    if hasattr(self, key):
                        value = getattr(self, key)
                    elif hasattr(self, "_" + key):
                        value = getattr(self, "_" + key)
                kwargs[key] = value

        return self.__class__(**kwargs)

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        self._model = value
        self._setter = self._create_value_wrapper(self._setter, value)
        self._getter = self._create_value_wrapper(self._getter, value)
        if self._model_required:
            if self._default is not None:
                self.value = self._default
            else:
                self._value = None

    @property
    def _raw_value(self):
        if self._setter:
            return self._internal_value
        return self.value

    def _create_value_wrapper(self, wrapper, model):
        if isinstance(wrapper, np.ufunc):
            if wrapper.nin != 1:
                raise TypeError(
                    "A numpy.ufunc used for Parameter "
                    "getter/setter may only take one input "
                    "argument"
                )

            return _wrap_ufunc(wrapper)
        elif wrapper is None:
            return None
        else:
            inputs, _ = get_inputs_and_params(wrapper)
            nargs = len(inputs)

            if nargs == 1:
                pass
            elif nargs == 2:
                self._model_required = True
                if model is not None:
                    model_arg = inputs[1].name
                    wrapper = functools.partial(wrapper, **{model_arg: model})
            else:
                raise TypeError(
                    "Parameter getter/setter must be a function "
                    "of either one or two arguments"
                )

        return wrapper

    def __array__(self, dtype=None):
        arr = np.asarray(self.value, dtype=dtype)

        if self.unit is not None:
            arr = Quantity(arr, self.unit, copy=False, subok=True)

        return arr

    def __bool__(self):
        return bool(np.all(self.value))

    __add__ = _binary_arithmetic_operation(operator.add)
    __radd__ = _binary_arithmetic_operation(operator.add, reflected=True)
    __sub__ = _binary_arithmetic_operation(operator.sub)
    __rsub__ = _binary_arithmetic_operation(operator.sub, reflected=True)
    __mul__ = _binary_arithmetic_operation(operator.mul)
    __rmul__ = _binary_arithmetic_operation(operator.mul, reflected=True)
    __pow__ = _binary_arithmetic_operation(operator.pow)
    __rpow__ = _binary_arithmetic_operation(operator.pow, reflected=True)
    __truediv__ = _binary_arithmetic_operation(operator.truediv)
    __rtruediv__ = _binary_arithmetic_operation(operator.truediv, reflected=True)
    __eq__ = _binary_comparison_operation(operator.eq)
    __ne__ = _binary_comparison_operation(operator.ne)
    __lt__ = _binary_comparison_operation(operator.lt)
    __gt__ = _binary_comparison_operation(operator.gt)
    __le__ = _binary_comparison_operation(operator.le)
    __ge__ = _binary_comparison_operation(operator.ge)
    __neg__ = _unary_arithmetic_operation(operator.neg)
    __abs__ = _unary_arithmetic_operation(operator.abs)


def param_repr_oneline(param):
    out = array_repr_oneline(param.value)
    if param.unit is not None:
        out = f"{out} {param.unit!s}"
    return out


def _wrap_ufunc(ufunc):
    def _wrapper(value, raw_unit=None, orig_unit=None):
        if orig_unit is not None:
            return ufunc(value) * orig_unit
        elif raw_unit is not None:
            return ufunc(value * raw_unit)

        return ufunc(value)

    return _wrapper
