
import collections
import itertools
from collections import Counter, OrderedDict
from collections.abc import Mapping, Sequence
from copy import deepcopy

import numpy as np

from astropy.units import Quantity
from astropy.utils import metadata
from astropy.utils.masked import Masked

from . import _np_utils
from .np_utils import TableMergeError
from .table import Column, MaskedColumn, QTable, Row, Table

__all__ = [
    "join",
    "setdiff",
    "hstack",
    "vstack",
    "unique",
    "join_skycoord",
    "join_distance",
]

__doctest_requires__ = {"join_skycoord": ["scipy"], "join_distance": ["scipy"]}


def _merge_table_meta(out, tables, metadata_conflicts="warn"):
    out_meta = deepcopy(tables[0].meta)
    for table in tables[1:]:
        out_meta = metadata.merge(
            out_meta, table.meta, metadata_conflicts=metadata_conflicts
        )
    out.meta.update(out_meta)


def _get_list_of_tables(tables):
    if not isinstance(tables, Sequence):
        tables = [tables]

    if len(tables) == 0:
        raise ValueError("no values provided to stack.")

    for ii, val in enumerate(tables):
        if isinstance(val, Table):
            pass
        elif isinstance(val, Row):
            tables[ii] = Table(val)
        elif isinstance(val, Quantity):
            tables[ii] = QTable([val])
        else:
            try:
                tables[ii] = Table([val])
            except (ValueError, TypeError) as err:
                raise TypeError(f"Cannot convert {val} to table column.") from err

    return tables


def _get_out_class(objs):
    out_class = objs[0].__class__
    for obj in objs[1:]:
        if issubclass(obj.__class__, out_class):
            out_class = obj.__class__

    if any(
        not (
            issubclass(out_class, obj.__class__) or out_class.info is obj.__class__.info
        )
        for obj in objs
    ):
        raise ValueError(
            f"unmergeable object classes {[type(obj).__name__ for obj in objs]}"
        )

    return out_class


def join_skycoord(distance, distance_func="search_around_sky"):
    """Helper function to join on SkyCoord columns using distance matching.

    This function is intended for use in ``table.join()`` to allow performing a
    table join where the key columns are both ``SkyCoord`` objects, matched by
    computing the distance between points and accepting values below
    ``distance``.

    The distance cross-matching is done using either
    `~astropy.coordinates.search_around_sky` or
    `~astropy.coordinates.search_around_3d`, depending on the value of
    ``distance_func``.  The default is ``'search_around_sky'``.

    One can also provide a function object for ``distance_func``, in which case
    it must be a function that follows the same input and output API as
    `~astropy.coordinates.search_around_sky`. In this case the function will
    be called with ``(skycoord1, skycoord2, distance)`` as arguments.

    Parameters
    ----------
    distance : `~astropy.units.Quantity` ['angle', 'length']
        Maximum distance between points to be considered a join match.
        Must have angular or distance units.
    distance_func : str or function
        Specifies the function for performing the cross-match based on
        ``distance``. If supplied as a string this specifies the name of a
        function in `astropy.coordinates`. If supplied as a function then that
        function is called directly.

    Returns
    -------
    join_func : function
        Function that accepts two ``SkyCoord`` columns (col1, col2) and returns
        the tuple (ids1, ids2) of pair-matched unique identifiers.

    Examples
    --------
    This example shows an inner join of two ``SkyCoord`` columns, taking any
    sources within 0.2 deg to be a match.  Note the new ``sc_id`` column which
    is added and provides a unique source identifier for the matches.

      >>> from astropy.coordinates import SkyCoord
      >>> import astropy.units as u
      >>> from astropy.table import Table, join_skycoord
      >>> from astropy import table

      >>> sc1 = SkyCoord([0, 1, 1.1, 2], [0, 0, 0, 0], unit='deg')
      >>> sc2 = SkyCoord([0.5, 1.05, 2.1], [0, 0, 0], unit='deg')

      >>> join_func = join_skycoord(0.2 * u.deg)
      >>> join_func(sc1, sc2)  # Associate each coordinate with unique source ID
      (array([3, 1, 1, 2]), array([4, 1, 2]))

      >>> t1 = Table([sc1], names=['sc'])
      >>> t2 = Table([sc2], names=['sc'])
      >>> t12 = table.join(t1, t2, join_funcs={'sc': join_skycoord(0.2 * u.deg)})
      >>> print(t12)  # Note new `sc_id` column with the IDs from join_func()
      sc_id   sc_1    sc_2
            deg,deg deg,deg
      ----- ------- --------
          1 1.0,0.0 1.05,0.0
          1 1.1,0.0 1.05,0.0
          2 2.0,0.0  2.1,0.0

    """
    if isinstance(distance_func, str):
        import astropy.coordinates as coords

        try:
            distance_func = getattr(coords, distance_func)
        except AttributeError as err:
            raise ValueError(
                "distance_func must be a function in astropy.coordinates"
            ) from err
    else:
        from inspect import isfunction

        if not isfunction(distance_func):
            raise ValueError("distance_func must be a str or function")

    def join_func(sc1, sc2):
        idxs1, idxs2, d2d, d3d = distance_func(sc1, sc2, distance)


        ids1 = np.zeros(len(sc1), dtype=int)
        ids2 = np.zeros(len(sc2), dtype=int)

        id_ = 1
        for idx1, idx2 in zip(idxs1, idxs2):
            if ids1[idx1] > 0:
                ids2[idx2] = ids1[idx1]
            elif ids2[idx2] > 0:
                ids1[idx1] = ids2[idx2]
            else:
                ids1[idx1] = id_
                ids2[idx2] = id_
                id_ += 1

        for ids in (ids1, ids2):
            for idx in np.flatnonzero(ids == 0):
                ids[idx] = id_
                id_ += 1

        return ids1, ids2

    return join_func


