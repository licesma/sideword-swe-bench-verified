
import numbers
import operator
import re
import warnings
from fractions import Fraction

import numpy as np

from astropy import config as _config
from astropy.utils.compat import NUMPY_LT_1_22
from astropy.utils.data_info import ParentDtypeInfo
from astropy.utils.decorators import deprecated
from astropy.utils.exceptions import AstropyWarning
from astropy.utils.misc import isiterable

from .core import (
    Unit,
    UnitBase,
    UnitConversionError,
    UnitsError,
    UnitTypeError,
    dimensionless_unscaled,
    get_current_unit_registry,
)
from .format import Base, Latex
from .quantity_helper import can_have_arbitrary_unit, check_output, converters_and_unit
from .quantity_helper.function_helpers import (
    DISPATCHED_FUNCTIONS,
    FUNCTION_HELPERS,
    SUBCLASS_SAFE_FUNCTIONS,
    UNSUPPORTED_FUNCTIONS,
)
from .structured import StructuredUnit, _structured_unit_like_dtype
from .utils import is_effectively_unity

__all__ = [
    "Quantity",
    "SpecificTypeQuantity",
    "QuantityInfoBase",
    "QuantityInfo",
    "allclose",
    "isclose",
]


__doctest_skip__ = ["Quantity.*"]

_UNIT_NOT_INITIALISED = "(Unit not initialised)"
_UFUNCS_FILTER_WARNINGS = {np.arcsin, np.arccos, np.arccosh, np.arctanh}


class Conf(_config.ConfigNamespace):

    latex_array_threshold = _config.ConfigItem(
        100,
        "The maximum size an array Quantity can be before its LaTeX "
        'representation for IPython gets "summarized" (meaning only the first '
        'and last few elements are shown with "..." between). Setting this to a '
        "negative number means that the value will instead be whatever numpy "
        "gets from get_printoptions.",
    )


conf = Conf()


class QuantityIterator:

    def __init__(self, q):
        self._quantity = q
        self._dataiter = q.view(np.ndarray).flat

    def __iter__(self):
        return self

    def __getitem__(self, indx):
        out = self._dataiter.__getitem__(indx)
        if isinstance(out, type(self._quantity)):
            return out
        else:
            return self._quantity._new_view(out)

    def __setitem__(self, index, value):
        self._dataiter[index] = self._quantity._to_own_unit(value)

    def __next__(self):
        out = next(self._dataiter)
        return self._quantity._new_view(out)

    next = __next__

    def __len__(self):
        return len(self._dataiter)


    @property
    def base(self):
        return self._quantity

    @property
    def coords(self):
        return self._dataiter.coords

    @property
    def index(self):
        return self._dataiter.index

    def copy(self):
        return self._quantity.flatten()


class QuantityInfoBase(ParentDtypeInfo):
    attrs_from_parent = {"dtype", "unit"}
    _supports_indexing = True

    @staticmethod
    def default_format(val):
        return f"{val.value}"

    @staticmethod
    def possible_string_format_functions(format_):
        yield lambda format_, val: format(val.value, format_)
        yield lambda format_, val: format_.format(val.value)
        yield lambda format_, val: format_ % val.value


class QuantityInfo(QuantityInfoBase):

    _represent_as_dict_attrs = ("value", "unit")
    _construct_from_dict_args = ["value"]
    _represent_as_dict_primary_data = "value"

    def new_like(self, cols, length, metadata_conflicts="warn", name=None):
        attrs = self.merge_cols_attributes(
            cols, metadata_conflicts, name, ("meta", "format", "description")
        )

        shape = (length,) + attrs.pop("shape")
        dtype = attrs.pop("dtype")
        data = np.zeros(shape=shape, dtype=dtype)
        map = {
            key: (data if key == "value" else getattr(cols[-1], key))
            for key in self._represent_as_dict_attrs
        }
        map["copy"] = False
        out = self._construct_from_dict(map)

        for attr, value in attrs.items():
            setattr(out.info, attr, value)

        return out

    def get_sortable_arrays(self):
        return [self._parent]


