---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Indexing for Table columns.

The Index class can use several implementations as its
engine. Any implementation should implement the following:

__init__(data, row_index) : initialize index based on key/row list pairs
add(key, row) -> None : add (key, row) to existing data
remove(key, data=None) -> boolean : remove data from self[key], or all of
                                    self[key] if data is None
shift_left(row) -> None : decrement row numbers after row
shift_right(row) -> None : increase row numbers >= row
find(key) -> list : list of rows corresponding to key
range(lower, upper, bounds) -> list : rows in self[k] where k is between
                               lower and upper (<= or < based on bounds)
sort() -> None : make row order align with key order
sorted_data() -> list of rows in sorted order (by key)
replace_rows(row_map) -> None : replace row numbers based on slice
items() -> list of tuples of the form (key, data)

Notes
-----
    When a Table is initialized from another Table, indices are
    (deep) copied and their columns are set to the columns of the new Table.

    Column creation:
    Column(c) -> deep copy of indices
    c[[1, 2]] -> deep copy and reordering of indices
    c[1:2] -> reference
    array.view(Column) -> no indices


## QueryError {doc}

    Indicates that a given index cannot handle the supplied query.
    

## Index {doc}

    The Index class makes it possible to maintain indices
    on columns of a Table, so that column values can be queried
    quickly and efficiently. Column values are stored in lexicographic
    sorted order, which allows for binary searching in O(log n).

    Parameters
    ----------
    columns : list or None
        List of columns on which to create an index. If None,
        create an empty index for purposes of deep copying.
    engine : type, instance, or None
        Indexing engine class to use (from among SortedArray, BST,
        and SCEngine) or actual engine instance.
        If the supplied argument is None (by default), use SortedArray.
    unique : bool (defaults to False)
        Whether the values of the index must be unique
    

## Index.__init__#import:astropy.time {lead}
Local imports to avoid import problems.

## Index.engine {lead}
create from data

## Index.__init__#assign:self.engine {lead}
by default, use SortedArray

## Index.__init__#if:columns is None {trail}
this creates a special exception for deep copying

## Index.__init__#if:columns is None/else/assign:new_columns {lead}
replace Time columns with approximate form and remainder

## Index.__init__#if:columns is None/else/assign:table {lead}
sort the table lexicographically and keep row numbers

## Index.__init__#if:columns is None/else/try/except:TypeError {trail}
arbitrary mixins might not work with lexsort

## Index.__len__ {doc}

        Number of rows in index.
        

## Index.replace_col {doc}

        Replace an indexed column with an updated reference.

        Parameters
        ----------
        prev_col : Column
            Column reference to replace
        new_col : Column
            New column reference
        

## Index.reload {doc}

        Recreate the index based on data in self.columns.
        

## Index.col_position {doc}

        Return the position of col_name in self.columns.

        Parameters
        ----------
        col_name : str
            Name of column to look up
        

## Index.insert_row {doc}

        Insert a new row from the given values.

        Parameters
        ----------
        pos : int
            Position at which to insert row
        vals : list or tuple
            List of values to insert into a new row
        columns : list
            Table column references
        

## Index.insert_row#for:i, col in enumerate(columns)/try/except:ValueError {trail}
not a member of index

## Index.insert_row#if:pos < num_rows/call:self.data.shift_right {lead}
shift all rows >= pos to the right

## Index.get_row_specifier {doc}

        Return an iterable corresponding to the
        input row specifier.

        Parameters
        ----------
        row_specifier : int, list, ndarray, or slice
        

## Index.get_row_specifier#if:isinstance(row_specifier, (int, np.integer))/return {lead}
single row

## Index.remove_rows {doc}

        Remove the given rows from the index.

        Parameters
        ----------
        row_specifier : int, list, ndarray, or slice
            Indicates which row(s) to remove
        

## Index.remove_rows#for:row in self.get_row_specifier(row_specifier) {lead}
To maintain the correct row order, we loop twice,
deleting rows first and then reordering the remaining rows

## Index.remove_rows#for:row in reversed(sorted(rows)) {lead}
second pass - row order is reversed to maintain
correct row numbers

## Index.remove_row {doc}

        Remove the given row from the index.

        Parameters
        ----------
        row : int
            Position of row to remove
        reorder : bool
            Whether to reorder indices after removal
        

## Index.remove_row#if:not self.data.remove(tuple(col[row] for col in self.columns), row) {lead}
for removal, form a key consisting of column values in this row

## Index.remove_row#if:reorder {lead}
decrement the row number of all later rows

## Index.find {doc}

        Return the row values corresponding to key, in sorted order.

        Parameters
        ----------
        key : tuple
            Values to search for in each column
        

## Index.same_prefix {doc}

        Return rows whose keys contain the supplied key as a prefix.

        Parameters
        ----------
        key : tuple
            Prefix for which to search
        

