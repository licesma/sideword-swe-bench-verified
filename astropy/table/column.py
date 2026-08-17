
import itertools
import warnings
import weakref
from copy import deepcopy

import numpy as np
from numpy import ma

from astropy.units import Quantity, StructuredUnit, Unit
from astropy.utils.console import color_print
from astropy.utils.data_info import BaseColumnInfo, dtype_info_name
from astropy.utils.metadata import MetaData
from astropy.utils.misc import dtype_bytes_or_chars

from . import groups, pprint

from ._column_mixins import _ColumnGetitemShim, _MaskedColumnGetitemShim

FORMATTER = pprint.TableFormatter()


class StringTruncateWarning(UserWarning):

    pass


warnings.simplefilter("always", StringTruncateWarning)


def _auto_names(n_cols):
    from . import conf

    return [str(conf.auto_colname).format(i) for i in range(n_cols)]


_comparison_functions = {
    np.greater,
    np.greater_equal,
    np.less,
    np.less_equal,
    np.not_equal,
    np.equal,
    np.isfinite,
    np.isinf,
    np.isnan,
    np.sign,
    np.signbit,
}


def col_copy(col, copy_indices=True):
    if isinstance(col, BaseColumn):
        return col.copy()

    newcol = col.copy() if hasattr(col, "copy") else deepcopy(col)
    if "info" in col.__dict__:
        newcol.info = col.info
        if copy_indices and col.info.indices:
            newcol.info.indices = deepcopy(col.info.indices)
            for index in newcol.info.indices:
                index.replace_col(col, newcol)

    return newcol


class FalseArray(np.ndarray):

    def __new__(cls, shape):
        obj = np.zeros(shape, dtype=bool).view(cls)
        return obj

    def __setitem__(self, item, val):
        val = np.asarray(val)
        if np.any(val):
            raise ValueError(
                f"Cannot set any element of {type(self).__name__} class to True"
            )


def _expand_string_array_for_values(arr, values):
    if arr.dtype.kind in ("U", "S") and values is not np.ma.masked:
        values_str_len = np.char.str_len(values).max()

        arr_str_len = dtype_bytes_or_chars(arr.dtype)
        if arr_str_len and values_str_len > arr_str_len:
            arr_dtype = arr.dtype.byteorder + arr.dtype.kind + str(values_str_len)
            arr = arr.astype(arr_dtype)

    return arr


def _convert_sequence_data_to_array(data, dtype=None):
    np_ma_masked = np.ma.masked

    if (
        hasattr(data, "__len__")
        and len(data) > 0
        and all(
            isinstance(val, np.ma.MaskedArray) and val is not np_ma_masked
            for val in data
        )
    ):
        np_data = np.ma.array(data, dtype=dtype)
        return np_data

    with warnings.catch_warnings(record=True) as warns:
        warnings.filterwarnings(
            "always", category=UserWarning, message=".*converting a masked element.*"
        )
        warnings.filterwarnings(
            "always",
            category=FutureWarning,
            message=".*Promotion of numbers and bools to strings.*",
        )
        try:
            np_data = np.array(data, dtype=dtype)
        except np.ma.MaskError:
            np_data = np.array(data)
        except Exception:
            try:
                np_data = Quantity(data, dtype)
            except Exception:
                dtype = object
                np_data = np.array(data, dtype=dtype)

    if np_data.ndim == 0 or (np_data.ndim > 0 and len(np_data) == 0):
        return data

    if len(warns) == 0 and np_data.dtype.kind in ("i", "f"):
        return np_data


    any_statement = "d0 is ma_masked"
    for ii in reversed(range(np_data.ndim)):
        if ii == 0:
            any_statement = f"any({any_statement} for d0 in data)"
        elif ii == np_data.ndim - 1:
            any_statement = f"any(d{ii} is ma_masked for d{ii} in d{ii-1})"
        else:
            any_statement = f"any({any_statement} for d{ii} in d{ii-1})"
    context = {"ma_masked": np.ma.masked, "data": data}
    has_masked = eval(any_statement, context)

    if has_masked:
        mask = np.zeros(np_data.shape, dtype=bool)
        data_filled = np.array(data, dtype=object)

        if np_data.dtype.kind == "U":
            fill = ""
        elif np_data.dtype.kind == "S":
            fill = b""
        else:
            fill = 0

        ranges = [range(dim) for dim in np_data.shape]
        for idxs in itertools.product(*ranges):
            val = data_filled[idxs]
            if val is np_ma_masked:
                data_filled[idxs] = fill
                mask[idxs] = True
            elif isinstance(val, bool) and dtype is None:
                dtype = bool

        if dtype is None:
            data_filled = data_filled.tolist()

        np_data = np.ma.array(np.array(data_filled, dtype=dtype), mask=mask)

    return np_data