class Quantity(np.ndarray):

    _equivalencies = []

    _default_unit = dimensionless_unscaled

    _unit = None

    __array_priority__ = 10000

    def __class_getitem__(cls, unit_shape_dtype):
        """Quantity Type Hints.

        Unit-aware type hints are ``Annotated`` objects that encode the class,
        the unit, and possibly shape and dtype information, depending on the
        python and :mod:`numpy` versions.

        Schematically, ``Annotated[cls[shape, dtype], unit]``

        As a classmethod, the type is the class, ie ``Quantity``
        produces an ``Annotated[Quantity, ...]`` while a subclass
        like :class:`~astropy.coordinates.Angle` returns
        ``Annotated[Angle, ...]``.

        Parameters
        ----------
        unit_shape_dtype : :class:`~astropy.units.UnitBase`, str, `~astropy.units.PhysicalType`, or tuple
            Unit specification, can be the physical type (ie str or class).
            If tuple, then the first element is the unit specification
            and all other elements are for `numpy.ndarray` type annotations.
            Whether they are included depends on the python and :mod:`numpy`
            versions.

        Returns
        -------
        `typing.Annotated`, `typing_extensions.Annotated`, `astropy.units.Unit`, or `astropy.units.PhysicalType`
            Return type in this preference order:
            * if python v3.9+ : `typing.Annotated`
            * if :mod:`typing_extensions` is installed : `typing_extensions.Annotated`
            * `astropy.units.Unit` or `astropy.units.PhysicalType`

        Raises
        ------
        TypeError
            If the unit/physical_type annotation is not Unit-like or
            PhysicalType-like.

        Examples
        --------
        Create a unit-aware Quantity type annotation

            >>> Quantity[Unit("s")]
            Annotated[Quantity, Unit("s")]

        See Also
        --------
        `~astropy.units.quantity_input`
            Use annotations for unit checks on function arguments and results.

        Notes
        -----
        With Python 3.9+ or :mod:`typing_extensions`, |Quantity| types are also
        static-type compatible.
        """
        from ._typing import HAS_ANNOTATED, Annotated

        if isinstance(unit_shape_dtype, tuple):
            target = unit_shape_dtype[0]
            shape_dtype = unit_shape_dtype[1:]
        else:
            target = unit_shape_dtype
            shape_dtype = ()

        try:
            unit = Unit(target)
        except (TypeError, ValueError):
            from astropy.units.physical import get_physical_type

            try:
                unit = get_physical_type(target)
            except (TypeError, ValueError, KeyError):
                raise TypeError(
                    "unit annotation is not a Unit or PhysicalType"
                ) from None

        if not HAS_ANNOTATED:
            warnings.warn(
                "Quantity annotations are valid static type annotations only"
                " if Python is v3.9+ or `typing_extensions` is installed."
            )
            return unit

        return Annotated.__class_getitem__((cls, unit))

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

        float_default = dtype is np.inexact
        if float_default:
            dtype = None

        if isinstance(value, Quantity):
            if unit is not None and unit is not value.unit:
                value = value.to(unit)
                copy = False

            if type(value) is not cls and not (subok and isinstance(value, cls)):
                value = value.view(cls)

            if float_default and value.dtype.kind in "iu":
                dtype = float

            return np.array(
                value, dtype=dtype, copy=copy, order=order, subok=True, ndmin=ndmin
            )

        value_unit = None
        if not isinstance(value, np.ndarray):
            if isinstance(value, str):
                pattern = (
                    r"\s*[+-]?"
                    r"((\d+\.?\d*)|(\.\d+)|([nN][aA][nN])|"
                    r"([iI][nN][fF]([iI][nN][iI][tT][yY]){0,1}))"
                    r"([eE][+-]?\d+)?"
                    r"[.+-]?"
                )

                v = re.match(pattern, value)
                unit_string = None
                try:
                    value = float(v.group())

                except Exception:
                    raise TypeError(
                        f'Cannot parse "{value}" as a {cls.__name__}. It does not '
                        "start with a number."
                    )

                unit_string = v.string[v.end() :].strip()
                if unit_string:
                    value_unit = Unit(unit_string)
                    if unit is None:
                        unit = value_unit

            elif isiterable(value) and len(value) > 0:
                if all(isinstance(v, Quantity) for v in value):
                    if unit is None:
                        unit = value[0].unit
                    value = [q.to_value(unit) for q in value]
                    value_unit = unit
                elif (
                    dtype is None
                    and not hasattr(value, "dtype")
                    and isinstance(unit, StructuredUnit)
                ):
                    dtype = unit._recursively_get_dtype(value)

        using_default_unit = False
        if value_unit is None:
            value_unit = getattr(value, "unit", None)
            if value_unit is None:
                if unit is None:
                    using_default_unit = True
                    unit = cls._default_unit
                value_unit = unit
            else:
                try:
                    value_unit = Unit(value_unit)
                except Exception as exc:
                    raise TypeError(
                        f"The unit attribute {value.unit!r} of the input could "
                        "not be parsed as an astropy Unit."
                    ) from exc

                if unit is None:
                    unit = value_unit
                elif unit is not value_unit:
                    copy = False

        value = np.array(
            value, dtype=dtype, copy=copy, order=order, subok=True, ndmin=ndmin
        )

        if using_default_unit and value.dtype.names is not None:
            unit = value_unit = _structured_unit_like_dtype(value_unit, value.dtype)

        if value.dtype.kind in "OSU" and not (
            value.dtype.kind == "O" and isinstance(value.item(0), numbers.Number)
        ):
            raise TypeError("The value must be a valid Python or Numpy numeric type.")

        if float_default and value.dtype.kind in "iuO":
            value = value.astype(float)

        if subok:
            qcls = getattr(unit, "_quantity_class", cls)
            if issubclass(qcls, cls):
                cls = qcls

        value = value.view(cls)
        value._set_unit(value_unit)
        if unit is value_unit:
            return value
        else:
            return value.to(unit)

    def __array_finalize__(self, obj):
        super_array_finalize = super().__array_finalize__
        if super_array_finalize is not None:
            super_array_finalize(obj)

        if obj is None or obj.__class__ is np.ndarray:
            return

        if self._unit is None:
            unit = getattr(obj, "_unit", None)
            if unit is not None:
                self._set_unit(unit)

            if "info" in obj.__dict__:
                self.info = obj.info

    def __array_wrap__(self, obj, context=None):
        if context is None:
            return self._new_view(obj)

        raise NotImplementedError(
            "__array_wrap__ should not be used with a context any more since all "
            "use should go through array_function. Please raise an issue on "
            "https://github.com/astropy/astropy"
        )

    def __array_ufunc__(self, function, method, *inputs, **kwargs):
        try:
            converters, unit = converters_and_unit(function, method, *inputs)

            out = kwargs.get("out", None)
            if out is not None:
                if function.nout == 1:
                    out = out[0]
                out_array = check_output(out, unit, inputs, function=function)
                kwargs["out"] = (out_array,) if function.nout == 1 else out_array

            if method == "reduce" and "initial" in kwargs and unit is not None:
                kwargs["initial"] = self._to_own_unit(
                    kwargs["initial"], check_precision=False, unit=unit
                )

            arrays = []
            for input_, converter in zip(inputs, converters):
                input_ = getattr(input_, "value", input_)
                arrays.append(converter(input_) if converter else input_)

            result = super().__array_ufunc__(function, method, *arrays, **kwargs)
            if unit is None or result is None or result is NotImplemented:
                return result

            return self._result_as_quantity(result, unit, out)

        except (TypeError, ValueError, AttributeError) as e:
            out_normalized = kwargs.get("out", tuple())
            inputs_and_outputs = inputs + out_normalized
            ignored_ufunc = (
                None,
                np.ndarray.__array_ufunc__,
                type(self).__array_ufunc__,
            )
            if not all(
                getattr(type(io), "__array_ufunc__", None) in ignored_ufunc
                for io in inputs_and_outputs
            ):
                return NotImplemented
            else:
                raise e

    def _result_as_quantity(self, result, unit, out):
        if isinstance(result, (tuple, list)):
            if out is None:
                out = (None,) * len(result)
            return result.__class__(
                self._result_as_quantity(result_, unit_, out_)
                for (result_, unit_, out_) in zip(result, unit, out)
            )

        if out is None:
            return (
                result
                if unit is None
                else self._new_view(result, unit, propagate_info=False)
            )

        elif isinstance(out, Quantity):
            out._set_unit(unit)

        return out

    def __quantity_subclass__(self, unit):
        return Quantity, True

    def _new_view(self, obj=None, unit=None, propagate_info=True):
        if unit is None:
            unit = self.unit
            quantity_subclass = self.__class__
        elif unit is self.unit and self.__class__ is Quantity:
            quantity_subclass = Quantity
        else:
            unit = Unit(unit)
            quantity_subclass = getattr(unit, "_quantity_class", Quantity)
            if isinstance(self, quantity_subclass):
                quantity_subclass, subok = self.__quantity_subclass__(unit)
                if subok:
                    quantity_subclass = self.__class__

        if obj is None:
            obj = self.view(np.ndarray)
        else:
            obj = np.array(obj, copy=False, subok=True)

        view = obj.view(quantity_subclass)
        view._set_unit(unit)
        view.__array_finalize__(self)
        if propagate_info and "info" in self.__dict__:
            view.info = self.info
        return view

    def _set_unit(self, unit):
        if not isinstance(unit, UnitBase):
            if isinstance(self._unit, StructuredUnit) or isinstance(
                unit, StructuredUnit
            ):
                unit = StructuredUnit(unit, self.dtype)
            else:
                unit = Unit(str(unit), parse_strict="silent")
                if not isinstance(unit, (UnitBase, StructuredUnit)):
                    raise UnitTypeError(
                        f"{self.__class__.__name__} instances require normal units, "
                        f"not {unit.__class__} instances."
                    )

        self._unit = unit

    def __deepcopy__(self, memo):
        return self.copy()

    def __reduce__(self):

        object_state = list(super().__reduce__())
        object_state[2] = (object_state[2], self.__dict__)
        return tuple(object_state)

    def __setstate__(self, state):

        nd_state, own_state = state
        super().__setstate__(nd_state)
        self.__dict__.update(own_state)

    info = QuantityInfo()

    def _to_value(self, unit, equivalencies=[]):
        if equivalencies == []:
            equivalencies = self._equivalencies
        if not self.dtype.names or isinstance(self.unit, StructuredUnit):
            return self.unit.to(
                unit, self.view(np.ndarray), equivalencies=equivalencies
            )

        else:
            result = np.empty_like(self.view(np.ndarray))
            for name in self.dtype.names:
                result[name] = self[name]._to_value(unit, equivalencies)
            return result

    def to(self, unit, equivalencies=[], copy=True):
        unit = Unit(unit)
        if copy:
            value = self._to_value(unit, equivalencies)
        else:
            value = self.to_value(unit, equivalencies)
        return self._new_view(value, unit)

    def to_value(self, unit=None, equivalencies=[]):
        if unit is None or unit is self.unit:
            value = self.view(np.ndarray)
        elif not self.dtype.names:
            unit = Unit(unit)
            try:
                scale = self.unit._to(unit)
            except Exception:
                value = self._to_value(unit, equivalencies)
            else:
                value = self.view(np.ndarray)
                if not is_effectively_unity(scale):
                    value = value * scale
        else:
            value = self._to_value(unit, equivalencies)

        return value if value.shape else value[()]

    value = property(
        to_value,
        doc="""The numerical value of this instance.

    See also
    --------
    to_value : Get the numerical value in a given unit.
    """,
    )

    @property
    def unit(self):
        return self._unit

    @property
    def equivalencies(self):
        return self._equivalencies

    def _recursively_apply(self, func):
        result = np.empty_like(self)
        result_value = result.view(np.ndarray)
        result_unit = ()
        for name in self.dtype.names:
            part = func(self[name])
            result_value[name] = part.value
            result_unit += (part.unit,)

        result._set_unit(result_unit)
        return result

    @property
    def si(self):
        if self.dtype.names:
            return self._recursively_apply(operator.attrgetter("si"))
        si_unit = self.unit.si
        return self._new_view(self.value * si_unit.scale, si_unit / si_unit.scale)

    @property
    def cgs(self):
        if self.dtype.names:
            return self._recursively_apply(operator.attrgetter("cgs"))
        cgs_unit = self.unit.cgs
        return self._new_view(self.value * cgs_unit.scale, cgs_unit / cgs_unit.scale)

    @property
    def isscalar(self):
        return not self.shape

    _include_easy_conversion_members = False

    def __dir__(self):
        if not self._include_easy_conversion_members:
            return super().__dir__()

        dir_values = set(super().__dir__())
        equivalencies = Unit._normalize_equivalencies(self.equivalencies)
        for equivalent in self.unit._get_units_with_same_physical_type(equivalencies):
            dir_values.update(equivalent.names)
        return sorted(dir_values)

    def __getattr__(self, attr):
        if not self._include_easy_conversion_members:
            raise AttributeError(
                f"'{self.__class__.__name__}' object has no '{attr}' member"
            )

        def get_virtual_unit_attribute():
            registry = get_current_unit_registry().registry
            to_unit = registry.get(attr, None)
            if to_unit is None:
                return None

            try:
                return self.unit.to(
                    to_unit, self.value, equivalencies=self.equivalencies
                )
            except UnitsError:
                return None

        value = get_virtual_unit_attribute()

        if value is None:
            raise AttributeError(
                f"{self.__class__.__name__} instance has no attribute '{attr}'"
            )
        else:
            return value

    def __eq__(self, other):
        try:
            other_value = self._to_own_unit(other)
        except UnitsError:
            return False
        except Exception:
            return NotImplemented
        return self.value.__eq__(other_value)

    def __ne__(self, other):
        try:
            other_value = self._to_own_unit(other)
        except UnitsError:
            return True
        except Exception:
            return NotImplemented
        return self.value.__ne__(other_value)

    def __lshift__(self, other):
        try:
            other = Unit(other, parse_strict="silent")
        except UnitTypeError:
            return NotImplemented

        return self.__class__(self, other, copy=False, subok=True)

    def __ilshift__(self, other):
        try:
            other = Unit(other, parse_strict="silent")
        except UnitTypeError:
            return NotImplemented

        try:
            factor = self.unit._to(other)
        except UnitConversionError:
            return NotImplemented
        except AttributeError:
            return NotImplemented

        view = self.view(np.ndarray)
        try:
            view *= factor
        except TypeError:
            return NotImplemented

        self._set_unit(other)
        return self

    def __rlshift__(self, other):
        if not self.isscalar:
            return NotImplemented
        return Unit(self).__rlshift__(other)

    def __rrshift__(self, other):
        warnings.warn(
            ">> is not implemented. Did you mean to convert "
            "something to this quantity as a unit using '<<'?",
            AstropyWarning,
        )
        return NotImplemented

    def __rshift__(self, other):
        return NotImplemented

    def __irshift__(self, other):
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (UnitBase, str)):
            try:
                return self._new_view(
                    self.value.copy(), other * self.unit, propagate_info=False
                )
            except UnitsError:
                return NotImplemented

        return super().__mul__(other)

    def __imul__(self, other):
        if isinstance(other, (UnitBase, str)):
            self._set_unit(other * self.unit)
            return self

        return super().__imul__(other)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if isinstance(other, (UnitBase, str)):
            try:
                return self._new_view(
                    self.value.copy(), self.unit / other, propagate_info=False
                )
            except UnitsError:
                return NotImplemented

        return super().__truediv__(other)

    def __itruediv__(self, other):
        if isinstance(other, (UnitBase, str)):
            self._set_unit(self.unit / other)
            return self

        return super().__itruediv__(other)

    def __rtruediv__(self, other):
        if isinstance(other, (UnitBase, str)):
            return self._new_view(
                1.0 / self.value, other / self.unit, propagate_info=False
            )

        return super().__rtruediv__(other)

    def __pow__(self, other):
        if isinstance(other, Fraction):
            return self._new_view(
                self.value ** float(other), self.unit**other, propagate_info=False
            )

        return super().__pow__(other)

    def __hash__(self):
        return hash(self.value) ^ hash(self.unit)

    def __iter__(self):
        if self.isscalar:
            raise TypeError(
                f"'{self.__class__.__name__}' object with a scalar value is not"
                " iterable"
            )

        def quantity_iter():
            for val in self.value:
                yield self._new_view(val)

        return quantity_iter()

    def __getitem__(self, key):
        if isinstance(key, str) and isinstance(self.unit, StructuredUnit):
            return self._new_view(
                self.view(np.ndarray)[key], self.unit[key], propagate_info=False
            )

        try:
            out = super().__getitem__(key)
        except IndexError:
            if self.isscalar:
                raise TypeError(
                    f"'{self.__class__.__name__}' object with a scalar value "
                    "does not support indexing"
                )
            else:
                raise
        if not isinstance(out, np.ndarray):
            out = self._new_view(out)
        return out

    def __setitem__(self, i, value):
        if isinstance(i, str):
            self[i][...] = value
            return

        if not self.isscalar and "info" in self.__dict__:
            self.info.adjust_indices(i, value, len(self))
        self.view(np.ndarray).__setitem__(i, self._to_own_unit(value))


    def __bool__(self):
        raise ValueError(
            f"{type(self).__name__} truthiness is ambiguous, especially for logarithmic units"
            " and temperatures. Use explicit comparisons."
        )

    def __len__(self):
        if self.isscalar:
            raise TypeError(
                f"'{self.__class__.__name__}' object with a scalar value has no len()"
            )
        else:
            return len(self.value)

    def __float__(self):
        try:
            return float(self.to_value(dimensionless_unscaled))
        except (UnitsError, TypeError):
            raise TypeError(
                "only dimensionless scalar quantities can be "
                "converted to Python scalars"
            )

    def __int__(self):
        try:
            return int(self.to_value(dimensionless_unscaled))
        except (UnitsError, TypeError):
            raise TypeError(
                "only dimensionless scalar quantities can be "
                "converted to Python scalars"
            )

    def __index__(self):
        try:
            assert self.unit.is_unity()
            return self.value.__index__()
        except Exception:
            raise TypeError(
                "only integer dimensionless scalar quantities "
                "can be converted to a Python index"
            )

    @property
    def _unitstr(self):
        if self.unit is None:
            unitstr = _UNIT_NOT_INITIALISED
        else:
            unitstr = str(self.unit)

        if unitstr:
            unitstr = " " + unitstr

        return unitstr

    def to_string(self, unit=None, precision=None, format=None, subfmt=None):
        if unit is not None and unit != self.unit:
            return self.to(unit).to_string(
                unit=None, precision=precision, format=format, subfmt=subfmt
            )

        formats = {
            None: None,
            "latex": {
                None: ("$", "$"),
                "inline": ("$", "$"),
                "display": (r"$\displaystyle ", r"$"),
            },
        }
        formats["latex_inline"] = formats["latex"]

        if format not in formats:
            raise ValueError(f"Unknown format '{format}'")
        elif format is None:
            if precision is None:
                return f"{self.value}{self._unitstr:s}"
            else:
                return (
                    np.array2string(self.value, precision=precision, floatmode="fixed")
                    + self._unitstr
                )


        pops = np.get_printoptions()
        format_spec = f".{precision if precision is not None else pops['precision']}g"

        def float_formatter(value):
            return Latex.format_exponential_notation(value, format_spec=format_spec)

        def complex_formatter(value):
            return "({}{}i)".format(
                Latex.format_exponential_notation(value.real, format_spec=format_spec),
                Latex.format_exponential_notation(
                    value.imag, format_spec="+" + format_spec
                ),
            )

        latex_value = np.array2string(
            self.view(np.ndarray),
            threshold=(
                conf.latex_array_threshold
                if conf.latex_array_threshold > -1
                else pops["threshold"]
            ),
            formatter={
                "float_kind": float_formatter,
                "complex_kind": complex_formatter,
            },
            max_line_width=np.inf,
            separator=",~",
        )

        latex_value = latex_value.replace("...", r"\dots")

        if self.unit is None:
            latex_unit = _UNIT_NOT_INITIALISED
        elif format == "latex":
            latex_unit = self.unit._repr_latex_()[1:-1]
        elif format == "latex_inline":
            latex_unit = self.unit.to_string(format="latex_inline")[1:-1]

        delimiter_left, delimiter_right = formats[format][subfmt]

        return rf"{delimiter_left}{latex_value} \; {latex_unit}{delimiter_right}"

    def __str__(self):
        return self.to_string()

    def __repr__(self):
        prefixstr = "<" + self.__class__.__name__ + " "
        arrstr = np.array2string(
            self.view(np.ndarray), separator=", ", prefix=prefixstr
        )
        return f"{prefixstr}{arrstr}{self._unitstr:s}>"

    def _repr_latex_(self):
        return self.to_string(format="latex", subfmt="inline")

    def __format__(self, format_spec):
        try:
            return self.to_string(format=format_spec)
        except ValueError:
            if format_spec in Base.registry:
                if self.unit is dimensionless_unscaled:
                    return f"{self.value}"
                else:
                    return f"{self.value} {format(self.unit, format_spec)}"
            try:
                return f"{format(self.value, format_spec)}{self._unitstr:s}"
            except ValueError:
                return format(f"{self.value}{self._unitstr:s}", format_spec)

    def decompose(self, bases=[]):
        return self._decompose(False, bases=bases)

    def _decompose(self, allowscaledunits=False, bases=[]):
        new_unit = self.unit.decompose(bases=bases)

        if not allowscaledunits and hasattr(new_unit, "scale"):
            new_value = self.value * new_unit.scale
            new_unit = new_unit / new_unit.scale
            return self._new_view(new_value, new_unit)
        else:
            return self._new_view(self.copy(), new_unit)


    def item(self, *args):
        return self._new_view(super().item(*args))

    def tolist(self):
        raise NotImplementedError(
            "cannot make a list of Quantities. Get list of values with"
            " q.value.tolist()."
        )

    def _to_own_unit(self, value, check_precision=True, *, unit=None):
        if unit is None:
            unit = self.unit
        try:
            _value = value.to_value(unit)
        except AttributeError:
            if value is np.ma.masked or (
                value is np.ma.masked_print_option and self.dtype.kind == "O"
            ):
                return value
            try:
                as_quantity = Quantity(value)
                _value = as_quantity.to_value(unit)
            except UnitsError:
                if not hasattr(value, "unit") and can_have_arbitrary_unit(
                    as_quantity.value
                ):
                    _value = as_quantity.value
                else:
                    raise

        if self.dtype.kind == "i" and check_precision:
            _value = np.array(_value, copy=False, subok=True)
            if not np.can_cast(_value.dtype, self.dtype):
                self_dtype_array = np.array(_value, self.dtype, subok=True)
                if not np.all((self_dtype_array == _value) | np.isnan(_value)):
                    raise TypeError(
                        "cannot convert value type to array type without precision loss"
                    )

        if self.dtype.names:
            _value.dtype.names = self.dtype.names
        return _value

    def itemset(self, *args):
        if len(args) == 0:
            raise ValueError("itemset must have at least one argument")

        self.view(np.ndarray).itemset(*(args[:-1] + (self._to_own_unit(args[-1]),)))

    def tostring(self, order="C"):
        raise NotImplementedError(
            "cannot write Quantities to string.  Write array with"
            " q.value.tostring(...)."
        )

    def tobytes(self, order="C"):
        raise NotImplementedError(
            "cannot write Quantities to bytes.  Write array with q.value.tobytes(...)."
        )

    def tofile(self, fid, sep="", format="%s"):
        raise NotImplementedError(
            "cannot write Quantities to file.  Write array with q.value.tofile(...)"
        )

    def dump(self, file):
        raise NotImplementedError(
            "cannot dump Quantities to file.  Write array with q.value.dump()"
        )

    def dumps(self):
        raise NotImplementedError(
            "cannot dump Quantities to string.  Write array with q.value.dumps()"
        )


    def fill(self, value):
        self.view(np.ndarray).fill(self._to_own_unit(value))

    @property
    def flat(self):
        return QuantityIterator(self)

    @flat.setter
    def flat(self, value):
        y = self.ravel()
        y[:] = value

    def take(self, indices, axis=None, out=None, mode="raise"):
        out = super().take(indices, axis=axis, out=out, mode=mode)
        if type(out) is not type(self):
            out = self._new_view(out)
        return out

    def put(self, indices, values, mode="raise"):
        self.view(np.ndarray).put(indices, self._to_own_unit(values), mode)

    def choose(self, choices, out=None, mode="raise"):
        raise NotImplementedError(
            "cannot choose based on quantity.  Choose using array with"
            " q.value.choose(...)"
        )

    def argsort(self, axis=-1, kind="quicksort", order=None):
        return self.view(np.ndarray).argsort(axis=axis, kind=kind, order=order)

    def searchsorted(self, v, *args, **kwargs):
        return np.searchsorted(
            np.array(self), self._to_own_unit(v, check_precision=False), *args, **kwargs
        )

    if NUMPY_LT_1_22:

        def argmax(self, axis=None, out=None):
            return self.view(np.ndarray).argmax(axis, out=out)

        def argmin(self, axis=None, out=None):
            return self.view(np.ndarray).argmin(axis, out=out)

    else:

        def argmax(self, axis=None, out=None, *, keepdims=False):
            return self.view(np.ndarray).argmax(axis=axis, out=out, keepdims=keepdims)

        def argmin(self, axis=None, out=None, *, keepdims=False):
            return self.view(np.ndarray).argmin(axis=axis, out=out, keepdims=keepdims)

    def __array_function__(self, function, types, args, kwargs):
        if function in SUBCLASS_SAFE_FUNCTIONS:
            return super().__array_function__(function, types, args, kwargs)

        elif function in FUNCTION_HELPERS:
            function_helper = FUNCTION_HELPERS[function]
            try:
                args, kwargs, unit, out = function_helper(*args, **kwargs)
            except NotImplementedError:
                return self._not_implemented_or_raise(function, types)

            result = super().__array_function__(function, types, args, kwargs)

        elif function in DISPATCHED_FUNCTIONS:
            dispatched_function = DISPATCHED_FUNCTIONS[function]
            try:
                result, unit, out = dispatched_function(*args, **kwargs)
            except NotImplementedError:
                return self._not_implemented_or_raise(function, types)


        elif function in UNSUPPORTED_FUNCTIONS:
            return NotImplemented

        else:
            warnings.warn(
                f"function '{function.__name__}' is not known to astropy's Quantity."
                " Will run it anyway, hoping it will treat ndarray subclasses"
                " correctly. Please raise an issue at"
                " https://github.com/astropy/astropy/issues.",
                AstropyWarning,
            )
            return super().__array_function__(function, types, args, kwargs)

        if unit is None or result is NotImplemented:
            return result

        return self._result_as_quantity(result, unit, out=out)

    def _not_implemented_or_raise(self, function, types):
        if any(
            issubclass(t, np.ndarray) and not issubclass(t, Quantity) for t in types
        ):
            raise TypeError(
                f"the Quantity implementation cannot handle {function} "
                "with the given arguments."
            ) from None
        else:
            return NotImplemented

    def _wrap_function(self, function, *args, unit=None, out=None, **kwargs):
        if unit is None:
            unit = self.unit
        args = (self.value,) + tuple(
            (arg.value if isinstance(arg, Quantity) else arg) for arg in args
        )
        if out is not None:
            arrays = tuple(arg for arg in args if isinstance(arg, np.ndarray))
            kwargs["out"] = check_output(out, unit, arrays, function=function)
        result = function(*args, **kwargs)
        return self._result_as_quantity(result, unit, out)

    def trace(self, offset=0, axis1=0, axis2=1, dtype=None, out=None):
        return self._wrap_function(np.trace, offset, axis1, axis2, dtype, out=out)

    def var(
        self, axis=None, dtype=None, out=None, ddof=0, keepdims=False, *, where=True
    ):
        return self._wrap_function(
            np.var,
            axis,
            dtype,
            out=out,
            ddof=ddof,
            keepdims=keepdims,
            where=where,
            unit=self.unit**2,
        )

    def std(
        self, axis=None, dtype=None, out=None, ddof=0, keepdims=False, *, where=True
    ):
        return self._wrap_function(
            np.std, axis, dtype, out=out, ddof=ddof, keepdims=keepdims, where=where
        )

    def mean(self, axis=None, dtype=None, out=None, keepdims=False, *, where=True):
        return self._wrap_function(
            np.mean, axis, dtype, out=out, keepdims=keepdims, where=where
        )

    def round(self, decimals=0, out=None):
        return self._wrap_function(np.round, decimals, out=out)

    def dot(self, b, out=None):
        result_unit = self.unit * getattr(b, "unit", dimensionless_unscaled)
        return self._wrap_function(np.dot, b, out=out, unit=result_unit)


    def all(self, axis=None, out=None):
        raise TypeError(
            "cannot evaluate truth value of quantities. "
            "Evaluate array with q.value.all(...)"
        )

    def any(self, axis=None, out=None):
        raise TypeError(
            "cannot evaluate truth value of quantities. "
            "Evaluate array with q.value.any(...)"
        )


    def diff(self, n=1, axis=-1):
        return self._wrap_function(np.diff, n, axis)

    def ediff1d(self, to_end=None, to_begin=None):
        return self._wrap_function(np.ediff1d, to_end, to_begin)

    if NUMPY_LT_1_22:

        @deprecated("5.3", alternative="np.nansum", obj_type="method")
        def nansum(self, axis=None, out=None, keepdims=False):
            return self._wrap_function(np.nansum, axis, out=out, keepdims=keepdims)

    else:

        @deprecated("5.3", alternative="np.nansum", obj_type="method")
        def nansum(
            self, axis=None, out=None, keepdims=False, *, initial=None, where=True
        ):
            if initial is not None:
                initial = self._to_own_unit(initial)
            return self._wrap_function(
                np.nansum,
                axis,
                out=out,
                keepdims=keepdims,
                initial=initial,
                where=where,
            )

    def insert(self, obj, values, axis=None):
        """
        Insert values along the given axis before the given indices and return
        a new `~astropy.units.Quantity` object.

        This is a thin wrapper around the `numpy.insert` function.

        Parameters
        ----------
        obj : int, slice or sequence of int
            Object that defines the index or indices before which ``values`` is
            inserted.
        values : array-like
            Values to insert.  If the type of ``values`` is different
            from that of quantity, ``values`` is converted to the matching type.
            ``values`` should be shaped so that it can be broadcast appropriately
            The unit of ``values`` must be consistent with this quantity.
        axis : int, optional
            Axis along which to insert ``values``.  If ``axis`` is None then
            the quantity array is flattened before insertion.

        Returns
        -------
        out : `~astropy.units.Quantity`
            A copy of quantity with ``values`` inserted.  Note that the
            insertion does not occur in-place: a new quantity array is returned.

        Examples
        --------
        >>> import astropy.units as u
        >>> q = [1, 2] * u.m
        >>> q.insert(0, 50 * u.cm)
        <Quantity [ 0.5,  1.,  2.] m>

        >>> q = [[1, 2], [3, 4]] * u.m
        >>> q.insert(1, [10, 20] * u.m, axis=0)
        <Quantity [[  1.,  2.],
                   [ 10., 20.],
                   [  3.,  4.]] m>

        >>> q.insert(1, 10 * u.m, axis=1)
        <Quantity [[  1., 10.,  2.],
                   [  3., 10.,  4.]] m>

        """
        out_array = np.insert(self.value, obj, self._to_own_unit(values), axis)
        return self._new_view(out_array)