def join_distance(distance, kdtree_args=None, query_args=None):
    """Helper function to join table columns using distance matching.

    This function is intended for use in ``table.join()`` to allow performing
    a table join where the key columns are matched by computing the distance
    between points and accepting values below ``distance``. This numerical
    "fuzzy" match can apply to 1-D or 2-D columns, where in the latter case
    the distance is a vector distance.

    The distance cross-matching is done using `scipy.spatial.cKDTree`. If
    necessary you can tweak the default behavior by providing ``dict`` values
    for the ``kdtree_args`` or ``query_args``.

    Parameters
    ----------
    distance : float or `~astropy.units.Quantity` ['length']
        Maximum distance between points to be considered a join match
    kdtree_args : dict, None
        Optional extra args for `~scipy.spatial.cKDTree`
    query_args : dict, None
        Optional extra args for `~scipy.spatial.cKDTree.query_ball_tree`

    Returns
    -------
    join_func : function
        Function that accepts (skycoord1, skycoord2) and returns the tuple
        (ids1, ids2) of pair-matched unique identifiers.

    Examples
    --------
      >>> from astropy.table import Table, join_distance
      >>> from astropy import table

      >>> c1 = [0, 1, 1.1, 2]
      >>> c2 = [0.5, 1.05, 2.1]

      >>> t1 = Table([c1], names=['col'])
      >>> t2 = Table([c2], names=['col'])
      >>> t12 = table.join(t1, t2, join_type='outer', join_funcs={'col': join_distance(0.2)})
      >>> print(t12)
      col_id col_1 col_2
      ------ ----- -----
           1   1.0  1.05
           1   1.1  1.05
           2   2.0   2.1
           3   0.0    --
           4    --   0.5

    """
    try:
        from scipy.spatial import cKDTree
    except ImportError as exc:
        raise ImportError("scipy is required to use join_distance()") from exc

    if kdtree_args is None:
        kdtree_args = {}
    if query_args is None:
        query_args = {}

    def join_func(col1, col2):
        if col1.ndim > 2 or col2.ndim > 2:
            raise ValueError("columns for isclose_join must be 1- or 2-dimensional")

        if isinstance(distance, Quantity):
            col1 = col1.to_value(distance.unit)
            col2 = col2.to_value(distance.unit)
            dist = distance.value
        else:
            col1 = np.asarray(col1)
            col2 = np.asarray(col2)
            dist = distance

        if col1.ndim == 1:
            col1.shape = col1.shape + (1,)
        if col2.ndim == 1:
            col2.shape = col2.shape + (1,)

        kd1 = cKDTree(col1, **kdtree_args)
        kd2 = cKDTree(col2, **kdtree_args)
        nears = kd1.query_ball_tree(kd2, r=dist, **query_args)



        ids1 = np.zeros(len(col1), dtype=int)
        ids2 = np.zeros(len(col2), dtype=int)

        id_ = 1
        for idx1, idxs2 in enumerate(nears):
            for idx2 in idxs2:
                if ids1[idx1] > 0:
                    ids2[idx2] = ids1[idx1]
                elif ids2[idx2] > 0:
                    ids1[idx1] = ids2[idx2]
                else:
                    ids1[idx1] = id_
                    ids2[idx2] = id_
                    id_ += 1

        for ids in (ids1, ids2):
            for idx in np.flatnonzero(ids == 0):
                ids[idx] = id_
                id_ += 1

        return ids1, ids2

    return join_func