def _make_compare(oper):

    def _compare(self, other):
        op = oper

        if isinstance(other, Quantity):
            return NotImplemented

        if (
            self.dtype.kind == "U"
            and isinstance(other, Column)
            and other.dtype.kind == "S"
        ):
            return NotImplemented

        if self.dtype.char == "S":
            other = self._encode_str(other)

        result = getattr(super(Column, self), op)(other)
        return result.data if isinstance(result, Column) else result

    return _compare


class ColumnInfo(BaseColumnInfo):

    attr_names = BaseColumnInfo.attr_names | {"groups"}
    _attrs_no_copy = BaseColumnInfo._attrs_no_copy | {"groups"}
    attrs_from_parent = attr_names
    _supports_indexing = True
    _represent_as_dict_primary_data = "data"

    def _represent_as_dict(self):
        result = super()._represent_as_dict()
        names = self._parent.dtype.names
        if names is None:
            return result

        from .serialize import SerializedColumn

        data = SerializedColumn()
        unit = self.unit
        if isinstance(unit, StructuredUnit) and len(unit) == len(names):
            units = unit.values()
            unit = None
        else:
            units = [None] * len(names)
        for name, part_unit in zip(names, units):
            part = Column(self._parent[name])
            part.unit = part_unit
            part.description = None
            part.meta = {}
            part.format = None
            data[name] = part

        result["data"] = data
        if shape := self._parent.shape[1:]:
            result["shape"] = list(shape)
        if unit is not None and unit != "":
            result["unit"] = unit
        if self.format is not None:
            result["format"] = self.format
        if self.description is not None:
            result["description"] = self.description
        if self.meta:
            result["meta"] = self.meta

        return result

    def _construct_from_dict(self, map):
        if not isinstance(map.get("data"), dict):
            return super()._construct_from_dict(map)

        data = map.pop("data")
        shape = tuple(map.pop("shape", ()))
        dtype = np.dtype(
            [
                (name, part.dtype, part.shape[len(shape) + 1 :])
                for name, part in data.items()
            ]
        )
        units = tuple(col.info.unit for col in data.values())
        if all(unit is not None for unit in units):
            map["unit"] = StructuredUnit(units, dtype)
        map.update(dtype=dtype, shape=shape, length=len(data[dtype.names[0]]))
        result = super()._construct_from_dict(map)
        for name in dtype.names:
            result[name] = data[name]
        return result

    def new_like(self, cols, length, metadata_conflicts="warn", name=None):
        attrs = self.merge_cols_attributes(
            cols, metadata_conflicts, name, ("meta", "unit", "format", "description")
        )

        return self._parent_cls(length=length, **attrs)

    def get_sortable_arrays(self):
        return [self._parent]