class SpecificTypeQuantity(Quantity):

    _equivalent_unit = None

    _unit = None

    _default_unit = None

    __array_priority__ = Quantity.__array_priority__ + 10

    def __quantity_subclass__(self, unit):
        if unit.is_equivalent(self._equivalent_unit):
            return type(self), True
        else:
            return super().__quantity_subclass__(unit)[0], False

    def _set_unit(self, unit):
        if unit is None or not unit.is_equivalent(self._equivalent_unit):
            raise UnitTypeError(
                "{} instances require units equivalent to '{}'".format(
                    type(self).__name__, self._equivalent_unit
                )
                + (
                    ", but no unit was given."
                    if unit is None
                    else f", so cannot set it to '{unit}'."
                )
            )

        super()._set_unit(unit)


def isclose(a, b, rtol=1.0e-5, atol=None, equal_nan=False, **kwargs):
    unquantified_args = _unquantify_allclose_arguments(a, b, rtol, atol)
    return np.isclose(*unquantified_args, equal_nan=equal_nan, **kwargs)


def allclose(a, b, rtol=1.0e-5, atol=None, equal_nan=False, **kwargs) -> bool:
    unquantified_args = _unquantify_allclose_arguments(a, b, rtol, atol)
    return np.allclose(*unquantified_args, equal_nan=equal_nan, **kwargs)


def _unquantify_allclose_arguments(actual, desired, rtol, atol):
    actual = Quantity(actual, subok=True, copy=False)

    desired = Quantity(desired, subok=True, copy=False)
    try:
        desired = desired.to(actual.unit)
    except UnitsError:
        raise UnitsError(
            f"Units for 'desired' ({desired.unit}) and 'actual' "
            f"({actual.unit}) are not convertible"
        )

    if atol is None:
        atol = Quantity(0)
    else:
        atol = Quantity(atol, subok=True, copy=False)
        try:
            atol = atol.to(actual.unit)
        except UnitsError:
            raise UnitsError(
                f"Units for 'atol' ({atol.unit}) and 'actual' "
                f"({actual.unit}) are not convertible"
            )

    rtol = Quantity(rtol, subok=True, copy=False)
    try:
        rtol = rtol.to(dimensionless_unscaled)
    except Exception:
        raise UnitsError("'rtol' should be dimensionless")

    return actual.value, desired.value, rtol.value, atol.value
