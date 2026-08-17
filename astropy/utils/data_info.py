



import os
import re
import sys
import warnings
import weakref
from collections import OrderedDict
from contextlib import contextmanager
from copy import deepcopy
from functools import partial
from io import StringIO

import numpy as np

from . import metadata

__all__ = [
    "data_info_factory",
    "dtype_info_name",
    "BaseColumnInfo",
    "DataInfo",
    "MixinInfo",
    "ParentDtypeInfo",
]

IGNORE_WARNINGS = (
    dict(
        category=RuntimeWarning,
        message=(
            "All-NaN|"
            "Mean of empty slice|Degrees of freedom <= 0|"
            "invalid value encountered in sqrt"
        ),
    ),
)


@contextmanager
def serialize_context_as(context):
    old_context = BaseColumnInfo._serialize_context
    BaseColumnInfo._serialize_context = context
    try:
        yield
    finally:
        BaseColumnInfo._serialize_context = old_context


def dtype_info_name(dtype):
    dtype = np.dtype(dtype)
    if dtype.names is not None:
        info_names = ", ".join(dtype_info_name(dt[0]) for dt in dtype.fields.values())
        return f"({info_names})"
    if dtype.subdtype is not None:
        dtype, shape = dtype.subdtype
    else:
        shape = ()

    if dtype.kind in ("S", "U"):
        type_name = "bytes" if dtype.kind == "S" else "str"
        length = re.search(r"(\d+)", dtype.str).group(1)
        out = type_name + length
    else:
        out = dtype.name

    if shape:
        out += f"[{','.join(str(n) for n in shape)}]"

    return out


def data_info_factory(names, funcs):
    """
    Factory to create a function that can be used as an ``option``
    for outputting data object summary information.

    Examples
    --------
    >>> from astropy.utils.data_info import data_info_factory
    >>> from astropy.table import Column
    >>> c = Column([4., 3., 2., 1.])
    >>> mystats = data_info_factory(names=['min', 'median', 'max'],
    ...                             funcs=[np.min, np.median, np.max])
    >>> c.info(option=mystats)
    min = 1
    median = 2.5
    max = 4
    n_bad = 0
    length = 4

    Parameters
    ----------
    names : list
        List of information attribute names
    funcs : list
        List of functions that compute the corresponding information attribute

    Returns
    -------
    func : function
        Function that can be used as a data info option
    """

    def func(dat):
        outs = []
        for name, func in zip(names, funcs):
            try:
                if isinstance(func, str):
                    out = getattr(dat, func)()
                else:
                    out = func(dat)
            except Exception:
                outs.append("--")
            else:
                try:
                    outs.append(f"{out:g}")
                except (TypeError, ValueError):
                    outs.append(str(out))

        return OrderedDict(zip(names, outs))

    return func


def _get_obj_attrs_map(obj, attrs):
    out = {}
    for attr in attrs:
        val = getattr(obj, attr, None)

        if val is not None:
            out[attr] = val
    return out


def _get_data_attribute(dat, attr=None):
    if attr == "class":
        val = type(dat).__name__
    elif attr == "dtype":
        val = dtype_info_name(dat.info.dtype)
    elif attr == "shape":
        datshape = dat.shape[1:]
        val = datshape if datshape else ""
    else:
        val = getattr(dat.info, attr)
    if val is None:
        val = ""
    return str(val)


class InfoAttribute:
    def __init__(self, attr, default=None):
        self.attr = attr
        self.default = default

    def __get__(self, instance, owner_cls):
        if instance is None:
            return self

        return instance._attrs.get(self.attr, self.default)

    def __set__(self, instance, value):
        if instance is None:
            raise ValueError("cannot set unbound descriptor")

        instance._attrs[self.attr] = value


class ParentAttribute:
    def __init__(self, attr):
        self.attr = attr

    def __get__(self, instance, owner_cls):
        if instance is None:
            return self

        return getattr(instance._parent, self.attr)

    def __set__(self, instance, value):
        if instance is None:
            raise ValueError("cannot set unbound descriptor")

        setattr(instance._parent, self.attr, value)


class DataInfoMeta(type):
    def __new__(mcls, name, bases, dct):
        dct.setdefault("__slots__", [])
        return super().__new__(mcls, name, bases, dct)

    def __init__(cls, name, bases, dct):
        super().__init__(name, bases, dct)

        for attr in cls.attr_names:
            if attr not in dct:
                cls_attr = getattr(cls, attr, None)
                if attr in cls.attrs_from_parent:
                    if "attrs_from_parent" in dct and not isinstance(
                        cls_attr, ParentAttribute
                    ):
                        setattr(cls, attr, ParentAttribute(attr))
                elif not cls_attr or isinstance(cls_attr, ParentAttribute):
                    setattr(
                        cls, attr, InfoAttribute(attr, cls._attr_defaults.get(attr))
                    )