class BaseColumn(_ColumnGetitemShim, np.ndarray):
    meta = MetaData()

    def __new__(
        cls,
        data=None,
        name=None,
        dtype=None,
        shape=(),
        length=0,
        description=None,
        unit=None,
        format=None,
        meta=None,
        copy=False,
        copy_indices=True,
    ):
        if data is None:
            self_data = np.zeros((length,) + shape, dtype=dtype)
        elif isinstance(data, BaseColumn) and hasattr(data, "_name"):
            self_data = np.array(data.data, dtype=dtype, copy=copy)
            if description is None:
                description = data.description
            if unit is None:
                unit = unit or data.unit
            if format is None:
                format = data.format
            if meta is None:
                meta = data.meta
            if name is None:
                name = data.name
        elif isinstance(data, Quantity):
            if unit is None:
                self_data = np.array(data, dtype=dtype, copy=copy)
                unit = data.unit
            else:
                self_data = Quantity(data, unit, dtype=dtype, copy=copy).value
            if "info" in data.__dict__:
                if description is None:
                    description = data.info.description
                if format is None:
                    format = data.info.format
                if meta is None:
                    meta = data.info.meta

        else:
            if np.dtype(dtype).char == "S":
                data = cls._encode_str(data)
            self_data = np.array(data, dtype=dtype, copy=copy)

        self = self_data.view(cls)
        self._name = None if name is None else str(name)
        self._parent_table = None
        self.unit = unit
        self._format = format
        self.description = description
        self.meta = meta
        self.indices = deepcopy(getattr(data, "indices", [])) if copy_indices else []
        for index in self.indices:
            index.replace_col(data, self)

        return self

    @property
    def data(self):
        return self.view(np.ndarray)

    @property
    def value(self):
        return self.data

    @property
    def parent_table(self):
        if getattr(self, "_parent_table", None) is None:
            return None
        else:
            return self._parent_table()

    @parent_table.setter
    def parent_table(self, table):
        if table is None:
            self._parent_table = None
        else:
            self._parent_table = weakref.ref(table)

    info = ColumnInfo()

    def copy(self, order="C", data=None, copy_data=True):
        if data is None:
            data = self.data
            if copy_data:
                data = data.copy(order)

        out = data.view(self.__class__)
        out.__array_finalize__(self)

        if self.meta is not None:
            out.meta = self.meta

        if isinstance(self, MaskedColumn):
            out._mask = data._mask

        self._copy_groups(out)

        return out

    def __setstate__(self, state):
        names = ("_name", "_unit", "_format", "description", "meta", "indices")
        attrs = {name: val for name, val in zip(names, state[-1])}

        state = state[:-1]

        super_class = ma.MaskedArray if isinstance(self, ma.MaskedArray) else np.ndarray
        super_class.__setstate__(self, state)

        for name, val in attrs.items():
            setattr(self, name, val)
        self._parent_table = None

    def __reduce__(self):
        super_class = ma.MaskedArray if isinstance(self, ma.MaskedArray) else np.ndarray
        reconstruct_func, reconstruct_func_args, state = super_class.__reduce__(self)

        column_state = (
            self.name,
            self.unit,
            self.format,
            self.description,
            self.meta,
            self.indices,
        )
        state = state + (column_state,)

        return reconstruct_func, reconstruct_func_args, state

    def __array_finalize__(self, obj):
        if obj is None:
            return

        if callable(super().__array_finalize__):
            super().__array_finalize__(obj)

        self.parent_table = None
        if not hasattr(self, "indices"):
            self.indices = []
        self._copy_attrs(obj)
        if "info" in getattr(obj, "__dict__", {}):
            self.info = obj.info

    def __array_wrap__(self, out_arr, context=None):
        out_arr = super().__array_wrap__(out_arr, context)
        if self.shape != out_arr.shape or (
            isinstance(out_arr, BaseColumn)
            and (context is not None and context[0] in _comparison_functions)
        ):
            return out_arr.data[()]
        else:
            return out_arr

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        if val is not None:
            val = str(val)

        if self.parent_table is not None:
            table = self.parent_table
            table.columns._rename_column(self.name, val)

        self._name = val

    @property
    def format(self):
        return self._format

    @format.setter
    def format(self, format_string):
        prev_format = getattr(self, "_format", None)

        self._format = format_string

        try:
            self.pformat(max_lines=1)
        except Exception as err:
            self._format = prev_format
            raise ValueError(
                "Invalid format for column '{}': could not display "
                "values in this column using this format".format(self.name)
            ) from err

    @property
    def descr(self):
        return (self.name, self.dtype.str, self.shape[1:])

    def iter_str_vals(self):
        _pformat_col_iter = self._formatter._pformat_col_iter
        yield from _pformat_col_iter(
            self, -1, show_name=False, show_unit=False, show_dtype=False, outs={}
        )

    def attrs_equal(self, col):
        if not isinstance(col, BaseColumn):
            raise ValueError("Comparison `col` must be a Column or MaskedColumn object")

        attrs = ("name", "unit", "dtype", "format", "description", "meta")
        equal = all(getattr(self, x) == getattr(col, x) for x in attrs)

        return equal

    @property
    def _formatter(self):
        return FORMATTER if (self.parent_table is None) else self.parent_table.formatter

    def pformat(
        self,
        max_lines=None,
        show_name=True,
        show_unit=False,
        show_dtype=False,
        html=False,
    ):
        _pformat_col = self._formatter._pformat_col
        lines, outs = _pformat_col(
            self,
            max_lines,
            show_name=show_name,
            show_unit=show_unit,
            show_dtype=show_dtype,
            html=html,
        )
        return lines

    def pprint(self, max_lines=None, show_name=True, show_unit=False, show_dtype=False):
        _pformat_col = self._formatter._pformat_col
        lines, outs = _pformat_col(
            self,
            max_lines,
            show_name=show_name,
            show_unit=show_unit,
            show_dtype=show_dtype,
        )

        n_header = outs["n_header"]
        for i, line in enumerate(lines):
            if i < n_header:
                color_print(line, "red")
            else:
                print(line)

    def more(self, max_lines=None, show_name=True, show_unit=False):
        _more_tabcol = self._formatter._more_tabcol
        _more_tabcol(
            self, max_lines=max_lines, show_name=show_name, show_unit=show_unit
        )

    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, unit):
        if unit is None:
            self._unit = None
        else:
            self._unit = Unit(unit, parse_strict="silent")

    @unit.deleter
    def unit(self):
        self._unit = None

    def searchsorted(self, v, side="left", sorter=None):
        a = self.data
        if a.dtype.kind == "S" and not isinstance(v, bytes):
            v = np.asarray(v)
            if v.dtype.kind == "U":
                v = np.char.encode(v, "utf-8")
        return np.searchsorted(a, v, side=side, sorter=sorter)

    searchsorted.__doc__ = np.ndarray.searchsorted.__doc__

    def convert_unit_to(self, new_unit, equivalencies=[]):
        if self.unit is None:
            raise ValueError("No unit set on column")
        self.data[:] = self.unit.to(new_unit, self.data, equivalencies=equivalencies)
        self.unit = new_unit

    @property
    def groups(self):
        if not hasattr(self, "_groups"):
            self._groups = groups.ColumnGroups(self)
        return self._groups

    def group_by(self, keys):
        return groups.column_group_by(self, keys)

    def _copy_groups(self, out):
        if self.parent_table:
            if hasattr(self.parent_table, "_groups"):
                out._groups = groups.ColumnGroups(
                    out, indices=self.parent_table._groups._indices
                )
        elif hasattr(self, "_groups"):
            out._groups = groups.ColumnGroups(out, indices=self._groups._indices)

    def __repr__(self):
        return np.asarray(self).__repr__()

    @property
    def quantity(self):
        return Quantity(
            self, self.unit, copy=False, dtype=self.dtype, order="A", subok=True
        )

    def to(self, unit, equivalencies=[], **kwargs):
        return self.quantity.to(unit, equivalencies)

    def _copy_attrs(self, obj):
        for attr in ("name", "unit", "_format", "description"):
            val = getattr(obj, attr, None)
            setattr(self, attr, val)

        obj_meta = getattr(obj, "meta", None)
        if obj_meta:
            self.meta = obj_meta.copy()

    @staticmethod
    def _encode_str(value):
        if isinstance(value, str):
            value = value.encode("utf-8")
        elif isinstance(value, bytes) or value is np.ma.masked:
            pass
        else:
            arr = np.asarray(value)
            if arr.dtype.char == "U":
                arr = np.char.encode(arr, encoding="utf-8")
                if isinstance(value, np.ma.MaskedArray):
                    arr = np.ma.array(arr, mask=value.mask, copy=False)
            value = arr

        return value

    def tolist(self):
        if self.dtype.kind == "S":
            return np.chararray.decode(self, encoding="utf-8").tolist()
        else:
            return super().tolist()