def join(
    left,
    right,
    keys=None,
    join_type="inner",
    *,
    keys_left=None,
    keys_right=None,
    uniq_col_name="{col_name}_{table_name}",
    table_names=["1", "2"],
    metadata_conflicts="warn",
    join_funcs=None,
):
    if not isinstance(left, Table):
        left = Table(left)
    if not isinstance(right, Table):
        right = Table(right)

    col_name_map = OrderedDict()
    out = _join(
        left,
        right,
        keys,
        join_type,
        uniq_col_name,
        table_names,
        col_name_map,
        metadata_conflicts,
        join_funcs,
        keys_left=keys_left,
        keys_right=keys_right,
    )

    _merge_table_meta(out, [left, right], metadata_conflicts=metadata_conflicts)

    return out


def setdiff(table1, table2, keys=None):
    """
    Take a set difference of table rows.

    The row set difference will contain all rows in ``table1`` that are not
    present in ``table2``. If the keys parameter is not defined, all columns in
    ``table1`` will be included in the output table.

    Parameters
    ----------
    table1 : `~astropy.table.Table`
        ``table1`` is on the left side of the set difference.
    table2 : `~astropy.table.Table`
        ``table2`` is on the right side of the set difference.
    keys : str or list of str
        Name(s) of column(s) used to match rows of left and right tables.
        Default is to use all columns in ``table1``.

    Returns
    -------
    diff_table : `~astropy.table.Table`
        New table containing the set difference between tables. If the set
        difference is none, an empty table will be returned.

    Examples
    --------
    To get a set difference between two tables::

      >>> from astropy.table import setdiff, Table
      >>> t1 = Table({'a': [1, 4, 9], 'b': ['c', 'd', 'f']}, names=('a', 'b'))
      >>> t2 = Table({'a': [1, 5, 9], 'b': ['c', 'b', 'f']}, names=('a', 'b'))
      >>> print(t1)
       a   b
      --- ---
        1   c
        4   d
        9   f
      >>> print(t2)
       a   b
      --- ---
        1   c
        5   b
        9   f
      >>> print(setdiff(t1, t2))
       a   b
      --- ---
        4   d

      >>> print(setdiff(t2, t1))
       a   b
      --- ---
        5   b
    """
    if keys is None:
        keys = table1.colnames

    for tbl, tbl_str in ((table1, "table1"), (table2, "table2")):
        diff_keys = np.setdiff1d(keys, tbl.colnames)
        if len(diff_keys) != 0:
            raise ValueError(
                "The {} columns are missing from {}, cannot take "
                "a set difference.".format(diff_keys, tbl_str)
            )

    t1 = table1.copy(copy_data=False)
    t1.meta = {}
    t1.keep_columns(keys)
    t1["__index1__"] = np.arange(len(table1))

    t2 = table2.copy(copy_data=False)
    t2.meta = {}
    t2.keep_columns(keys)
    t2["__index2__"] = np.zeros(len(t2), dtype=np.uint8)

    t12 = _join(t1, t2, join_type="left", keys=keys, metadata_conflicts="silent")

    if hasattr(t12["__index2__"], "mask"):
        diff = t12["__index2__"].mask
        idx = t12["__index1__"][diff]
        t12_diff = table1[idx]
    else:
        t12_diff = table1[[]]

    return t12_diff


def dstack(tables, join_type="outer", metadata_conflicts="warn"):
    """
    Stack columns within tables depth-wise.

    A ``join_type`` of 'exact' means that the tables must all have exactly
    the same column names (though the order can vary).  If ``join_type``
    is 'inner' then the intersection of common columns will be the output.
    A value of 'outer' (default) means the output will have the union of
    all columns, with table values being masked where no common values are
    available.

    Parameters
    ----------
    tables : `~astropy.table.Table` or `~astropy.table.Row` or list thereof
        Table(s) to stack along depth-wise with the current table
        Table columns should have same shape and name for depth-wise stacking
    join_type : str
        Join type ('inner' | 'exact' | 'outer'), default is 'outer'
    metadata_conflicts : str
        How to proceed with metadata conflicts. This should be one of:
            * ``'silent'``: silently pick the last conflicting meta-data value
            * ``'warn'``: pick the last conflicting meta-data value, but emit a warning (default)
            * ``'error'``: raise an exception.

    Returns
    -------
    stacked_table : `~astropy.table.Table` object
        New table containing the stacked data from the input tables.

    Examples
    --------
    To stack two tables along rows do::

      >>> from astropy.table import dstack, Table
      >>> t1 = Table({'a': [1., 2.], 'b': [3., 4.]}, names=('a', 'b'))
      >>> t2 = Table({'a': [5., 6.], 'b': [7., 8.]}, names=('a', 'b'))
      >>> print(t1)
       a   b
      --- ---
      1.0 3.0
      2.0 4.0
      >>> print(t2)
       a   b
      --- ---
      5.0 7.0
      6.0 8.0
      >>> print(dstack([t1, t2]))
          a          b
      ---------- ----------
      1.0 .. 5.0 3.0 .. 7.0
      2.0 .. 6.0 4.0 .. 8.0
    """
    _check_join_type(join_type, "dstack")

    tables = _get_list_of_tables(tables)
    if len(tables) == 1:
        return tables[0]

    n_rows = {len(table) for table in tables}
    if len(n_rows) != 1:
        raise ValueError("Table lengths must all match for dstack")
    n_row = n_rows.pop()

    out = vstack(tables, join_type, metadata_conflicts)

    for name, col in out.columns.items():
        col = out[name]

        new_shape = (len(tables), n_row) + col.shape[1:]
        try:
            col.shape = (len(tables), n_row) + col.shape[1:]
        except AttributeError:
            col = col.reshape(new_shape)

        axes = np.arange(len(col.shape))
        axes[:2] = [1, 0]

        out.columns.__setitem__(name, col.transpose(axes), validated=True)

    return out