class DataInfo(metaclass=DataInfoMeta):

    _stats = ["mean", "std", "min", "max"]
    attrs_from_parent = set()
    attr_names = {"name", "unit", "dtype", "format", "description", "meta"}
    _attr_defaults = {"dtype": np.dtype("O")}
    _attrs_no_copy = set()
    _info_summary_attrs = ("dtype", "shape", "unit", "format", "description", "class")
    __slots__ = ["_parent_cls", "_parent_ref", "_attrs"]
    _represent_as_dict_attrs = ()

    _construct_from_dict_args = ()

    _represent_as_dict_primary_data = None

    def __init__(self, bound=False):
        if bound:
            self._attrs = {}

    @property
    def _parent(self):
        try:
            parent = self._parent_ref()
        except AttributeError:
            return None

        if parent is None:
            raise AttributeError(
                """\
failed to access "info" attribute on a temporary object.

It looks like you have done something like ``col[3:5].info`` or
``col.quantity.info``, i.e.  you accessed ``info`` from a temporary slice
object that only exists momentarily.  This has failed because the reference to
that temporary object is now lost.  Instead force a permanent reference (e.g.
``c = col[3:5]`` followed by ``c.info``)."""
            )

        return parent

    def __get__(self, instance, owner_cls):
        if instance is None:
            self._parent_cls = owner_cls
            return self

        info = instance.__dict__.get("info")
        if info is None:
            info = instance.__dict__["info"] = self.__class__(bound=True)
        info._parent_ref = weakref.ref(instance)
        return info

    def __set__(self, instance, value):
        if instance is None:
            raise ValueError("cannot set unbound descriptor")

        if isinstance(value, DataInfo):
            info = instance.__dict__["info"] = self.__class__(bound=True)
            attr_names = info.attr_names
            if value.__class__ is self.__class__:
                attr_names = attr_names & set(value._attrs)
            else:
                attr_names = attr_names & (value.attr_names - value._attrs_no_copy)

            for attr in attr_names - info.attrs_from_parent - info._attrs_no_copy:
                info._attrs[attr] = deepcopy(getattr(value, attr))

        else:
            raise TypeError("info must be set with a DataInfo instance")

    def __getstate__(self):
        return self._attrs

    def __setstate__(self, state):
        self._attrs = state

    def _represent_as_dict(self, attrs=None):
        if attrs is None:
            attrs = self._represent_as_dict_attrs
        return _get_obj_attrs_map(self._parent, attrs)

    def _construct_from_dict(self, map):
        args = [map.pop(attr) for attr in self._construct_from_dict_args]
        return self._parent_cls(*args, **map)

    info_summary_attributes = staticmethod(
        data_info_factory(
            names=_info_summary_attrs,
            funcs=[
                partial(_get_data_attribute, attr=attr) for attr in _info_summary_attrs
            ],
        )
    )

    info_summary_stats = staticmethod(
        data_info_factory(
            names=_stats, funcs=[getattr(np, "nan" + stat) for stat in _stats]
        )
    )

    def __call__(self, option="attributes", out=""):
        """
        Write summary information about data object to the ``out`` filehandle.
        By default this prints to standard output via sys.stdout.

        The ``option`` argument specifies what type of information
        to include.  This can be a string, a function, or a list of
        strings or functions.  Built-in options are:

        - ``attributes``: data object attributes like ``dtype`` and ``format``
        - ``stats``: basic statistics: min, mean, and max

        If a function is specified then that function will be called with the
        data object as its single argument.  The function must return an
        OrderedDict containing the information attributes.

        If a list is provided then the information attributes will be
        appended for each of the options, in order.

        Examples
        --------
        >>> from astropy.table import Column
        >>> c = Column([1, 2], unit='m', dtype='int32')
        >>> c.info()
        dtype = int32
        unit = m
        class = Column
        n_bad = 0
        length = 2

        >>> c.info(['attributes', 'stats'])
        dtype = int32
        unit = m
        class = Column
        mean = 1.5
        std = 0.5
        min = 1
        max = 2
        n_bad = 0
        length = 2

        Parameters
        ----------
        option : str, callable, list of (str or callable)
            Info option, defaults to 'attributes'.
        out : file-like, None
            Output destination, defaults to sys.stdout.  If None then the
            OrderedDict with information attributes is returned

        Returns
        -------
        info : `~collections.OrderedDict` or None
            `~collections.OrderedDict` if out==None else None
        """
        if out == "":
            out = sys.stdout

        dat = self._parent
        info = OrderedDict()
        name = dat.info.name
        if name is not None:
            info["name"] = name

        options = option if isinstance(option, (list, tuple)) else [option]
        for option in options:
            if isinstance(option, str):
                if hasattr(self, "info_summary_" + option):
                    option = getattr(self, "info_summary_" + option)
                else:
                    raise ValueError(f"{option=} is not an allowed information type")

            with warnings.catch_warnings():
                for ignore_kwargs in IGNORE_WARNINGS:
                    warnings.filterwarnings("ignore", **ignore_kwargs)
                info.update(option(dat))

        if hasattr(dat, "mask"):
            n_bad = np.count_nonzero(dat.mask)
        else:
            try:
                n_bad = np.count_nonzero(np.isinf(dat) | np.isnan(dat))
            except Exception:
                n_bad = 0
        info["n_bad"] = n_bad

        try:
            info["length"] = len(dat)
        except (TypeError, IndexError):
            pass

        if out is None:
            return info

        for key, val in info.items():
            if val != "":
                out.write(f"{key} = {val}" + os.linesep)

    def __repr__(self):
        if self._parent is None:
            return super().__repr__()

        out = StringIO()
        self.__call__(out=out)
        return out.getvalue()