class Column(BaseColumn):

    def __new__(
        cls,
        data=None,
        name=None,
        dtype=None,
        shape=(),
        length=0,
        description=None,
        unit=None,
        format=None,
        meta=None,
        copy=False,
        copy_indices=True,
    ):
        if isinstance(data, MaskedColumn) and np.any(data.mask):
            raise TypeError(
                "Cannot convert a MaskedColumn with masked value to a Column"
            )

        self = super().__new__(
            cls,
            data=data,
            name=name,
            dtype=dtype,
            shape=shape,
            length=length,
            description=description,
            unit=unit,
            format=format,
            meta=meta,
            copy=copy,
            copy_indices=copy_indices,
        )
        return self

    def __setattr__(self, item, value):
        if not isinstance(self, MaskedColumn) and item == "mask":
            raise AttributeError(
                "cannot set mask value to a column in non-masked Table"
            )
        super().__setattr__(item, value)

        if item == "unit" and issubclass(self.dtype.type, np.number):
            try:
                converted = self.parent_table._convert_col_for_table(self)
            except AttributeError:
                pass
            else:
                if converted is not self:
                    self.parent_table.replace_column(self.name, converted)

    def _base_repr_(self, html=False):
        if self.ndim == 0:
            return repr(self.item())

        descr_vals = [self.__class__.__name__]
        unit = None if self.unit is None else str(self.unit)
        shape = None if self.ndim <= 1 else self.shape[1:]
        for attr, val in (
            ("name", self.name),
            ("dtype", dtype_info_name(self.dtype)),
            ("shape", shape),
            ("unit", unit),
            ("format", self.format),
            ("description", self.description),
            ("length", len(self)),
        ):
            if val is not None:
                descr_vals.append(f"{attr}={val!r}")

        descr = "<" + " ".join(descr_vals) + ">\n"

        if html:
            from astropy.utils.xml.writer import xml_escape

            descr = xml_escape(descr)

        data_lines, outs = self._formatter._pformat_col(
            self, show_name=False, show_unit=False, show_length=False, html=html
        )

        out = descr + "\n".join(data_lines)

        return out

    def _repr_html_(self):
        return self._base_repr_(html=True)

    def __repr__(self):
        return self._base_repr_(html=False)

    def __str__(self):
        if self.ndim == 0:
            return str(self.item())

        lines, outs = self._formatter._pformat_col(self)
        return "\n".join(lines)

    def __bytes__(self):
        return str(self).encode("utf-8")

    def _check_string_truncate(self, value):
        value = np.asanyarray(value, dtype=self.dtype.type)
        if value.size == 0:
            return
        value_str_len = np.char.str_len(value).max()

        self_str_len = dtype_bytes_or_chars(self.dtype)

        if value_str_len > self_str_len:
            warnings.warn(
                "truncated right side string(s) longer than {} "
                "character(s) during assignment".format(self_str_len),
                StringTruncateWarning,
                stacklevel=3,
            )

    def __setitem__(self, index, value):
        if self.dtype.char == "S":
            value = self._encode_str(value)

        if issubclass(self.dtype.type, np.character):
            self._check_string_truncate(value)

        self.info.adjust_indices(index, value, len(self))

        self.data[index] = value

    __eq__ = _make_compare("__eq__")
    __ne__ = _make_compare("__ne__")
    __gt__ = _make_compare("__gt__")
    __lt__ = _make_compare("__lt__")
    __ge__ = _make_compare("__ge__")
    __le__ = _make_compare("__le__")

    def insert(self, obj, values, axis=0):
        if self.dtype.kind == "O":
            data = np.insert(self, obj, None, axis=axis)
            data[obj] = values
        else:
            self_for_insert = _expand_string_array_for_values(self, values)
            data = np.insert(self_for_insert, obj, values, axis=axis)

        out = data.view(self.__class__)
        out.__array_finalize__(self)
        return out

    name = BaseColumn.name
    unit = BaseColumn.unit
    copy = BaseColumn.copy
    more = BaseColumn.more
    pprint = BaseColumn.pprint
    pformat = BaseColumn.pformat
    convert_unit_to = BaseColumn.convert_unit_to
    quantity = BaseColumn.quantity
    to = BaseColumn.to