def vstack(tables, join_type="outer", metadata_conflicts="warn"):
    """
    Stack tables vertically (along rows).

    A ``join_type`` of 'exact' means that the tables must all have exactly
    the same column names (though the order can vary).  If ``join_type``
    is 'inner' then the intersection of common columns will be the output.
    A value of 'outer' (default) means the output will have the union of
    all columns, with table values being masked where no common values are
    available.

    Parameters
    ----------
    tables : `~astropy.table.Table` or `~astropy.table.Row` or list thereof
        Table(s) to stack along rows (vertically) with the current table
    join_type : str
        Join type ('inner' | 'exact' | 'outer'), default is 'outer'
    metadata_conflicts : str
        How to proceed with metadata conflicts. This should be one of:
            * ``'silent'``: silently pick the last conflicting meta-data value
            * ``'warn'``: pick the last conflicting meta-data value, but emit a warning (default)
            * ``'error'``: raise an exception.

    Returns
    -------
    stacked_table : `~astropy.table.Table` object
        New table containing the stacked data from the input tables.

    Examples
    --------
    To stack two tables along rows do::

      >>> from astropy.table import vstack, Table
      >>> t1 = Table({'a': [1, 2], 'b': [3, 4]}, names=('a', 'b'))
      >>> t2 = Table({'a': [5, 6], 'b': [7, 8]}, names=('a', 'b'))
      >>> print(t1)
       a   b
      --- ---
        1   3
        2   4
      >>> print(t2)
       a   b
      --- ---
        5   7
        6   8
      >>> print(vstack([t1, t2]))
       a   b
      --- ---
        1   3
        2   4
        5   7
        6   8
    """
    _check_join_type(join_type, "vstack")

    tables = _get_list_of_tables(tables)
    if len(tables) == 1:
        return tables[0]
    col_name_map = OrderedDict()

    out = _vstack(tables, join_type, col_name_map, metadata_conflicts)

    _merge_table_meta(out, tables, metadata_conflicts=metadata_conflicts)

    return out


def hstack(
    tables,
    join_type="outer",
    uniq_col_name="{col_name}_{table_name}",
    table_names=None,
    metadata_conflicts="warn",
):
    """
    Stack tables along columns (horizontally).

    A ``join_type`` of 'exact' means that the tables must all
    have exactly the same number of rows.  If ``join_type`` is 'inner' then
    the intersection of rows will be the output.  A value of 'outer' (default)
    means the output will have the union of all rows, with table values being
    masked where no common values are available.

    Parameters
    ----------
    tables : `~astropy.table.Table` or `~astropy.table.Row` or list thereof
        Tables to stack along columns (horizontally) with the current table
    join_type : str
        Join type ('inner' | 'exact' | 'outer'), default is 'outer'
    uniq_col_name : str or None
        String generate a unique output column name in case of a conflict.
        The default is '{col_name}_{table_name}'.
    table_names : list of str or None
        Two-element list of table names used when generating unique output
        column names.  The default is ['1', '2', ..].
    metadata_conflicts : str
        How to proceed with metadata conflicts. This should be one of:
            * ``'silent'``: silently pick the last conflicting meta-data value
            * ``'warn'``: pick the last conflicting meta-data value,
              but emit a warning (default)
            * ``'error'``: raise an exception.

    Returns
    -------
    stacked_table : `~astropy.table.Table` object
        New table containing the stacked data from the input tables.

    See Also
    --------
    Table.add_columns, Table.replace_column, Table.update

    Examples
    --------
    To stack two tables horizontally (along columns) do::

      >>> from astropy.table import Table, hstack
      >>> t1 = Table({'a': [1, 2], 'b': [3, 4]}, names=('a', 'b'))
      >>> t2 = Table({'c': [5, 6], 'd': [7, 8]}, names=('c', 'd'))
      >>> print(t1)
       a   b
      --- ---
        1   3
        2   4
      >>> print(t2)
       c   d
      --- ---
        5   7
        6   8
      >>> print(hstack([t1, t2]))
       a   b   c   d
      --- --- --- ---
        1   3   5   7
        2   4   6   8
    """
    _check_join_type(join_type, "hstack")

    tables = _get_list_of_tables(tables)
    if len(tables) == 1:
        return tables[0]
    col_name_map = OrderedDict()

    out = _hstack(tables, join_type, uniq_col_name, table_names, col_name_map)

    _merge_table_meta(out, tables, metadata_conflicts=metadata_conflicts)

    return out


