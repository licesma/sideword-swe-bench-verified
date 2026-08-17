

from copy import deepcopy
import numpy as np

from .bst import MinValue, MaxValue
from .sorted_array import SortedArray
from ..time import Time


class QueryError(ValueError):
    pass


class Index:
    def __new__(cls, *args, **kwargs):
        self = super().__new__(cls)

        if not args and not kwargs:
            return self

        self.__init__(*args, **kwargs)
        return SlicedIndex(self, slice(0, 0, None), original=True)

    def __init__(self, columns, engine=None, unique=False):
        from .table import Table, Column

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
                    remainder = col - col.__class__(col.jd, format='jd')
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
        raise ValueError("Column does not belong to index: {0}".format(col_name))

    def insert_row(self, pos, vals, columns):
        key = [None] * len(self.columns)
        for i, col in enumerate(columns):
            try:
                key[i] = vals[self.col_position(col.info.name)]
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
        raise ValueError("Expected int, array of ints, or slice but "
                         "got {0} in remove_rows".format(row_specifier))

    def remove_rows(self, row_specifier):
        rows = []

        for row in self.get_row_specifier(row_specifier):
            self.remove_row(row, reorder=False)
            rows.append(row)
        for row in reversed(sorted(rows)):
            self.data.shift_left(row)

    def remove_row(self, row, reorder=True):
        if not self.data.remove(tuple([col[row] for col in self.columns]), row):
            raise ValueError("Could not remove row {0} from index".format(row))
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
        row_map = dict((row, i) for i, row in enumerate(col_slice))
        self.data.replace_rows(row_map)

    def sort(self):
        self.data.sort()

    def sorted_data(self):
        return self.data.sorted_data()

    def __getitem__(self, item):
        return SlicedIndex(self, item)

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return str(self)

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
        else:
            num_rows = len(index.columns[0])
            self.start, self._stop, self.step = index_slice.indices(num_rows)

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

    def copy(self):
        if not self.original:
            self.index = deepcopy(self.index)
        return self.index

    def insert_row(self, pos, vals, columns):
        if not self._frozen:
            self.copy().insert_row(self.orig_coords(pos), vals,
                                   columns)

    def get_row_specifier(self, row_specifier):
        return [self.orig_coords(x) for x in
                self.index.get_row_specifier(row_specifier)]

    def remove_rows(self, row_specifier):
        if not self._frozen:
            self.copy().remove_rows(row_specifier)

    def replace_rows(self, col_slice):
        if not self._frozen:
            self.index.replace_rows([self.orig_coords(x) for x in col_slice])

    def sort(self):
        if not self._frozen:
            self.copy().sort()

    def __repr__(self):
        if self.original:
            return repr(self.index)
        return 'Index slice {0} of\n{1}'.format(
            (self.start, self.stop, self.step), self.index)

    def __str__(self):
        return repr(self)

    def replace_col(self, prev_col, new_col):
        self.index.replace_col(prev_col, new_col)

    def reload(self):
        self.index.reload()

    def col_position(self, col_name):
        return self.index.col_position(col_name)

    def get_slice(self, col_slice, item):
        from .table import Table
        if len(self.columns) == 1:
            return Index([col_slice], engine=self.data.__class__)
        t = Table(self.columns, copy_indices=False)
        with t.index_mode('discard_on_copy'):
            new_cols = t[item].columns.values()
        return Index(new_cols, engine=self.data.__class__)

    @property
    def columns(self):
        return self.index.columns

    @property
    def data(self):
        return self.index.data


def get_index(table, table_copy):
    cols = set(table_copy.columns)
    indices = set()
    for column in cols:
        for index in table[column].info.indices:
            if set([x.info.name for x in index.columns]) == cols:
                return index
    return None


class _IndexModeContext:

    _col_subclasses = {}

    def __init__(self, table, mode):
        self.table = table
        self.mode = mode
        self._orig_classes = []
        if mode not in ('freeze', 'discard_on_copy', 'copy_on_getitem'):
            raise ValueError("Expected a mode of either 'freeze', "
                             "'discard_on_copy', or 'copy_on_getitem', got "
                             "'{0}'".format(mode))

    def __enter__(self):
        if self.mode == 'discard_on_copy':
            self.table._copy_indices = False
        elif self.mode == 'copy_on_getitem':
            for col in self.table.columns.values():
                self._orig_classes.append(col.__class__)
                col.__class__ = self._get_copy_on_getitem_shim(col.__class__)
        else:
            for index in self.table.indices:
                index._frozen = True

    def __exit__(self, exc_type, exc_value, traceback):
        if self.mode == 'discard_on_copy':
            self.table._copy_indices = True
        elif self.mode == 'copy_on_getitem':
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

        clsname = '_{0}WithIndexCopy'.format(cls.__name__)

        new_cls = type(str(clsname), (cls,), {'__getitem__': __getitem__})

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
            raise IndexError("No index found for {0}".format(item))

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
                    raise KeyError('No matches found for key {0}'.format(key))
                else:
                    rows.extend(p)
        return rows

    def __getitem__(self, item):
        rows = self._get_rows(item)

        if len(rows) == 0:
            raise KeyError('No matches found for key {0}'.format(item))
        elif len(rows) == 1:
            return self.table[rows[0]]
        return self.table[rows]

    def __setitem__(self, key, value):
        rows = self._get_rows(key)
        if len(rows) == 0:
            raise KeyError('No matches found for key {0}'.format(key))
        elif len(rows) == 1:
            self.table[rows[0]] = value
        else:
            if len(rows) == len(value):
                for row, val in zip(rows, value):
                    self.table[row] = val
            else:
                raise ValueError('Right side should contain {0} values'.format(len(rows)))


class TableLocIndices(TableLoc):

    def __getitem__(self, item):
        rows = self._get_rows(item)
        if len(rows) == 0:
            raise KeyError('No matches found for key {0}'.format(item))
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
            raise IndexError('Invalid index for iloc: {0}'.format(item))

        return table_slice