class BaseColumnInfo(DataInfo):

    attr_names = DataInfo.attr_names | {"parent_table", "indices"}
    _attrs_no_copy = {"parent_table", "indices"}

    _serialize_context = None
    __slots__ = ["_format_funcs", "_copy_indices"]

    @property
    def parent_table(self):
        value = self._attrs.get("parent_table")
        if callable(value):
            value = value()
        return value

    @parent_table.setter
    def parent_table(self, parent_table):
        if parent_table is None:
            self._attrs.pop("parent_table", None)
        else:
            parent_table = weakref.ref(parent_table)
            self._attrs["parent_table"] = parent_table

    def __init__(self, bound=False):
        super().__init__(bound=bound)

        if bound:
            self._format_funcs = {}

    def __set__(self, instance, value):
        try:
            if not instance.shape:
                return
        except AttributeError:
            pass

        super().__set__(instance, value)

    def iter_str_vals(self):
        col = self._parent
        if self.parent_table is None:
            from astropy.table.column import FORMATTER as formatter
        else:
            formatter = self.parent_table.formatter

        _pformat_col_iter = formatter._pformat_col_iter
        yield from _pformat_col_iter(col, -1, False, False, {})

    @property
    def indices(self):
        return self._attrs.setdefault("indices", [])

    @indices.setter
    def indices(self, indices):
        self._attrs["indices"] = indices

    def adjust_indices(self, index, value, col_len):
        if not self.indices:
            return

        if isinstance(index, slice):
            t = index.indices(col_len)
            keys = list(range(*t))
        elif isinstance(index, np.ndarray) and index.dtype.kind == "b":
            keys = np.where(index)[0]
        else:
            keys = [index]

        value = np.atleast_1d(value)
        if value.size == 1:
            value = list(value) * len(keys)

        for key, val in zip(keys, value):
            for col_index in self.indices:
                col_index.replace(key, self.name, val)

    def slice_indices(self, col_slice, item, col_len):
        from astropy.table.sorted_array import SortedArray

        if not getattr(self, "_copy_indices", True):
            col_slice.info.indices = []
            return col_slice
        elif isinstance(item, slice):
            col_slice.info.indices = [x[item] for x in self.indices]
        elif self.indices:
            if isinstance(item, np.ndarray) and item.dtype.kind == "b":
                item = np.where(item)[0]
            small = len(item) <= 0.6 * col_len
            col_slice.info.indices = []
            for index in self.indices:
                if small or isinstance(index, SortedArray):
                    new_index = index.get_slice(col_slice, item)
                else:
                    new_index = deepcopy(index)
                    new_index.replace_rows(item)
                col_slice.info.indices.append(new_index)

        return col_slice

    @staticmethod
    def merge_cols_attributes(cols, metadata_conflicts, name, attrs):
        from astropy.table.np_utils import TableMergeError

        def warn_str_func(key, left, right):
            out = (
                f"In merged column '{name}' the '{key}' attribute does not match "
                f"({left} != {right}).  Using {right} for merged output"
            )
            return out

        def getattrs(col):
            return {
                attr: getattr(col.info, attr)
                for attr in attrs
                if getattr(col.info, attr, None) is not None
            }

        out = getattrs(cols[0])
        for col in cols[1:]:
            out = metadata.merge(
                out,
                getattrs(col),
                metadata_conflicts=metadata_conflicts,
                warn_str_func=warn_str_func,
            )

        out["dtype"] = metadata.common_dtype(cols)

        uniq_shapes = {col.shape[1:] for col in cols}
        if len(uniq_shapes) != 1:
            raise TableMergeError("columns have different shapes")
        out["shape"] = uniq_shapes.pop()

        if name is not None:
            out["name"] = name

        return out

    def get_sortable_arrays(self):
        raise NotImplementedError(f"column {self.name} is not sortable")


class MixinInfo(BaseColumnInfo):
    @property
    def name(self):
        return self._attrs.get("name")

    @name.setter
    def name(self, name):
        if self.parent_table is not None:
            new_name = None if name is None else str(name)
            self.parent_table.columns._rename_column(self.name, new_name)

        self._attrs["name"] = name

    @property
    def groups(self):
        from astropy.table import groups

        return self._attrs.setdefault("groups", groups.ColumnGroups(self._parent))


class ParentDtypeInfo(MixinInfo):

    attrs_from_parent = {"dtype"}