def unique(input_table, keys=None, silent=False, keep="first"):
    """
    Returns the unique rows of a table.

    Parameters
    ----------
    input_table : table-like
    keys : str or list of str
        Name(s) of column(s) used to create unique rows.
        Default is to use all columns.
    keep : {'first', 'last', 'none'}
        Whether to keep the first or last row for each set of
        duplicates. If 'none', all rows that are duplicate are
        removed, leaving only rows that are already unique in
        the input.
        Default is 'first'.
    silent : bool
        If `True`, masked value column(s) are silently removed from
        ``keys``. If `False`, an exception is raised when ``keys``
        contains masked value column(s).
        Default is `False`.

    Returns
    -------
    unique_table : `~astropy.table.Table` object
        New table containing only the unique rows of ``input_table``.

    Examples
    --------
    >>> from astropy.table import unique, Table
    >>> import numpy as np
    >>> table = Table(data=[[1,2,3,2,3,3],
    ... [2,3,4,5,4,6],
    ... [3,4,5,6,7,8]],
    ... names=['col1', 'col2', 'col3'],
    ... dtype=[np.int32, np.int32, np.int32])
    >>> table
    <Table length=6>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3
        2     3     4
        3     4     5
        2     5     6
        3     4     7
        3     6     8
    >>> unique(table, keys='col1')
    <Table length=3>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3
        2     3     4
        3     4     5
    >>> unique(table, keys=['col1'], keep='last')
    <Table length=3>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3
        2     5     6
        3     6     8
    >>> unique(table, keys=['col1', 'col2'])
    <Table length=5>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3
        2     3     4
        2     5     6
        3     4     5
        3     6     8
    >>> unique(table, keys=['col1', 'col2'], keep='none')
    <Table length=4>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3
        2     3     4
        2     5     6
        3     6     8
    >>> unique(table, keys=['col1'], keep='none')
    <Table length=1>
     col1  col2  col3
    int32 int32 int32
    ----- ----- -----
        1     2     3

    """
    if keep not in ("first", "last", "none"):
        raise ValueError("'keep' should be one of 'first', 'last', 'none'")

    if isinstance(keys, str):
        keys = [keys]
    if keys is None:
        keys = input_table.colnames
    else:
        if len(set(keys)) != len(keys):
            raise ValueError("duplicate key names")

    for key in keys[:]:
        col = input_table[key]
        if hasattr(col, "mask") and np.any(col.mask):
            if not silent:
                raise ValueError(
                    "cannot use columns with masked values as keys; "
                    "remove column '{}' from keys and rerun "
                    "unique()".format(key)
                )
            del keys[keys.index(key)]
    if len(keys) == 0:
        raise ValueError(
            "no column remained in ``keys``; "
            "unique() cannot work with masked value "
            "key columns"
        )

    grouped_table = input_table.group_by(keys)
    indices = grouped_table.groups.indices
    if keep == "first":
        indices = indices[:-1]
    elif keep == "last":
        indices = indices[1:] - 1
    else:
        indices = indices[:-1][np.diff(indices) == 1]

    return grouped_table[indices]


def get_col_name_map(
    arrays, common_names, uniq_col_name="{col_name}_{table_name}", table_names=None
):
    col_name_map = collections.defaultdict(lambda: [None] * len(arrays))
    col_name_list = []

    if table_names is None:
        table_names = [str(ii + 1) for ii in range(len(arrays))]

    for idx, array in enumerate(arrays):
        table_name = table_names[idx]
        for name in array.colnames:
            out_name = name

            if name in common_names:
                if name not in col_name_list:
                    col_name_list.append(name)
            else:
                others = list(arrays)
                others.pop(idx)
                if any(name in other.colnames for other in others):
                    out_name = uniq_col_name.format(
                        table_name=table_name, col_name=name
                    )
                col_name_list.append(out_name)

            col_name_map[out_name][idx] = name

    col_name_count = Counter(col_name_list)
    repeated_names = [name for name, count in col_name_count.items() if count > 1]
    if repeated_names:
        raise TableMergeError(
            "Merging column names resulted in duplicates: {}.  "
            "Change uniq_col_name or table_names args to fix this.".format(
                repeated_names
            )
        )

    col_name_map = OrderedDict((name, col_name_map[name]) for name in col_name_list)

    return col_name_map