## Index.same_prefix_range {doc}

        Return rows whose keys have a prefix in the given range.

        Parameters
        ----------
        lower : tuple
            Lower prefix bound
        upper : tuple
            Upper prefix bound
        bounds : tuple (x, y) of bools
            Indicates whether the search should be inclusive or
            exclusive with respect to the endpoints. The first
            argument x corresponds to an inclusive lower bound,
            and the second argument y to an inclusive upper bound.
        

## Index.same_prefix_range#assign:lower {lead}
[x, y] search corresponds to [(x, min), (y, max)]
(x, y) search corresponds to ((x, max), (x, min))

## Index.range {doc}

        Return rows within the given range.

        Parameters
        ----------
        lower : tuple
            Lower prefix bound
        upper : tuple
            Upper prefix bound
        bounds : tuple (x, y) of bools
            Indicates whether the search should be inclusive or
            exclusive with respect to the endpoints. The first
            argument x corresponds to an inclusive lower bound,
            and the second argument y to an inclusive upper bound.
        

## Index.replace {doc}

        Replace the value of a column at a given position.

        Parameters
        ----------
        row : int
            Row number to modify
        col_name : str
            Name of the Column to modify
        val : col.info.dtype
            Value to insert at specified row of col
        

## Index.replace_rows {doc}

        Modify rows in this index to agree with the specified
        slice. For example, given an index
        {'5': 1, '2': 0, '3': 2} on a column ['2', '5', '3'],
        an input col_slice of [2, 0] will result in the relabeling
        {'3': 0, '2': 1} on the sliced column ['3', '2'].

        Parameters
        ----------
        col_slice : list
            Indices to slice
        

## Index.sort {doc}

        Make row numbers follow the same sort order as the keys
        of the index.
        

## Index.sorted_data {doc}

        Returns a list of rows in sorted order based on keys;
        essentially acts as an argsort() on columns.
        

## Index.__getitem__ {doc}

        Returns a sliced version of this index.

        Parameters
        ----------
        item : slice
            Input slice

        Returns
        -------
        SlicedIndex
            A sliced reference to this index.
        

## Index.__deepcopy__ {doc}

        Return a deep copy of this index.

        Notes
        -----
        The default deep copy must be overridden to perform
        a shallow copy of the index columns, avoiding infinite recursion.

        Parameters
        ----------
        memo : dict
        

## Index.__deepcopy__#assign:index {lead}
Bypass Index.__new__ to create an actual Index, not a SlicedIndex.

## Index.__deepcopy__#assign:index.columns {trail}
new list, same columns

## SlicedIndex {doc}

    This class provides a wrapper around an actual Index object
    to make index slicing function correctly. Since numpy expects
    array slices to provide an actual data view, a SlicedIndex should
    retrieve data directly from the original index and then adapt
    it to the sliced coordinate system as appropriate.

    Parameters
    ----------
    index : Index
        The original Index reference
    index_slice : tuple, slice
        The slice to which this SlicedIndex corresponds
    original : bool
        Whether this SlicedIndex represents the original index itself.
        For the most part this is similar to index[:] but certain
        copying operations are avoided, and the slice retains the
        length of the actual index despite modification.
    

## SlicedIndex.__init__#if:isinstance(index_slice, tuple)/elif:isinstance(index_slice, slice) {trail}
index_slice is an actual slice

## SlicedIndex.stop {doc}

        The stopping position of the slice, or the end of the
        index if this is an original slice.
        

## SlicedIndex.__getitem__ {doc}

        Returns another slice of this Index slice.

        Parameters
        ----------
        item : slice
            Index slice
        

## SlicedIndex.__getitem__#if:self.length <= 0/return {lead}
empty slice

## SlicedIndex.sliced_coords {doc}

        Convert the input rows to the sliced coordinate system.

        Parameters
        ----------
        rows : list
            Rows in the original coordinate system

        Returns
        -------
        sliced_rows : list
            Rows in the sliced coordinate system
        

## SlicedIndex.orig_coords {doc}

        Convert the input row from sliced coordinates back
        to original coordinates.

        Parameters
        ----------
        row : int
            Row in the sliced coordinate system

        Returns
        -------
        orig_row : int
            Row in the original coordinate system
        

## SlicedIndex.get_index_or_copy#if:not self.original/assign:self.index {lead}
replace self.index with a new object reference

## SlicedIndex.get_slice {doc}

        Return a newly created index from the given slice.

        Parameters
        ----------
        col_slice : Column object
            Already existing slice of a single column
        item : list or ndarray
            Slice for retrieval
        

## get_index {doc}

    Inputs a table and some subset of its columns as table_copy.
    List or tuple containing names of columns as names,and returns an index
    corresponding to this subset or list or None if no such index exists.

    Parameters
    ----------
    table : `Table`
        Input table
    table_copy : `Table`, optional
        Subset of the columns in the ``table`` argument
    names : list, tuple, optional
        Subset of column names in the ``table`` argument

    Returns
    -------
    Index of columns or None

    

## get_index_by_names {doc}

    Returns an index in ``table`` corresponding to the ``names`` columns or None
    if no such index exists.

    Parameters
    ----------
    table : `Table`
        Input table
    nmaes : tuple, list
        Column names
    

