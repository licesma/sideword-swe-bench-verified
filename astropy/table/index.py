

from copy import deepcopy

import numpy as np

from .bst import MaxValue, MinValue
from .sorted_array import SortedArray


class QueryError(ValueError):

    pass


class Index:

    def __init__(self, columns, engine=None, unique=False):
        from astropy.time import Time

        from .table import Column, Table

        if columns is not None:
            columns = list(columns)

        if engine is not None and not isinstance(engine, type):
            self.engine = engine.__class__
            self.data = engine
            self.columns = columns
            return

        self.engine = engine or SortedArray

        if columns is None:
            columns = []
            data = []
            row_index = []
        elif len(columns) == 0:
            raise ValueError("Cannot create index without at least one column")
        elif len(columns) == 1:
            col = columns[0]
            row_index = Column(col.argsort())
            data = Table([col[row_index]])
        else:
            num_rows = len(columns[0])

            new_columns = []
            for col in columns:
                if isinstance(col, Time):
                    new_columns.append(col.jd)
                    remainder = col - col.__class__(
                        col.jd, format="jd", scale=col.scale
                    )
                    new_columns.append(remainder.jd)
                else:
                    new_columns.append(col)

            table = Table(columns + [np.arange(num_rows)], copy_indices=False)
            sort_columns = new_columns[::-1]
            try:
                lines = table[np.lexsort(sort_columns)]
            except TypeError:
                lines = table[table.argsort()]
            data = lines[lines.colnames[:-1]]
            row_index = lines[lines.colnames[-1]]

        self.data = self.engine(data, row_index, unique=unique)
        self.columns = columns

    def __len__(self):
        return len(self.columns[0])

    def replace_col(self, prev_col, new_col):
        self.columns[self.col_position(prev_col.info.name)] = new_col

    def reload(self):
        self.__init__(self.columns, engine=self.engine)

    def col_position(self, col_name):
        for i, c in enumerate(self.columns):
            if c.info.name == col_name:
                return i
        raise ValueError(f"Column does not belong to index: {col_name}")

    def insert_row(self, pos, vals, columns):
        key = [None] * len(self.columns)
        for i, col in enumerate(columns):
            try:
                key[self.col_position(col.info.name)] = vals[i]
            except ValueError:
                continue
        num_rows = len(self.columns[0])
        if pos < num_rows:
            self.data.shift_right(pos)
        self.data.add(tuple(key), pos)

    def get_row_specifier(self, row_specifier):
        if isinstance(row_specifier, (int, np.integer)):
            return (row_specifier,)
        elif isinstance(row_specifier, (list, np.ndarray)):
            return row_specifier
        elif isinstance(row_specifier, slice):
            col_len = len(self.columns[0])
            return range(*row_specifier.indices(col_len))
        raise ValueError(
            "Expected int, array of ints, or slice but got {} in remove_rows".format(
                row_specifier
            )
        )

    def remove_rows(self, row_specifier):
        rows = []

        for row in self.get_row_specifier(row_specifier):
            self.remove_row(row, reorder=False)
            rows.append(row)
        for row in reversed(sorted(rows)):
            self.data.shift_left(row)

    def remove_row(self, row, reorder=True):
        if not self.data.remove(tuple(col[row] for col in self.columns), row):
            raise ValueError(f"Could not remove row {row} from index")
        if reorder:
            self.data.shift_left(row)

    def find(self, key):
        return self.data.find(key)

    def same_prefix(self, key):
        return self.same_prefix_range(key, key, (True, True))

    def same_prefix_range(self, lower, upper, bounds=(True, True)):
        n = len(lower)
        ncols = len(self.columns)
        a = MinValue() if bounds[0] else MaxValue()
        b = MaxValue() if bounds[1] else MinValue()
        lower = lower + tuple((ncols - n) * [a])
        upper = upper + tuple((ncols - n) * [b])
        return self.data.range(lower, upper, bounds)

    def range(self, lower, upper, bounds=(True, True)):
        return self.data.range(lower, upper, bounds)

    def replace(self, row, col_name, val):
        self.remove_row(row, reorder=False)
        key = [c[row] for c in self.columns]
        key[self.col_position(col_name)] = val
        self.data.add(tuple(key), row)

    def replace_rows(self, col_slice):
        row_map = {row: i for i, row in enumerate(col_slice)}
        self.data.replace_rows(row_map)

    def sort(self):
        self.data.sort()

    def sorted_data(self):
        return self.data.sorted_data()

    def __getitem__(self, item):
        return SlicedIndex(self, item)

    def __repr__(self):
        col_names = tuple(col.info.name for col in self.columns)
        return f"<{self.__class__.__name__} columns={col_names} data={self.data}>"

    def __deepcopy__(self, memo):
        index = super().__new__(self.__class__)
        index.__init__(None, engine=self.engine)
        index.data = deepcopy(self.data, memo)
        index.columns = self.columns[:]
        memo[id(self)] = index
        return index