def get_descrs(arrays, col_name_map):
    out_descrs = []

    for out_name, in_names in col_name_map.items():
        in_cols = [arr[name] for arr, name in zip(arrays, in_names) if name is not None]

        names = [name for name in in_names if name is not None]

        try:
            dtype = common_dtype(in_cols)
        except TableMergeError as tme:
            raise TableMergeError(
                "The '{}' columns have incompatible types: {}".format(
                    names[0], tme._incompat_types
                )
            ) from tme

        uniq_shapes = {col.shape[1:] for col in in_cols}
        if len(uniq_shapes) != 1:
            raise TableMergeError(f"Key columns {names!r} have different shape")
        shape = uniq_shapes.pop()

        if out_name is not None:
            out_name = str(out_name)
        out_descrs.append((out_name, dtype, shape))

    return out_descrs


def common_dtype(cols):
    try:
        return metadata.common_dtype(cols)
    except metadata.MergeConflictError as err:
        tme = TableMergeError(f"Columns have incompatible types {err._incompat_types}")
        tme._incompat_types = err._incompat_types
        raise tme from err


def _get_join_sort_idxs(keys, left, right):

    ii = 0
    sort_keys_dtypes = []
    sort_keys = []
    sort_left = {}
    sort_right = {}

    for key in keys:
        left_sort_cols = left[key].info.get_sortable_arrays()
        right_sort_cols = right[key].info.get_sortable_arrays()

        if len(left_sort_cols) != len(right_sort_cols):
            raise RuntimeError("mismatch in sort cols lengths")

        for left_sort_col, right_sort_col in zip(left_sort_cols, right_sort_cols):
            shape = left_sort_col.shape[1:]
            if shape != right_sort_col.shape[1:]:
                raise RuntimeError("mismatch in shape of left vs. right sort array")

            if shape != ():
                raise ValueError(f"sort key column {key!r} must be 1-d")

            sort_key = str(ii)
            sort_keys.append(sort_key)
            sort_left[sort_key] = left_sort_col
            sort_right[sort_key] = right_sort_col

            dtype_str = common_dtype([left_sort_col, right_sort_col])
            sort_keys_dtypes.append((sort_key, dtype_str))
            ii += 1

    len_left = len(left)
    sortable_table = np.empty(len_left + len(right), dtype=sort_keys_dtypes)
    for key in sort_keys:
        sortable_table[key][:len_left] = sort_left[key]
        sortable_table[key][len_left:] = sort_right[key]

    idx_sort = sortable_table.argsort(order=sort_keys)
    sorted_table = sortable_table[idx_sort]

    diffs = np.concatenate(([True], sorted_table[1:] != sorted_table[:-1], [True]))
    idxs = np.flatnonzero(diffs)

    return idxs, idx_sort


def _apply_join_funcs(left, right, keys, join_funcs):
    left = left.copy(copy_data=False)
    right = right.copy(copy_data=False)
    for key, join_func in join_funcs.items():
        ids1, ids2 = join_func(left[key], right[key])
        id_key = key + "_id"
        while id_key in left.columns or id_key in right.columns:
            id_key = id_key[:-2] + "_id"

        keys = tuple(id_key if orig_key == key else orig_key for orig_key in keys)
        left.add_column(ids1, index=0, name=id_key)
        right.add_column(ids2, index=0, name=id_key)

    return left, right, keys