class MaskedColumnInfo(ColumnInfo):

    attr_names = ColumnInfo.attr_names | {"serialize_method"}

    _represent_as_dict_primary_data = "data"

    mask_val = np.ma.masked

    def __init__(self, bound=False):
        super().__init__(bound)

        if bound:
            self.serialize_method = {
                "fits": "null_value",
                "ecsv": "null_value",
                "hdf5": "data_mask",
                "parquet": "data_mask",
                None: "null_value",
            }

    def _represent_as_dict(self):
        out = super()._represent_as_dict()
        if self._parent.dtype.names is not None:
            return out

        col = self._parent

        method = self.serialize_method[self._serialize_context]

        if method == "data_mask":
            out["data"] = col.data.data

            if np.any(col.mask):
                out["mask"] = col.mask

        elif method == "null_value":
            pass

        else:
            raise ValueError(
                'serialize method must be either "data_mask" or "null_value"'
            )

        return out


class MaskedColumn(Column, _MaskedColumnGetitemShim, ma.MaskedArray):

    info = MaskedColumnInfo()

    def __new__(
        cls,
        data=None,
        name=None,
        mask=None,
        fill_value=None,
        dtype=None,
        shape=(),
        length=0,
        description=None,
        unit=None,
        format=None,
        meta=None,
        copy=False,
        copy_indices=True,
    ):
        if mask is None:
            mask = ma.MaskedArray(data).mask
            if mask is np.ma.nomask:
                mask = False
            elif copy:
                mask = mask.copy()

        elif mask is np.ma.nomask:
            mask = False
        else:
            mask = deepcopy(mask)


        self_data = BaseColumn(
            data,
            dtype=dtype,
            shape=shape,
            length=length,
            name=name,
            unit=unit,
            format=format,
            description=description,
            meta=meta,
            copy=copy,
            copy_indices=copy_indices,
        )
        self = ma.MaskedArray.__new__(cls, data=self_data, mask=mask)
        if "info" in getattr(data, "__dict__", {}):
            self.info = data.info

        if fill_value is None:
            data_fill_value = getattr(data, "fill_value", None)
            if (
                data_fill_value is not None
                and data_fill_value != np.ma.default_fill_value(data.dtype)
            ):
                fill_value = np.array(data_fill_value, self.dtype)[()]
        self.fill_value = fill_value

        self.parent_table = None

        for index in self.indices:
            index.replace_col(self_data, self)

        return self

    @property
    def fill_value(self):
        return self.get_fill_value()

    @fill_value.setter
    def fill_value(self, val):
        self._fill_value = None

        self.set_fill_value(val)

    @property
    def data(self):
        out = self.view(np.ma.MaskedArray)
        out._baseclass = np.ndarray
        return out

    def filled(self, fill_value=None):
        if fill_value is None:
            fill_value = self.fill_value

        data = super().filled(fill_value)
        column_cls = (
            self.parent_table.Column if (self.parent_table is not None) else Column
        )

        out = column_cls(
            name=self.name,
            data=data,
            unit=self.unit,
            format=self.format,
            description=self.description,
            meta=deepcopy(self.meta),
        )
        return out

    def insert(self, obj, values, mask=None, axis=0):
        self_ma = self.data

        if self.dtype.kind == "O":
            new_data = np.insert(self_ma.data, obj, None, axis=axis)
            new_data[obj] = values
        else:
            self_ma = _expand_string_array_for_values(self_ma, values)
            new_data = np.insert(self_ma.data, obj, values, axis=axis)

        if mask is None:
            mask = getattr(values, "mask", np.ma.nomask)
            if mask is np.ma.nomask:
                if self.dtype.kind == "O":
                    mask = False
                else:
                    mask = np.zeros(np.shape(values), dtype=bool)

        new_mask = np.insert(self_ma.mask, obj, mask, axis=axis)
        new_ma = np.ma.array(new_data, mask=new_mask, copy=False)

        out = new_ma.view(self.__class__)
        out.parent_table = None
        out.indices = []
        out._copy_attrs(self)
        out.fill_value = self.fill_value

        return out

    def _copy_attrs_slice(self, out):
        if out.__class__ is self.__class__:
            if "info" in self.__dict__:
                out.info = self.info
            out.parent_table = None
            if out.indices is self.indices:
                out.indices = []
            out._copy_attrs(self)
        return out

    def __setitem__(self, index, value):
        if self.dtype.char == "S":
            value = self._encode_str(value)

        if issubclass(self.dtype.type, np.character):
            value = np.ma.asanyarray(value, dtype=self.dtype.type)

            self._check_string_truncate(value.filled(""))

        self.info.adjust_indices(index, value, len(self))

        ma.MaskedArray.__setitem__(self, index, value)

    name = BaseColumn.name
    copy = BaseColumn.copy
    more = BaseColumn.more
    pprint = BaseColumn.pprint
    pformat = BaseColumn.pformat
    convert_unit_to = BaseColumn.convert_unit_to