class SlicedIndex:

    def __init__(self, index, index_slice, original=False):
        self.index = index
        self.original = original
        self._frozen = False

        if isinstance(index_slice, tuple):
            self.start, self._stop, self.step = index_slice
        elif isinstance(index_slice, slice):
            num_rows = len(index.columns[0])
            self.start, self._stop, self.step = index_slice.indices(num_rows)
        else:
            raise TypeError("index_slice must be tuple or slice")

    @property
    def length(self):
        return 1 + (self.stop - self.start - 1) // self.step

    @property
    def stop(self):
        return len(self.index) if self.original else self._stop

    def __getitem__(self, item):
        if self.length <= 0:
            return SlicedIndex(self.index, slice(1, 0))
        start, stop, step = item.indices(self.length)
        new_start = self.orig_coords(start)
        new_stop = self.orig_coords(stop)
        new_step = self.step * step
        return SlicedIndex(self.index, (new_start, new_stop, new_step))

    def sliced_coords(self, rows):
        if self.original:
            return rows
        else:
            rows = np.array(rows)
            row0 = rows - self.start
            if self.step != 1:
                correct_mod = np.mod(row0, self.step) == 0
                row0 = row0[correct_mod]
            if self.step > 0:
                ok = (row0 >= 0) & (row0 < self.stop - self.start)
            else:
                ok = (row0 <= 0) & (row0 > self.stop - self.start)
            return row0[ok] // self.step

    def orig_coords(self, row):
        return row if self.original else self.start + row * self.step

    def find(self, key):
        return self.sliced_coords(self.index.find(key))

    def where(self, col_map):
        return self.sliced_coords(self.index.where(col_map))

    def range(self, lower, upper):
        return self.sliced_coords(self.index.range(lower, upper))

    def same_prefix(self, key):
        return self.sliced_coords(self.index.same_prefix(key))

    def sorted_data(self):
        return self.sliced_coords(self.index.sorted_data())

    def replace(self, row, col, val):
        if not self._frozen:
            self.index.replace(self.orig_coords(row), col, val)

    def get_index_or_copy(self):
        if not self.original:
            self.index = deepcopy(self.index)
        return self.index

    def insert_row(self, pos, vals, columns):
        if not self._frozen:
            self.get_index_or_copy().insert_row(self.orig_coords(pos), vals, columns)

    def get_row_specifier(self, row_specifier):
        return [
            self.orig_coords(x) for x in self.index.get_row_specifier(row_specifier)
        ]

    def remove_rows(self, row_specifier):
        if not self._frozen:
            self.get_index_or_copy().remove_rows(row_specifier)

    def replace_rows(self, col_slice):
        if not self._frozen:
            self.index.replace_rows([self.orig_coords(x) for x in col_slice])

    def sort(self):
        if not self._frozen:
            self.get_index_or_copy().sort()

    def __repr__(self):
        slice_str = (
            "" if self.original else f" slice={self.start}:{self.stop}:{self.step}"
        )
        return (
            f"<{self.__class__.__name__} original={self.original}{slice_str}"
            f" index={self.index}>"
        )

    def replace_col(self, prev_col, new_col):
        self.index.replace_col(prev_col, new_col)

    def reload(self):
        self.index.reload()

    def col_position(self, col_name):
        return self.index.col_position(col_name)

    def get_slice(self, col_slice, item):
        from .table import Table

        if len(self.columns) == 1:
            index = Index([col_slice], engine=self.data.__class__)
            return self.__class__(index, slice(0, 0, None), original=True)

        t = Table(self.columns, copy_indices=False)
        with t.index_mode("discard_on_copy"):
            new_cols = t[item].columns.values()
        index = Index(new_cols, engine=self.data.__class__)
        return self.__class__(index, slice(0, 0, None), original=True)

    @property
    def columns(self):
        return self.index.columns

    @property
    def data(self):
        return self.index.data


def get_index(table, table_copy=None, names=None):
    if names is not None and table_copy is not None:
        raise ValueError(
            'one and only one argument from "table_copy" or "names" is required'
        )

    if names is None and table_copy is None:
        raise ValueError(
            'one and only one argument from "table_copy" or "names" is required'
        )

    if names is not None:
        names = set(names)
    else:
        names = set(table_copy.colnames)

    if not names <= set(table.colnames):
        raise ValueError(f"{names} is not a subset of table columns")

    for name in names:
        for index in table[name].info.indices:
            if {col.info.name for col in index.columns} == names:
                return index

    return None