def _join(
    left,
    right,
    keys=None,
    join_type="inner",
    uniq_col_name="{col_name}_{table_name}",
    table_names=["1", "2"],
    col_name_map=None,
    metadata_conflicts="warn",
    join_funcs=None,
    keys_left=None,
    keys_right=None,
):
    _col_name_map = col_name_map

    cartesian_index_name = "__table_cartesian_join_temp_index__"

    if join_type not in ("inner", "outer", "left", "right", "cartesian"):
        raise ValueError(
            "The 'join_type' argument should be in 'inner', "
            "'outer', 'left', 'right', or 'cartesian' "
            "(got '{}' instead)".format(join_type)
        )

    if join_type == "cartesian":
        if keys:
            raise ValueError("cannot supply keys for a cartesian join")

        if join_funcs:
            raise ValueError("cannot supply join_funcs for a cartesian join")

        left = left.copy(copy_data=False)
        right = right.copy(copy_data=False)
        left[cartesian_index_name] = np.uint8(0)
        right[cartesian_index_name] = np.uint8(0)
        keys = (cartesian_index_name,)

    if keys_left is not None or keys_right is not None:
        left_orig = left
        right_orig = right
        left, right, keys = _join_keys_left_right(
            left, right, keys, keys_left, keys_right, join_funcs
        )

    if keys is None:
        keys = tuple(name for name in left.colnames if name in right.colnames)
        if len(keys) == 0:
            raise TableMergeError("No keys in common between left and right tables")
    elif isinstance(keys, str):
        keys = (keys,)

    for arr, arr_label in ((left, "Left"), (right, "Right")):
        for name in keys:
            if name not in arr.colnames:
                raise TableMergeError(
                    f"{arr_label} table does not have key column {name!r}"
                )
            if hasattr(arr[name], "mask") and np.any(arr[name].mask):
                raise TableMergeError(
                    f"{arr_label} key column {name!r} has missing values"
                )

    if join_funcs is not None:
        if not all(key in keys for key in join_funcs):
            raise ValueError(
                f"join_funcs keys {join_funcs.keys()} must be a "
                f"subset of join keys {keys}"
            )
        left, right, keys = _apply_join_funcs(left, right, keys, join_funcs)

    len_left, len_right = len(left), len(right)

    if len_left == 0 or len_right == 0:
        raise ValueError("input tables for join must both have at least one row")

    try:
        idxs, idx_sort = _get_join_sort_idxs(keys, left, right)
    except NotImplementedError:
        raise TypeError("one or more key columns are not sortable")

    if keys_left is not None or keys_right is not None:
        keys = []
        left = left_orig
        right = right_orig

    col_name_map = get_col_name_map([left, right], keys, uniq_col_name, table_names)
    out_descrs = get_descrs([left, right], col_name_map)

    int_join_type = {"inner": 0, "outer": 1, "left": 2, "right": 3, "cartesian": 1}[
        join_type
    ]
    masked, n_out, left_out, left_mask, right_out, right_mask = _np_utils.join_inner(
        idxs, idx_sort, len_left, int_join_type
    )

    out = _get_out_class([left, right])()

    for out_name, dtype, shape in out_descrs:
        if out_name == cartesian_index_name:
            continue

        left_name, right_name = col_name_map[out_name]
        if left_name and right_name:
            cols = [left[left_name], right[right_name]]

            col_cls = _get_out_class(cols)
            if not hasattr(col_cls.info, "new_like"):
                raise NotImplementedError(
                    f"join unavailable for mixin column type(s): {col_cls.__name__}"
                )

            out[out_name] = col_cls.info.new_like(
                cols, n_out, metadata_conflicts, out_name
            )
            out[out_name][:] = np.where(
                right_mask,
                left[left_name].take(left_out),
                right[right_name].take(right_out),
            )
            continue
        elif left_name:
            name, array, array_out, array_mask = left_name, left, left_out, left_mask
        elif right_name:
            name, array, array_out, array_mask = (
                right_name,
                right,
                right_out,
                right_mask,
            )
        else:
            raise TableMergeError('Unexpected column names (maybe one is ""?)')

        col = array[name][array_out]

        if masked and np.any(array_mask):
            if isinstance(col, Column) and not isinstance(col, MaskedColumn):
                col = out.MaskedColumn(col, copy=False)

            if isinstance(col, Quantity) and not isinstance(col, Masked):
                col = Masked(col, copy=False)

            array_mask.shape = (col.shape[0],) + (1,) * (len(col.shape) - 1)

            array_mask = np.broadcast_to(array_mask, col.shape)

            try:
                col[array_mask] = col.info.mask_val
            except Exception as err:
                raise NotImplementedError(
                    "join requires masking column '{}' but column"
                    " type {} does not support masking".format(
                        out_name, col.__class__.__name__
                    )
                ) from err

        out[out_name] = col

    if isinstance(_col_name_map, Mapping):
        _col_name_map.update(col_name_map)

    return out


def _join_keys_left_right(left, right, keys, keys_left, keys_right, join_funcs):

    def _keys_to_cols(keys, table, label):
        if isinstance(keys, str):
            keys = [keys]
        cols = []
        for key in keys:
            if isinstance(key, str):
                try:
                    cols.append(table[key])
                except KeyError:
                    raise ValueError(f"{label} table does not have key column {key!r}")
            else:
                if len(key) != len(table):
                    raise ValueError(
                        f"{label} table has different length from key {key}"
                    )
                cols.append(key)
        return cols

    if join_funcs is not None:
        raise ValueError("cannot supply join_funcs arg and keys_left / keys_right")

    if keys_left is None or keys_right is None:
        raise ValueError("keys_left and keys_right must both be provided")

    if keys is not None:
        raise ValueError(
            "keys arg must be None if keys_left and keys_right are supplied"
        )

    cols_left = _keys_to_cols(keys_left, left, "left")
    cols_right = _keys_to_cols(keys_right, right, "right")

    if len(cols_left) != len(cols_right):
        raise ValueError("keys_left and keys_right args must have same length")

    keys = [f"{ii}" for ii in range(len(cols_left))]

    left = left.__class__(cols_left, names=keys, copy=False)
    right = right.__class__(cols_right, names=keys, copy=False)

    return left, right, keys


def _check_join_type(join_type, func_name):
    if not isinstance(join_type, str):
        msg = "`join_type` arg must be a string"
        if isinstance(join_type, Table):
            msg += (
                ". Did you accidentally "
                f"call {func_name}(t1, t2, ..) instead of "
                f"{func_name}([t1, t2], ..)?"
            )
        raise TypeError(msg)

    if join_type not in ("inner", "exact", "outer"):
        raise ValueError("`join_type` arg must be one of 'inner', 'exact' or 'outer'")