## _IndexModeContext {doc}

    A context manager that allows for special indexing modes, which
    are intended to improve performance. Currently the allowed modes
    are "freeze", in which indices are not modified upon column modification,
    "copy_on_getitem", in which indices are copied upon column slicing,
    and "discard_on_copy", in which indices are discarded upon table
    copying/slicing.
    

## _IndexModeContext.__init__ {doc}

        Parameters
        ----------
        table : Table
            The table to which the mode should be applied
        mode : str
            Either 'freeze', 'copy_on_getitem', or 'discard_on_copy'.
            In 'discard_on_copy' mode,
            indices are not copied whenever columns or tables are copied.
            In 'freeze' mode, indices are not modified whenever columns are
            modified; at the exit of the context, indices refresh themselves
            based on column values. This mode is intended for scenarios in
            which one intends to make many additions or modifications on an
            indexed column.
            In 'copy_on_getitem' mode, indices are copied when taking column
            slices as well as table slices, so col[i0:i1] will preserve
            indices.
        

## _IndexModeContext._orig_classes {lead}
Used by copy_on_getitem

## _IndexModeContext._get_copy_on_getitem_shim {doc}

        This creates a subclass of the column's class which overrides that
        class's ``__getitem__``, such that when returning a slice of the
        column, the relevant indices are also copied over to the slice.

        Ideally, rather than shimming in a new ``__class__`` we would be able
        to just flip a flag that is checked by the base class's
        ``__getitem__``.  Unfortunately, since the flag needs to be a Python
        variable, this slows down ``__getitem__`` too much in the more common
        case where a copy of the indices is not needed.  See the docstring for
        ``astropy.table._column_mixins`` for more information on that.
        

## TableIndices {doc}

    A special list of table indices allowing
    for retrieval by column name(s).

    Parameters
    ----------
    lst : list
        List of indices
    

## TableIndices.__getitem__ {doc}

        Retrieve an item from the list of indices.

        Parameters
        ----------
        item : int, str, tuple, or list
            Position in list or name(s) of indexed column(s)
        

## TableIndices.__getitem__#if:isinstance(item, (list, tuple))/raise:IndexError {lead}
index search failed

## TableLoc {doc}

    A pseudo-list of Table rows allowing for retrieval
    of rows by indexed column values.

    Parameters
    ----------
    table : Table
        Indexed table to use
    

## TableLoc._get_rows {doc}

        Retrieve Table rows indexes by value slice.
        

## TableLoc._get_rows#if:isinstance(item, slice)/assign:start {lead}
None signifies no upper/lower bound

## TableLoc._get_rows#if:isinstance(item, slice)/else/if:not isinstance(item, (list, np.ndarray)) {trail}
single element

## TableLoc._get_rows#if:isinstance(item, slice)/else/assign:rows {lead}
item should be a list or ndarray of values

## TableLoc.__getitem__ {doc}

        Retrieve Table rows by value slice.

        Parameters
        ----------
        item : column element, list, ndarray, slice or tuple
            Can be a value of the table primary index, a list/ndarray
            of such values, or a value slice (both endpoints are included).
            If a tuple is provided, the first element must be
            an index to use instead of the primary key, and the
            second element must be as above.
        

## TableLoc.__getitem__#if:len(rows) == 0 {trail}
no matches found

## TableLoc.__getitem__#if:len(rows) == 0/elif:len(rows) == 1 {trail}
single row

## TableLoc.__setitem__ {doc}

        Assign Table row's by value slice.

        Parameters
        ----------
        key : column element, list, ndarray, slice or tuple
              Can be a value of the table primary index, a list/ndarray
              of such values, or a value slice (both endpoints are included).
              If a tuple is provided, the first element must be
              an index to use instead of the primary key, and the
              second element must be as above.

        value : New values of the row elements.
                Can be a list of tuples/lists to update the row.
        

## TableLoc.__setitem__#if:len(rows) == 0 {trail}
no matches found

## TableLoc.__setitem__#if:len(rows) == 0/elif:len(rows) == 1 {trail}
single row

## TableLoc.__setitem__#if:len(rows) == 0/else {trail}
multiple rows

## TableLocIndices.__getitem__ {doc}

        Retrieve Table row's indices by value slice.

        Parameters
        ----------
        item : column element, list, ndarray, slice or tuple
               Can be a value of the table primary index, a list/ndarray
               of such values, or a value slice (both endpoints are included).
               If a tuple is provided, the first element must be
               an index to use instead of the primary key, and the
               second element must be as above.
        

## TableLocIndices.__getitem__#if:len(rows) == 0 {trail}
no matches found

## TableLocIndices.__getitem__#if:len(rows) == 0/elif:len(rows) == 1 {trail}
single row

## TableILoc {doc}

    A variant of TableLoc allowing for row retrieval by
    indexed order rather than data values.

    Parameters
    ----------
    table : Table
        Indexed table to use
    

## TableILoc.__getitem__#if:len(table_slice) == 0 {trail}
no matches found