def get_index_by_names(table, names):
    names = list(names)
    for index in table.indices:
        index_names = [col.info.name for col in index.columns]
        if index_names == names:
            return index
    else:
        return None


class _IndexModeContext:

    _col_subclasses = {}

    def __init__(self, table, mode):
        self.table = table
        self.mode = mode
        self._orig_classes = []
        if mode not in ("freeze", "discard_on_copy", "copy_on_getitem"):
            raise ValueError(
                "Expected a mode of either 'freeze', "
                "'discard_on_copy', or 'copy_on_getitem', got "
                "'{}'".format(mode)
            )

    def __enter__(self):
        if self.mode == "discard_on_copy":
            self.table._copy_indices = False
        elif self.mode == "copy_on_getitem":
            for col in self.table.columns.values():
                self._orig_classes.append(col.__class__)
                col.__class__ = self._get_copy_on_getitem_shim(col.__class__)
        else:
            for index in self.table.indices:
                index._frozen = True

    def __exit__(self, exc_type, exc_value, traceback):
        if self.mode == "discard_on_copy":
            self.table._copy_indices = True
        elif self.mode == "copy_on_getitem":
            for col in reversed(self.table.columns.values()):
                col.__class__ = self._orig_classes.pop()
        else:
            for index in self.table.indices:
                index._frozen = False
                index.reload()

    def _get_copy_on_getitem_shim(self, cls):
        if cls in self._col_subclasses:
            return self._col_subclasses[cls]

        def __getitem__(self, item):
            value = cls.__getitem__(self, item)
            if type(value) is type(self):
                value = self.info.slice_indices(value, item, len(self))

            return value

        clsname = f"_{cls.__name__}WithIndexCopy"

        new_cls = type(str(clsname), (cls,), {"__getitem__": __getitem__})

        self._col_subclasses[cls] = new_cls

        return new_cls


class TableIndices(list):

    def __init__(self, lst):
        super().__init__(lst)

    def __getitem__(self, item):
        if isinstance(item, str):
            item = [item]
        if isinstance(item, (list, tuple)):
            item = list(item)
            for index in self:
                try:
                    for name in item:
                        index.col_position(name)
                    if len(index.columns) == len(item):
                        return index
                except ValueError:
                    pass
            raise IndexError(f"No index found for {item}")

        return super().__getitem__(item)


class TableLoc:

    def __init__(self, table):
        self.table = table
        self.indices = table.indices
        if len(self.indices) == 0:
            raise ValueError("Cannot create TableLoc object with no indices")

    def _get_rows(self, item):
        if isinstance(item, tuple):
            key, item = item
        else:
            key = self.table.primary_key

        index = self.indices[key]
        if len(index.columns) > 1:
            raise ValueError("Cannot use .loc on multi-column indices")

        if isinstance(item, slice):
            start = MinValue() if item.start is None else item.start
            stop = MaxValue() if item.stop is None else item.stop
            rows = index.range((start,), (stop,))
        else:
            if not isinstance(item, (list, np.ndarray)):
                item = [item]
            rows = []
            for key in item:
                p = index.find((key,))
                if len(p) == 0:
                    raise KeyError(f"No matches found for key {key}")
                else:
                    rows.extend(p)
        return rows

    def __getitem__(self, item):
        rows = self._get_rows(item)

        if len(rows) == 0:
            raise KeyError(f"No matches found for key {item}")
        elif len(rows) == 1:
            return self.table[rows[0]]
        return self.table[rows]

    def __setitem__(self, key, value):
        rows = self._get_rows(key)
        if len(rows) == 0:
            raise KeyError(f"No matches found for key {key}")
        elif len(rows) == 1:
            self.table[rows[0]] = value
        else:
            if len(rows) == len(value):
                for row, val in zip(rows, value):
                    self.table[row] = val
            else:
                raise ValueError(f"Right side should contain {len(rows)} values")


class TableLocIndices(TableLoc):
    def __getitem__(self, item):
        rows = self._get_rows(item)
        if len(rows) == 0:
            raise KeyError(f"No matches found for key {item}")
        elif len(rows) == 1:
            return rows[0]
        return rows


class TableILoc(TableLoc):

    def __init__(self, table):
        super().__init__(table)

    def __getitem__(self, item):
        if isinstance(item, tuple):
            key, item = item
        else:
            key = self.table.primary_key
        index = self.indices[key]
        rows = index.sorted_data()[item]
        table_slice = self.table[rows]

        if len(table_slice) == 0:
            raise IndexError(f"Invalid index for iloc: {item}")

        return table_slice