def _vstack(arrays, join_type="outer", col_name_map=None, metadata_conflicts="warn"):
    _col_name_map = col_name_map

    if len(arrays) == 1:
        return arrays[0]

    names = set(itertools.chain(*[arr.colnames for arr in arrays]))
    col_name_map = get_col_name_map(arrays, names)

    if join_type == "exact":
        for names in col_name_map.values():
            if any(x is None for x in names):
                raise TableMergeError(
                    "Inconsistent columns in input arrays "
                    "(use 'inner' or 'outer' join_type to "
                    "allow non-matching columns)"
                )
        join_type = "outer"

    if join_type == "inner":
        col_name_map = OrderedDict(
            (name, in_names)
            for name, in_names in col_name_map.items()
            if all(x is not None for x in in_names)
        )
        if len(col_name_map) == 0:
            raise TableMergeError("Input arrays have no columns in common")

    lens = [len(arr) for arr in arrays]
    n_rows = sum(lens)
    out = _get_out_class(arrays)()

    for out_name, in_names in col_name_map.items():
        cols = [arr[name] for arr, name in zip(arrays, in_names) if name is not None]

        col_cls = _get_out_class(cols)
        if not hasattr(col_cls.info, "new_like"):
            raise NotImplementedError(
                f"vstack unavailable for mixin column type(s): {col_cls.__name__}"
            )
        try:
            col = col_cls.info.new_like(cols, n_rows, metadata_conflicts, out_name)
        except metadata.MergeConflictError as err:
            raise TableMergeError(
                "The '{}' columns have incompatible types: {}".format(
                    out_name, err._incompat_types
                )
            ) from err

        idx0 = 0
        for name, array in zip(in_names, arrays):
            idx1 = idx0 + len(array)
            if name in array.colnames:
                col[idx0:idx1] = array[name]
            else:
                if isinstance(col, Column) and not isinstance(col, MaskedColumn):
                    col = out.MaskedColumn(col, copy=False)

                if isinstance(col, Quantity) and not isinstance(col, Masked):
                    col = Masked(col, copy=False)

                try:
                    col[idx0:idx1] = col.info.mask_val
                except Exception as err:
                    raise NotImplementedError(
                        "vstack requires masking column '{}' but column"
                        " type {} does not support masking".format(
                            out_name, col.__class__.__name__
                        )
                    ) from err
            idx0 = idx1

        out[out_name] = col

    if isinstance(_col_name_map, Mapping):
        _col_name_map.update(col_name_map)

    return out


def _hstack(
    arrays,
    join_type="outer",
    uniq_col_name="{col_name}_{table_name}",
    table_names=None,
    col_name_map=None,
):
    _col_name_map = col_name_map

    if table_names is None:
        table_names = [f"{ii + 1}" for ii in range(len(arrays))]
    if len(arrays) != len(table_names):
        raise ValueError("Number of arrays must match number of table_names")

    if len(arrays) == 1:
        return arrays[0]

    col_name_map = get_col_name_map(arrays, [], uniq_col_name, table_names)

    arr_lens = [len(arr) for arr in arrays]
    if join_type == "exact":
        if len(set(arr_lens)) > 1:
            raise TableMergeError(
                "Inconsistent number of rows in input arrays "
                "(use 'inner' or 'outer' join_type to allow "
                "non-matching rows)"
            )
        join_type = "outer"

    if join_type == "inner":
        min_arr_len = min(arr_lens)
        if len(set(arr_lens)) > 1:
            arrays = [arr[:min_arr_len] for arr in arrays]
        arr_lens = [min_arr_len for arr in arrays]


    n_rows = max(arr_lens)
    out = _get_out_class(arrays)()

    for out_name, in_names in col_name_map.items():
        for name, array, arr_len in zip(in_names, arrays, arr_lens):
            if name is None:
                continue

            if n_rows > arr_len:
                indices = np.arange(n_rows)
                indices[arr_len:] = 0
                col = array[name][indices]

                if isinstance(col, Column) and not isinstance(col, MaskedColumn):
                    col = out.MaskedColumn(col, copy=False)

                if isinstance(col, Quantity) and not isinstance(col, Masked):
                    col = Masked(col, copy=False)

                try:
                    col[arr_len:] = col.info.mask_val
                except Exception as err:
                    raise NotImplementedError(
                        "hstack requires masking column '{}' but column"
                        " type {} does not support masking".format(
                            out_name, col.__class__.__name__
                        )
                    ) from err
            else:
                col = array[name][:n_rows]

            out[out_name] = col

    if isinstance(_col_name_map, Mapping):
        _col_name_map.update(col_name_map)

    return out
