---
style: numpy
---

## <module>#import:itertools {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TableReplaceWarning {doc}

    Warning class for cases when a table column is replaced via the
    Table.__setitem__ syntax e.g. t['a'] = val.

    This does not inherit from AstropyWarning because we want to use
    stacklevel=3 to show the user where the issue occurred in their code.
    

## descr {doc}
Array-interface compliant full description of a column.

    This returns a 3-tuple (name, type, shape) that can always be
    used in a structured array dtype definition.
    

## has_info_class {doc}
Check if the object's info is an instance of cls.

## has_info_class#return {lead}
We check info on the class of the instance, since on the instance
itself accessing 'info' has side effects in that it sets
obj.__dict__['info'] if it does not exist already.

## _get_names_from_list_of_dict {doc}
Return list of column names if ``rows`` is a list of dict that
    defines table data.

    If rows is not a list of dict then return None.
    

## TableColumns {lead}
Note to future maintainers: when transitioning this to dict
be sure to change the OrderedDict ref(s) in Row and in __len__().

## TableColumns {doc}
OrderedDict subclass for a set of columns.

    This class enhances item access to provide convenient access to columns
    by name or index, including slice access.  It also handles renaming
    of columns.

    The initialization argument ``cols`` can be a list of ``Column`` objects
    or any structure that is valid for initializing a Python dict.  This
    includes a dict, list of (key, val) tuples or [key, val] lists, etc.

    Parameters
    ----------
    cols : dict, list, tuple; optional
        Column objects as data structure that can init dict (see above)
    

## TableColumns.__init__#if:isinstance(cols, (list, tuple))/assign:newcols {lead}
`cols` should be a list of two-tuples, but it is allowed to have
columns (BaseColumn or mixins) in the list.

## TableColumns.__getitem__ {doc}
Get items from a TableColumns object.

        ::

          tc = TableColumns(cols=[Column(name='a'), Column(name='b'), Column(name='c')])
          tc['a']  # Column('a')
          tc[1] # Column('b')
          tc['a', 'b'] # <TableColumns names=('a', 'b')>
          tc[1:3] # <TableColumns names=('b', 'c')>
        

## TableColumns.__setitem__ {doc}

        Set item in this dict instance, but do not allow directly replacing an
        existing column unless it is already validated (and thus is certain to
        not corrupt the table).

        NOTE: it is easily possible to corrupt a table by directly *adding* a new
        key to the TableColumns attribute of a Table, e.g.
        ``t.columns['jane'] = 'doe'``.

        

## TableColumns._rename_column#assign:parent_table {lead}
Rename column names in pprint include/exclude attributes as needed

## TableColumns.__delitem__#assign:parent_table {lead}
Remove column names from pprint include/exclude attributes as needed.
__delitem__ also gets called for pop() and popitem().

## TableColumns.__delitem__#if:parent_table is not None/call:parent_table.pprint_exclude_names._remove {lead}
_remove() method does not require that `name` is in the attribute

## TableColumns.isinstance {doc}

        Return a list of columns which are instances of the specified classes.

        Parameters
        ----------
        cls : class or tuple thereof
            Column class (including mixin) or tuple of Column classes.

        Returns
        -------
        col_list : list of `Column`
            List of Column objects which are instances of given classes.
        

## TableColumns.not_isinstance {doc}

        Return a list of columns which are not instances of the specified classes.

        Parameters
        ----------
        cls : class or tuple thereof
            Column class (including mixin) or tuple of Column classes.

        Returns
        -------
        col_list : list of `Column`
            List of Column objects which are not instances of given classes.
        

## PprintIncludeExclude {doc}
Maintain tuple that controls table column visibility for print output.

    This is a descriptor that inherits from MetaAttribute so that the attribute
    value is stored in the table meta['__attributes__'].

    This gets used for the ``pprint_include_names`` and ``pprint_exclude_names`` Table
    attributes.
    

## PprintIncludeExclude.__get__ {doc}
Get the attribute.

        This normally returns an instance of this class which is stored on the
        owner object.
        

## PprintIncludeExclude.__get__#if:instance is None {lead}
For getting from class not an instance

## PprintIncludeExclude.__get__#assign:value {lead}
If not already stored on `instance`, make a copy of the class
descriptor object and put it onto the instance.

## PprintIncludeExclude.__get__#assign:value._instance_ref {lead}
We set _instance_ref on every call, since if one makes copies of
instances, this attribute will be copied as well, which will lose the
reference.

## PprintIncludeExclude.__set__ {doc}
Set value of ``instance`` attribute to ``names``.

        Parameters
        ----------
        instance : object
            Instance that owns the attribute
        names : None, str, list, tuple
            Column name(s) to store, or None to clear
        

## PprintIncludeExclude.__set__#if:names is None/call:delattr {lead}
Remove attribute value from the meta['__attributes__'] dict.
Subsequent access will just return None.

## PprintIncludeExclude.__set__#if:names is None/else/return {lead}
This stores names into instance.meta['__attributes__'] as tuple

## PprintIncludeExclude.__call__ {doc}
Get the value of the attribute.

        Returns
        -------
        names : None, tuple
            Include/exclude names
        

## PprintIncludeExclude.__call__#assign:instance {lead}
Get the value from instance.meta['__attributes__']

## PprintIncludeExclude._add_remove_setup {doc}
Common setup for add and remove.

        - Coerce attribute value to a list
        - Coerce names into a list
        - Get the parent table instance
        

## PprintIncludeExclude._add_remove_setup#assign:instance {lead}
Get the value. This is the same as self() but we need `instance` here.

## PprintIncludeExclude.add {doc}
Add ``names`` to the include/exclude attribute.

        Parameters
        ----------
        names : str, list, tuple
            Column name(s) to add
        

## PprintIncludeExclude.remove {doc}
Remove ``names`` from the include/exclude attribute.

        Parameters
        ----------
        names : str, list, tuple
            Column name(s) to remove
        

## PprintIncludeExclude._remove {doc}
Remove ``names`` with optional checking if they exist.

## PprintIncludeExclude._remove#if:not raise_exc and "__attributes__" not in instance.meta {lead}
Return now if there are no attributes and thus no action to be taken.

## PprintIncludeExclude._remove#for:name in names {lead}
Remove one by one, optionally raising an exception if name is missing.

## PprintIncludeExclude._remove#for:name in names/if:name in value/call:value.remove/arg:name {trail}
Using the list.remove method

## PprintIncludeExclude._remove#assign:value {lead}
Change to either None or a tuple for storing back to attribute

## PprintIncludeExclude._rename {doc}
Rename ``name`` to ``new_name`` if ``name`` is in the list.

## PprintIncludeExclude.set {doc}
Set value of include/exclude attribute to ``names``.

        Parameters
        ----------
        names : None, str, list, tuple
            Column name(s) to store, or None to clear
        

## Table {doc}
A class to represent tables of heterogeneous data.

    `~astropy.table.Table` provides a class for heterogeneous tabular data.
    A key enhancement provided by the `~astropy.table.Table` class over
    e.g. a `numpy` structured array is the ability to easily modify the
    structure of the table by adding or removing columns, or adding new
    rows of data.  In addition table and column metadata are fully supported.

    `~astropy.table.Table` differs from `~astropy.nddata.NDData` by the
    assumption that the input data consists of columns of homogeneous data,
    where each column has a unique identifier and may contain additional
    metadata such as the data unit, format, and description.

    See also: https://docs.astropy.org/en/stable/table/

    Parameters
    ----------
    data : numpy ndarray, dict, list, table-like object, optional
        Data to initialize table.
    masked : bool, optional
        Specify whether the table is masked.
    names : list, optional
        Specify column names.
    dtype : list, optional
        Specify column data types.
    meta : dict, optional
        Metadata associated with the table.
    copy : bool, optional
        Copy the input data. If the input is a Table the ``meta`` is always
        copied regardless of the ``copy`` parameter.
        Default is True.
    rows : numpy ndarray, list of list, optional
        Row-oriented data for table instead of ``data`` argument.
    copy_indices : bool, optional
        Copy any indices in the input data. Default is True.
    units : list, dict, optional
        List or dict of units to apply to columns.
    descriptions : list, dict, optional
        List or dict of descriptions to apply to columns.
    **kwargs : dict, optional
        Additional keyword args when converting table-like object.
    

## Table.Row {lead}
Define class attributes for core container objects to allow for subclass
customization.

## Table.read {lead}
Unified I/O read and write methods from .connect

## Table.as_array {doc}

        Return a new copy of the table in the form of a structured np.ndarray or
        np.ma.MaskedArray object (as appropriate).

        Parameters
        ----------
        keep_byteorder : bool, optional
            By default the returned array has all columns in native byte
            order.  However, if this option is `True` this preserves the
            byte order of all columns (if any are non-native).

        names : list, optional:
            List of column names to include for returned structured array.
            Default is to include all table columns.

        Returns
        -------
        table_array : array or `~numpy.ma.MaskedArray`
            Copy of table as a numpy structured array.
            ndarray for unmasked or `~numpy.ma.MaskedArray` for masked.
        

## Table.as_array#for:col in cols~2/assign:data[col.info.name] {lead}
When assigning from one array into a field of a structured array,
Numpy will automatically swap those columns to their destination
byte order where applicable

## Table.as_array#for:col in cols~2/if:masked and has_info_class(col, MixinInfo) and hasattr(col, "mask") {lead}
For masked out, masked mixin columns need to set output mask attribute.

## Table.__init__#call:self._set_masked {lead}
Set up a placeholder empty table

## Table._copy_indices {trail}
copy indices from this Table by default

## Table._init_indices {trail}
whether to copy indices in init

## Table.__init__#if:not copy and dtype is not None {lead}
Must copy if dtype are changing

## Table.__init__#assign:names_from_list_of_dict {lead}
Specifies list of names found for the case of initializing table with
a list of dict. If data are not list of dict then this is None.

## Table.__init__#if:rows is not None {lead}
Row-oriented input, e.g. list of lists or list of tuples, list of
dict, Row instance.  Set data to something that the subsequent code
will parse correctly.

## Table.__init__#if:rows is not None/if:isinstance(rows, types.GeneratorType)/assign:rows {lead}
Without this then the all(..) test below uses up the generator

## Table.__init__#if:rows is not None/assign:names_from_list_of_dict {lead}
Get column names if `rows` is a list of dict, otherwise this is None

## Table.__init__#assign:default_names {lead}
Infer the type of the input data and set up the initialization
function, number of columns, and potentially the default col names

## Table.__init__#assign:meta_table_attrs {lead}
Handle custom (subclass) table attributes that are stored in meta.
These are defined as class attributes using the TableAttribute
descriptor.  Any such attributes get removed from kwargs here and
stored for use after the table is otherwise initialized. Any values
provided via kwargs will have precedence over existing values from
meta (e.g. from data as a Table or meta via kwargs).

## Table.__init__#if:hasattr(data, "__astropy_table__")/assign:data {lead}
Data object implements the __astropy_table__ interface method.
Calling that method returns an appropriate instance of
self.__class__ and respects the `copy` arg.  The returned
Table object should NOT then be copied.

## Table.__init__#if:isinstance(data, (list, tuple))/assign:names_from_list_of_dict {lead}
Get column names from `data` if it is a list of dict, otherwise this is None.
This might be previously defined if `rows` was supplied as an init arg.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, np.ndarray)/if:data.dtype.names/assign:init_func {trail}
_struct

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, np.ndarray)/if:data.dtype.names/else/assign:init_func {trail}
_homog

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, Table)/if:meta is None and data.meta {lead}
If user-input meta is None then use data.meta (if non-trivial)

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, Table)/if:meta is None and data.meta/assign:meta {lead}
At this point do NOT deepcopy data.meta as this will happen after
table init_func() is called.  But for table input the table meta
gets a key copy here if copy=False because later a direct object ref
is used.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, Table)/assign:self.primary_key {lead}
Handle indices on input table. Copy primary key and don't copy indices
if the input Table is in non-copy mode.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, Table)/assign:default_names {lead}
Extract default names, n_cols, and then overwrite ``data`` to be the
table columns so we can use _init_from_list.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/if:names is None/if:dtype is None/assign:names {lead}
Table was initialized as `t = Table()`. Set up for empty
table with names=[], data=[], and n_cols=0.
self._init_from_list() will simply return, giving the
expected empty table.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/if:names is None/if:dtype is None/else/try/assign:dtype~1 {lead}
No data nor names but dtype is available.  This must be
valid to initialize a structured array.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/assign:init_func {lead}
names is guaranteed to be set at this point

## Table.__init__#if:dtype is None {lead}
Set up defaults if names and/or dtype are not specified.
A value of None means the actual value will be inferred
within the appropriate initialization routine, either from
existing specification or auto-generated.

## Table.__init__#if:dtype is None/elif:isinstance(dtype, np.dtype)/assign:dtype {lead}
Convert a numpy dtype input to a list of dtypes for later use.

## Table.__init__#call:init_func {lead}
Finally do the real initialization

## Table.__init__#if:meta is not None {lead}
Set table meta.  If copy=True then deepcopy meta otherwise use the
user-supplied meta directly.

## Table.__init__#if:meta_table_attrs {lead}
Update meta with TableAttributes supplied as kwargs in Table init.
This takes precedence over previously-defined meta.

## Table.__init__#if:self.masked not in (None, True, False) {lead}
Whatever happens above, the masked property should be set to a boolean

## Table._set_column_attribute {doc}
Set ``attr`` for columns to ``values``, which can be either a dict (keyed by column
        name) or a dict of name: value pairs.  This is used for handling the ``units`` and
        ``descriptions`` kwargs to ``__init__``.
        

## Table._set_column_attribute#if:isinstance(values, Row)/assign:values {lead}
For a Row object transform to an equivalent dict.

## Table._set_column_attribute#if:not isinstance(values, Mapping)/if:len(values) != len(self.columns) {lead}
If not a dict map, assume iterable and map to dict if the right length

## Table._set_column_attribute#for:name, value in values.items()/if:attr == "unit" and isinstance(value, str) {lead}
Special case: ignore unit if it is an empty or blank string

## Table._set_column_attribute#for:name, value in values.items()/if:value not in (np.ma.masked, None)/if:attr == "unit" and isinstance(col, Quantity)/assign:col {lead}
Update the Quantity unit in-place

## Table.mask~1#if:self.masked or self.has_masked_columns or self.has_masked_values {lead}
Dynamic view of available masks

## Table.mask~1#if:self.masked or self.has_masked_columns or self.has_masked_values/assign:mask_table._setitem_inplace {lead}
Set hidden attribute to force inplace setitem so that code like
t.mask['a'] = [1, 0, 1] will correctly set the underlying mask.
See #5556 for discussion.

## Table._mask {doc}
This is needed so that comparison of a masked Table and a
        MaskedArray works.  The requirement comes from numpy.ma.core
        so don't remove this property.
        

## Table.filled {doc}
Return copy of self, with masked values filled.

        If input ``fill_value`` supplied then that value is used for all
        masked entries in the table.  Otherwise the individual
        ``fill_value`` defined for each table column is used.

        Parameters
        ----------
        fill_value : str
            If supplied, this ``fill_value`` is used for all masked entries
            in the entire table.

        Returns
        -------
        filled_table : `~astropy.table.Table`
            New table with masked values filled
        

## Table.filled#if:self.masked or self.has_masked_columns or self.has_masked_values/assign:data {lead}
Get new columns with masked values filled, then create Table with those
new cols (copy=False) but deepcopy the meta.

## Table.filled#if:self.masked or self.has_masked_columns or self.has_masked_values/else/return {lead}
Return copy of the original object.

## Table.indices {doc}

        Return the indices associated with columns of the table
        as a TableIndices object.
        

## Table.indices#for:column in self.columns.values()/for:index in column.info.indices/if:sum(index is x for x in lst) == 0 {trail}
ensure uniqueness

## Table.loc {doc}

        Return a TableLoc object that can be used for retrieving
        rows by index in a given data range. Note that both loc
        and iloc work only with single-column indices.
        

## Table.loc_indices {doc}

        Return a TableLocIndices object that can be used for retrieving
        the row indices corresponding to given table index key value or values.
        

## Table.iloc {doc}

        Return a TableILoc object that can be used for retrieving
        indexed rows in the order they appear in the index.
        

## Table.add_index {doc}

        Insert a new index among one or more columns.
        If there are no indices, make this index the
        primary table index.

        Parameters
        ----------
        colnames : str or list
            List of column names (or a single column name) to index
        engine : type or None
            Indexing engine class to use, either `~astropy.table.SortedArray`,
            `~astropy.table.BST`, or `~astropy.table.SCEngine`. If the supplied
            argument is None (by default), use `~astropy.table.SortedArray`.
        unique : bool
            Whether the values of the index must be unique. Default is False.
        

## Table.add_index#for:col in columns~1 {lead}
make sure all columns support indexing

## Table.remove_indices {doc}

        Remove all indices involving the given column.
        If the primary index is removed, the new primary
        index will be the most recently added remaining
        index.

        Parameters
        ----------
        colname : str
            Name of column
        

## Table.index_mode {doc}

        Return a context manager for an indexing mode.

        Parameters
        ----------
        mode : str
            Either 'freeze', 'copy_on_getitem', or 'discard_on_copy'.
            In 'discard_on_copy' mode,
            indices are not copied whenever columns or tables are copied.
            In 'freeze' mode, indices are not modified whenever columns are
            modified; at the exit of the context, indices refresh themselves
            based on column values. This mode is intended for scenarios in
            which one intends to make many additions or modifications in an
            indexed column.
            In 'copy_on_getitem' mode, indices are copied when taking column
            slices as well as table slices, so col[i0:i1] will preserve
            indices.
        

## Table.__array__ {doc}
Support converting Table to np.array via np.array(table).

        Coercion to a different dtype via np.array(table, dtype) is not
        supported and will raise a ValueError.
        

## Table.__array__#assign:out {lead}
This limitation is because of the following unexpected result that
should have made a table copy while changing the column names.

>>> d = astropy.table.Table([[1,2],[3,4]])
>>> np.array(d, dtype=[('a', 'i8'), ('b', 'i8')])
array([(0, 0), (0, 0)],
      dtype=[('a', '<i8'), ('b', '<i8')])

## Table._check_names_dtype {doc}
Make sure that names and dtype are both iterable and have
        the same length as data.
        

## Table._init_from_list_of_dicts {doc}
Initialize table from a list of dictionaries representing rows.

## Table._init_from_list_of_dicts#assign:MISSING {lead}
Define placeholder for missing values as a unique object that cannot
every occur in user data.

## Table._init_from_list_of_dicts#assign:names_from_data {lead}
Gather column names that exist in the input `data`.

## Table._init_from_list_of_dicts#assign:cols {lead~1}
Note: if set(data[0].keys()) != names_from_data, this will give an
exception later, so NO need to catch here.

## Table._init_from_list_of_dicts#assign:cols {lead~2}
Convert list of dict into dict of list (cols), keep track of missing
indexes and put in MISSING placeholders in the `cols` lists.

## Table._init_from_list_of_dicts#if:missing_indexes~1 {lead}
Fill the missing entries with first values

## Table._init_from_list_of_dicts#if:all(name is None for name in names) {lead}
prepare initialization

## Table._init_from_list_of_dicts#if:missing_indexes~2 {lead}
Mask the missing values if necessary, converting columns to MaskedColumn
as needed.

## Table._init_from_list_of_dicts#if:missing_indexes~2/for:name, indexes in missing_indexes.items()/if:isinstance(col, Column) and not isinstance(col, MaskedColumn) {lead}
Ensure that any Column subclasses with MISSING values can support
setting masked values. As of astropy 4.0 the test condition below is
always True since _init_from_dict cannot result in mixin columns.

## Table._init_from_list_of_dicts#if:missing_indexes~2/for:name, indexes in missing_indexes.items()/assign:self[name][indexes] {lead}
Finally do the masking in a mixin-safe way.

## Table._init_from_list {doc}
Initialize table from a list of column data.  A column can be a
        Column object, np.ndarray, mixin, or any other iterable object.
        

## Table._init_from_list#if:n_cols == 0 {lead}
Special case of initializing an empty table like `t = Table()`. No
action required at this point.

## Table._convert_data_to_col {doc}

        Convert any allowed sequence data ``col`` to a column object that can be used
        directly in the self.columns dict.  This could be a Column, MaskedColumn,
        or mixin column.

        The final column name is determined by::

            name or data.info.name or def_name

        If ``data`` has no ``info`` then ``name = name or def_name``.

        The behavior of ``copy`` for Column objects is:
        - copy=True: new class instance with a copy of data and deep copy of meta
        - copy=False: new class instance with same data and a key-only copy of meta

        For mixin columns:
        - copy=True: new class instance with copy of data and deep copy of meta
        - copy=False: original instance (no copy at all)

        Parameters
        ----------
        data : object (column-like sequence)
            Input column data
        copy : bool
            Make a copy
        default_name : str
            Default name
        dtype : np.dtype or None
            Data dtype
        name : str or None
            Column name

        Returns
        -------
        col : Column, MaskedColumn, mixin-column type
            Object that can be used as a column in self
        

## Table._convert_data_to_col#try~1/except:Exception/assign:data0_is_mixin {lead}
Need broad exception, cannot predict what data[0] raises for arbitrary data

## Table._convert_data_to_col#if:(handler := get_mixin_handler(data)) is not None {lead}
If the data is not an instance of Column or a mixin class, we can
check the registry of mixin 'handlers' to see if the column can be
converted to a mixin class

## Table._convert_data_to_col#if:not name {lead}
Get the final column name using precedence.  Some objects may not
have an info attribute. Also avoid creating info as a side effect.

## Table._convert_data_to_col#if:isinstance(data, Column)/assign:col_cls {lead}
If self.ColumnClass is a subclass of col, then "upgrade" to ColumnClass,
otherwise just use the original class.  The most common case is a
table with masked=True and ColumnClass=MaskedColumn.  Then a Column
gets upgraded to MaskedColumn, but the converse (pre-4.0) behavior
of downgrading from MaskedColumn to Column (for non-masked table)
does not happen.

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:data_is_mixin/assign:col {lead}
Copy the mixin column attributes if they exist since the copy below
may not get this attribute. If not copying, take a slice
to ensure we get a new instance and we do not share metadata
like info.

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:data0_is_mixin/try {lead}
Handle case of a sequence of a mixin, e.g. [1*u.m, 2*u.m].

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:data0_is_mixin/try/except:Exception/assign:data {lead}
If that didn't work for some reason, just turn it into np.array of object

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:isinstance(data, (np.ma.MaskedArray, Masked))/assign:col_cls {lead}
Require that col_cls be a subclass of MaskedColumn, remembering
that ColumnClass could be a user-defined subclass (though more-likely
could be MaskedColumn).

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:data is None/assign:data {lead}
Special case for data passed as the None object (for broadcasting
to an object column). Need to turn data into numpy `None` scalar
object, otherwise `Column` interprets data=None as no data instead
of a object column of `None`.

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:not hasattr(data, "dtype")/assign:data {lead}
`data` is none of the above, convert to numpy array or MaskedArray
assuming only that it is a scalar or sequence or N-d nested
sequence. This function is relatively intricate and tries to
maintain performance for common cases while handling things like
list input with embedded np.ma.masked entries. If `data` is a
scalar then it gets returned unchanged so the original object gets
passed to `Column` later.

## Table._convert_data_to_col#if:isinstance(data, Column)/elif:not hasattr(data, "dtype")/assign:copy {trail}
Already made a copy above

## Table._convert_data_to_col#try~2/except:Exception/raise:ValueError {lead}
Broad exception class since we don't know what might go wrong

## Table._init_from_ndarray {doc}
Initialize table from an ndarray structured array.

## Table._init_from_dict {doc}
Initialize table from a dictionary of columns.

## Table._get_col_cls_for_table {doc}
Get the correct column class to use for upgrading any Column-like object.

        For a masked table, ensure any Column-like object is a subclass
        of the table MaskedColumn.

        For unmasked table, ensure any MaskedColumn-like object is a subclass
        of the table MaskedColumn.  If not a MaskedColumn, then ensure that any
        Column-like object is a subclass of the table Column.
        

## Table._convert_col_for_table {doc}

        Make sure that all Column objects have correct base class for this type of
        Table.  For a base Table this most commonly means setting to
        MaskedColumn if the table is masked.  Table subclasses like QTable
        override this method.
        

## Table._init_from_cols {doc}
Initialize table from a list of Column or mixin objects.

## Table._init_from_cols#assign:newcols {lead}
Make sure that all Column-based objects have correct class.  For
plain Table this is self.ColumnClass, but for instance QTable will
convert columns with units to a Quantity mixin.

## Table._init_from_cols#assign:index_dict {lead}
Deduplicate indices.  It may happen that after pickling or when
initing from an existing table that column indices which had been
references to a single index object got *copied* into an independent
object.  This results in duplicates which will cause downstream problems.

## Table._new_from_slice {doc}
Create a new table as a referenced slice from self.

## Table._new_from_slice#if:self.meta/assign:table.meta {trail}
Shallow copy for slice

## Table._new_from_slice#for:col in self.columns.values()/if:(col if isinstance(col, Column) else col.info).indices {lead}
Note in line below, use direct attribute access to col.indices for Column
instances instead of the generic col.info.indices.  This saves about 4 usec
per column.

## Table._new_from_slice#for:col in self.columns.values()/if:(col if isinstance(col, Column) else col.info).indices/assign:col.info._copy_indices~1 {lead}
TODO : as far as I can tell the only purpose of setting _copy_indices
here is to communicate that to the initial test in `slice_indices`.
Why isn't that just sent as an arg to the function?

## Table._new_from_slice#for:col in self.columns.values()/if:(col if isinstance(col, Column) else col.info).indices/assign:col.info._copy_indices~2 {lead}
Don't understand why this is forcing a value on the original column.
Normally col.info does not even have a _copy_indices attribute.  Tests
still pass if this line is deleted.  (Each col.info attribute access
is expensive).

## Table._make_table_from_cols {doc}

        Make ``table`` in-place so that it represents the given list of ``cols``.
        

## Table._make_table_from_cols#if:verify {lead}
Note: we do not test for len(names) == len(cols) if names is not None.  In that
case the function is being called by from "trusted" source (e.g. right above here)
that is assumed to provide valid inputs.  In that case verify=False.

## Table._set_col_parent_table_and_mask {doc}

        Set ``col.parent_table = self`` and force ``col`` to have ``mask``
        attribute if the table is masked and ``col.mask`` does not exist.
        

## Table._set_col_parent_table_and_mask#assign:col_info {lead}
For Column instances it is much faster to do direct attribute access
instead of going through .info

## Table._set_col_parent_table_and_mask#if:self.masked and not hasattr(col, "mask") {lead}
Legacy behavior for masked table

## Table._repr_html_#assign:out~2 {lead}
Wrap <table> in <div>. This follows the pattern in pandas and allows
table to be scrollable horizontally in VS Code notebook display.

## Table.has_mixin_columns {doc}

        True if table has any mixin columns (defined as columns that are not Column
        subclasses).
        

## Table.has_masked_columns {doc}
True if table has any ``MaskedColumn`` columns.

        This does not check for mixin columns that may have masked values, use the
        ``has_masked_values`` property in that case.

        

## Table.has_masked_values {doc}
True if column in the table has values which are masked.

        This may be relatively slow for large tables as it requires checking the mask
        values of each column.
        

## Table._is_mixin_for_table {doc}

        Determine if ``col`` should be added to the table directly as
        a mixin column.
        

## Table._is_mixin_for_table#return {lead}
Is it a mixin but not [Masked]Quantity (which gets converted to
[Masked]Column with unit set).

## Table.pprint {doc}
Print a formatted string representation of the table.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default is taken from the
        configuration item ``astropy.conf.max_lines``.  If a negative
        value of ``max_lines`` is supplied then there is no line limit
        applied.

        The same applies for max_width except the configuration item is
        ``astropy.conf.max_width``.

        

## Table.pprint_all {doc}
Print a formatted string representation of the entire table.

        This method is the same as `astropy.table.Table.pprint` except that
        the default ``max_lines`` and ``max_width`` are both -1 so that by
        default the entire table is printed instead of restricting to the size
        of the screen terminal.

        

## Table.show_in_notebook {doc}
Render the table in HTML and show it in the IPython notebook.

        Parameters
        ----------
        tableid : str or None
            An html ID tag for the table.  Default is ``table{id}-XXX``, where
            id is the unique integer id of the table object, id(self), and XXX
            is a random number to avoid conflicts when printing the same table
            multiple times.
        table_class : str or None
            A string with a list of HTML classes used to style the table.
            The special default string ('astropy-default') means that the string
            will be retrieved from the configuration item
            ``astropy.table.default_notebook_table_class``. Note that these
            table classes may make use of bootstrap, as this is loaded with the
            notebook.  See `this page <https://getbootstrap.com/css/#tables>`_
            for the list of classes.
        css : str
            A valid CSS string declaring the formatting for the table. Defaults
            to ``astropy.table.jsviewer.DEFAULT_CSS_NB``.
        display_length : int, optional
            Number or rows to show. Defaults to 50.
        show_row_index : str or False
            If this does not evaluate to False, a column with the given name
            will be added to the version of the table that gets displayed.
            This new column shows the index of the row in the table itself,
            even when the displayed table is re-sorted by another column. Note
            that if a column with this name already exists, this option will be
            ignored. Defaults to "idx".

        Notes
        -----
        Currently, unlike `show_in_browser` (with ``jsviewer=True``), this
        method needs to access online javascript code repositories.  This is due
        to modern browsers' limitations on accessing local files.  Hence, if you
        call this method while offline (and don't have a cached version of
        jquery and jquery.dataTables), you will not get the jsviewer features.
        

## Table.show_in_browser {doc}
Render the table in HTML and show it in a web browser.

        Parameters
        ----------
        max_lines : int
            Maximum number of rows to export to the table (set low by default
            to avoid memory issues, since the browser view requires duplicating
            the table in memory).  A negative value of ``max_lines`` indicates
            no row limit.
        jsviewer : bool
            If `True`, prepends some javascript headers so that the table is
            rendered as a `DataTables <https://datatables.net>`_ data table.
            This allows in-browser searching & sorting.
        browser : str
            Any legal browser name, e.g. ``'firefox'``, ``'chrome'``,
            ``'safari'`` (for mac, you may need to use ``'open -a
            "/Applications/Google Chrome.app" {}'`` for Chrome).  If
            ``'default'``, will use the system default browser.
        jskwargs : dict
            Passed to the `astropy.table.JSViewer` init. Defaults to
            ``{'use_local_files': True}`` which means that the JavaScript
            libraries will be served from local copies.
        tableid : str or None
            An html ID tag for the table.  Default is ``table{id}``, where id
            is the unique integer id of the table object, id(self).
        table_class : str or None
            A string with a list of HTML classes used to style the table.
            Default is "display compact", and other possible values can be
            found in https://www.datatables.net/manual/styling/classes
        css : str
            A valid CSS string declaring the formatting for the table. Defaults
            to ``astropy.table.jsviewer.DEFAULT_CSS``.
        show_row_index : str or False
            If this does not evaluate to False, a column with the given name
            will be added to the version of the table that gets displayed.
            This new column shows the index of the row in the table itself,
            even when the displayed table is re-sorted by another column. Note
            that if a column with this name already exists, this option will be
            ignored. Defaults to "idx".
        

## Table.show_in_browser#assign:tmpdir {lead}
We can't use NamedTemporaryFile here because it gets deleted as
soon as it gets garbage collected.

## Table.pformat {doc}
Return a list of lines for the formatted string representation of
        the table.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default is taken from the
        configuration item ``astropy.conf.max_lines``.  If a negative
        value of ``max_lines`` is supplied then there is no line limit
        applied.

        The same applies for ``max_width`` except the configuration item  is
        ``astropy.conf.max_width``.

        

## Table.pformat_all {doc}
Return a list of lines for the formatted string representation of
        the entire table.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default is taken from the
        configuration item ``astropy.conf.max_lines``.  If a negative
        value of ``max_lines`` is supplied then there is no line limit
        applied.

        The same applies for ``max_width`` except the configuration item  is
        ``astropy.conf.max_width``.

        

## Table.more {doc}
Interactively browse table with a paging interface.

        Supported keys::

          f, <space> : forward one page
          b : back one page
          r : refresh same page
          n : next row
          p : previous row
          < : go to beginning
          > : go to end
          q : quit browsing
          h : print this help

        Parameters
        ----------
        max_lines : int
            Maximum number of lines in table output

        max_width : int or None
            Maximum character width of output

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is False.
        

## Table.__getitem__#if:isinstance(item, str)/elif:self._is_list_or_tuple_of_str(item)/assign:out.meta {trail}
Shallow copy for meta

## Table.__getitem__#if:isinstance(item, str)/elif:(isinstance(item, np.ndarray) and item.size == 0) or ( isinstance(item, (tuple, list)) and not item )/return {lead}
If item is an empty array/list/tuple then return the table with no rows

## Table.__getitem__#if:isinstance(item, str)/elif:isinstance(item, (slice, np.ndarray, list)) or isinstance(item, tuple) and all(isinstance(x, np.ndarray) for x in item)/return {lead}
here for the many ways to give a slice; a tuple of ndarray
is produced by np.where, as in t[np.where(t['a'] > 2)]
For all, a new table is constructed with slice of all columns

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames {lead}
If the item is a string then it must be the name of a column.
If that column doesn't already exist then create it now.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/else/if:isinstance(item, str)/if:not getattr(self, "_setitem_inplace", False) and not conf.replace_inplace {lead}
Set an existing column by first trying to replace, and if
this fails do an in-place update.  See definition of mask
property for discussion of the _setitem_inplace attribute.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/else/if:isinstance(item, str)/elif:isinstance(item, (slice, np.ndarray, list)) or isinstance(item, tuple) and all(isinstance(x, np.ndarray) for x in item)/if:isinstance(value, Table)/else {trail}
Assume this is an iterable that will work

## Table.field {doc}
Return column[item] for recarray compatibility.

## Table._set_masked {doc}

        Set the table masked property.

        Parameters
        ----------
        masked : bool
            State of table masking (`True` or `False`)
        

## Table._is_list_or_tuple_of_str {doc}
Check that ``names`` is a tuple or list of strings.

## Table.__len__#try {lead}
For performance reasons (esp. in Row) cache the first column name
and use that subsequently for the table length.  If might not be
available yet or the column might be gone now, in which case
try again in the except block.

## Table._first_colname {lead}
Get the first column name

## Table.add_column#assign:col {lead}
Convert col data to acceptable object for insertion into self.columns.
Note that along with the lines above and below, this allows broadcasting
of scalars to the correct shape for adding to table.

## Table.add_column#if:col.shape == () and len(self) == 0 {lead}
Assigning a scalar column to an empty table should result in an
exception (see #3811).

## Table.add_column#if:col.shape == () and len(self) == 0/elif:(col.shape == () or col.shape[0] == 1) and len(self) > 0 {lead}
Make col data shape correct for scalars.  The second test is to allow
broadcasting an N-d element to a column, e.g. t['new'] = [[1, 2]].

## Table.add_column#if:col.shape == () and len(self) == 0/elif:(col.shape == () or col.shape[0] == 1) and len(self) > 0/assign:col {lead}
broadcast_to() results in a read-only array.  Apparently it only changes
the view to look like the broadcasted array.  So copy.

## Table.add_column#if:len(self.columns) > 0 and len(col) != len(self) {lead}
Ensure that new column is the right length

## Table.add_column#if:rename_duplicate/while:name in self.columns/assign:name {lead}
Iterate until a unique name is found

## Table.add_column#call:self._set_col_parent_table_and_mask {lead}
Set col parent_table weakref and ensure col has mask attribute if table.masked

## Table.add_column#assign:self.columns[name] {lead}
Add new column as last column

## Table.add_column#if:index is not None/assign:move_names {lead}
Move the other cols to the right of the new one

## Table._replace_column_warnings {doc}

        Same as replace_column but issues warnings under various circumstances.
        

## Table._replace_column_warnings#if:"refcount" in warns and name in self.colnames and hasattr(sys, "getrefcount") {lead}
sys.getrefcount is CPython specific and not on PyPy.

## Table._replace_column_warnings#call:self.replace_column {lead}
This may raise an exception (e.g. t['a'] = 1) in which case none of
the downstream code runs.

## Table._replace_column_warnings#if:"slice" in warns/try/if:isinstance(old_col.base, old_col.__class__) {lead}
Check for ndarray-subclass slice.  An unsliced instance
has an ndarray for the base while sliced has the same class
as parent.

## Table._replace_column_warnings#if:"refcount" in warns and hasattr(sys, "getrefcount") {lead}
sys.getrefcount is CPython specific and not on PyPy.

## Table._replace_column_warnings#if:"refcount" in warns and hasattr(sys, "getrefcount")/assign:new_refcount {lead}
Did reference count change?

## Table._replace_column_warnings#if:"attributes" in warns/assign:changed_attrs {lead}
Any of the standard column attributes changed?

## Table._replace_column_warnings#if:"attributes" in warns/for:attr in DataInfo.attr_names {lead}
Check base DataInfo attributes that any column will have

## Table.replace_column#if:len(self.columns) > 1 and len(col) != len(self[name]) {lead}
Ensure that new column is the right length, unless it is the only column
in which case re-sizing is allowed.

## Table.remove_row#if:not isinstance(index, (int, np.integer)) {lead}
check the index against the types that work with np.delete

## Table.remove_rows#for:index in self.indices {lead}
Update indices

## Table.remove_rows#if:hasattr(self, "_groups") {lead}
Revert groups to default (ungrouped) state

## Table._set_of_names_in_colnames {doc}
Return ``names`` as a set if valid, or raise a `KeyError`.

        ``names`` is valid if all elements in it are in ``self.colnames``.
        If ``names`` is a string then it is interpreted as a single column
        name.
        

## Table._convert_string_dtype {doc}

        Convert string-like columns to/from bytestring and unicode (internal only).

        Parameters
        ----------
        in_kind : str
            Input dtype.kind
        out_kind : str
            Output dtype.kind
        

## Table._convert_string_dtype#for:col in self.itercols()/if:col.dtype.kind == in_kind/try/assign:newcol {lead}
This requires ASCII and is faster by a factor of up to ~8, so
try that first.

## Table._convert_string_dtype#for:col in self.itercols()/if:col.dtype.kind == in_kind/try/except:(UnicodeEncodeError, UnicodeDecodeError)/for:attr in ( col.info.attr_names - col.info._attrs_no_copy - {"dtype"} {lead}
Quasi-manually copy info attributes.  Unfortunately
DataInfo.__set__ does not do the right thing in this case
so newcol.info = col.info does not get the old info attributes.

## Table.convert_bytestring_to_unicode {doc}

        Convert bytestring columns (dtype.kind='S') to unicode (dtype.kind='U')
        using UTF-8 encoding.

        Internally this changes string columns to represent each character
        in the string with a 4-byte UCS-4 equivalent, so it is inefficient
        for memory but allows scripts to manipulate string arrays with
        natural syntax.
        

## Table.convert_unicode_to_bytestring {doc}

        Convert unicode columns (dtype.kind='U') to bytestring (dtype.kind='S')
        using UTF-8 encoding.

        When exporting a unicode string array to a file, it may be desirable
        to encode unicode columns as bytestrings.
        

## Table._set_row#assign:orig_vals {lead}
Keep track of original values before setting each column so that
setting row can be transactional.

## Table._set_row#try~2/except:Exception/for:name, val in zip(colnames, orig_vals[:-1]) {lead}
If anything went wrong first revert the row update then raise

## Table.insert_row {doc}
Add a new row before the given ``index`` position in the table.

        The ``vals`` argument can be:

        sequence (e.g. tuple or list)
            Column values in the same order as table columns.
        mapping (e.g. dict)
            Keys corresponding to column names.  Missing values will be
            filled with np.zeros for the column dtype.
        `None`
            All values filled with np.zeros for the column dtype.

        The ``mask`` attribute should give (if desired) the mask for the
        values. The type of the mask should match that of the values, i.e. if
        ``vals`` is an iterable, then ``mask`` should also be an iterable
        with the same length, and if ``vals`` is a mapping, then ``mask``
        should be a dictionary.

        Parameters
        ----------
        vals : tuple, list, dict or None
            Use the specified values in the new row
        mask : tuple, list, dict or None
            Use the specified mask values in the new row
        

## Table.insert_row#if:isinstance(vals, Mapping) or vals is None/if:mask is not None and not isinstance(mask, Mapping) {lead}
From the vals and/or mask mappings create the corresponding lists
that have entries for each table column.

## Table.insert_row#if:isinstance(vals, Mapping) or vals is None/if:mask is not None and set(vals.keys()) != set(mask.keys()) {lead}
Now check that the mask is specified for the same keys as the
values, otherwise things get really confusing.

## Table.insert_row#if:isinstance(vals, Mapping) or vals is None/for:name in colnames/if:vals and name in vals/else/if:hasattr(col, "dtype")/call:vals_list.append {lead}
Make a placeholder zero element of the right type which is masked.
This assumes the appropriate insert() method will broadcast a
numpy scalar to the right shape.

## Table.insert_row#if:isinstance(vals, Mapping) or vals is None/for:name in colnames/if:vals and name in vals/else/if:hasattr(col, "dtype")/call:mask_list.append {lead}
For masked table any unsupplied values are masked by default.

## Table.insert_row#assign:columns {lead}
Insert val at index for each column

## Table.insert_row#for:name, col, val, mask_ in zip(colnames, self.columns.values(), vals, mask)/try/if:mask_ and isinstance(col, Column) and not isinstance(col, MaskedColumn) {lead}
If new val is masked and the existing column does not support masking
then upgrade the column to a mask-enabled type: either the table-level
default ColumnClass or else MaskedColumn.

## Table.insert_row#for:name, col, val, mask_ in zip(colnames, self.columns.values(), vals, mask)/try/if:mask_ {lead}
Set mask if needed and possible

## Table.insert_row#if:hasattr(self, "_groups") {lead}
Revert groups to default (ungrouped) state

## Table.argsort {doc}

        Return the indices which would sort the table according to one or
        more key columns.  This simply calls the `numpy.argsort` function on
        the table with the ``order`` parameter set to ``keys``.

        Parameters
        ----------
        keys : str or list of str
            The column name(s) to order the table by
        kind : {'quicksort', 'mergesort', 'heapsort', 'stable'}, optional
            Sorting algorithm used by ``numpy.argsort``.
        reverse : bool
            Sort in reverse order (default=False)

        Returns
        -------
        index_array : ndarray, int
            Array of indices that sorts the table by the specified key
            column(s).
        

## Table.argsort#if:keys is not None {lead}
use index sorted order if possible

## Table.argsort#if:keys/if:len(keys) > 1 {lead}
For multiple keys return a structured array which gets sorted,
while for a single key return a single ndarray.  Sorting a
one-column structured array is slower than ndarray (e.g. a
factor of ~6 for a 10 million long random array), and much slower
for in principle sortable columns like Time, which get stored as
object arrays.

## Table.argsort#if:keys/else/assign:data {lead}
No keys provided so sort on all columns.

## Table.argsort#assign:idx {lead}
np.argsort will look for a possible .argsort method (e.g., for Time),
and if that fails cast to an array and try sorting that way.

## Table.sort#with:self.index_mode("freeze")/for:name, col in self.columns.items()/assign:new_col {lead}
Make a new sorted column.  This requires that take() also copies
relevant info attributes for mixin columns.

## Table.sort#with:self.index_mode("freeze")/for:name, col in self.columns.items()/try {lead}
First statement in try: will succeed if the column supports an in-place
update, and matches the legacy behavior of astropy Table.  However,
some mixin classes may not support this, so in that case just drop
in the entire new column. See #9553 and #9536 for discussion.

## Table.sort#with:self.index_mode("freeze")/for:name, col in self.columns.items()/try/except:Exception/assign:self[col.info.name] {lead}
In-place update failed for some reason, exception class not
predictable for arbitrary mixin.

## Table.reverse#for:col in self.columns.values()/assign:new_col {lead}
First statement in try: will succeed if the column supports an in-place
update, and matches the legacy behavior of astropy Table.  However,
some mixin classes may not support this, so in that case just drop
in the entire new column. See #9836, #9553, and #9536 for discussion.

## Table.reverse#for:col in self.columns.values()/try/except:Exception/assign:self[col.info.name] {lead}
In-place update failed for some reason, exception class not
predictable for arbitrary mixin.

## Table.round#for:colname, decimal in zip(column_names, decimal_values)/if:np.issubdtype(col.info.dtype, np.number)/try/except:TypeError/assign:col[()] {lead}
Bug in numpy see https://github.com/numpy/numpy/issues/15438

## Table.copy {doc}

        Return a copy of the table.

        Parameters
        ----------
        copy_data : bool
            If `True` (the default), copy the underlying data array.
            Otherwise, use the same data array. The ``meta`` is always
            deepcopied regardless of the value for ``copy_data``.
        

## Table.copy#if:hasattr(self, "_groups") {lead}
If the current table is grouped then do the same in the copy

## Table._rows_equal#if:self.has_masked_columns/if:isinstance(other, np.ma.MaskedArray)/else/assign:false_mask {lead}
If mask is True, then by definition the row doesn't match
because the other array is not masked.

## Table._rows_equal#if:self.has_masked_columns/else/if:isinstance(other, np.ma.MaskedArray)/assign:false_mask {lead}
If mask is True, then by definition the row doesn't match
because the other array is not masked.

## Table.values_equal#if:isinstance(other, Table)/else/try/except:Exception/assign:names {lead}
Broadcast other into a dict, so e.g. other = 2 will turn into
other = {'a': 2, 'b': 2} and then equality does a
column-by-column broadcasting.

## Table.values_equal#if:set(self.colnames) != set(names) {lead}
Require column names match but do not require same column order

## Table.values_equal#for:name in names/try/call:np.broadcast/arg:self[name] {trail}
Check if broadcast-able

## Table.values_equal#for:name in names/try/with:warnings.catch_warnings(record=True) {lead}
Catch the numpy FutureWarning related to equality checking,
"elementwise comparison failed; returning scalar instead, but
 in the future will perform elementwise comparison".  Turn this
into an exception since the scalar answer is not what we want.

## Table.values_equal#for:name in names/if:not ( isinstance(eq, np.ndarray) and eq.dtype is np.dtype("bool") and len(eq) == len(self) ) {lead}
Be strict about the result from the comparison. E.g. SkyCoord __eq__ is just
broken and completely ignores that it should return an array.

## Table.group_by {doc}

        Group this table by the specified ``keys``.

        This effectively splits the table into groups which correspond to unique
        values of the ``keys`` grouping object.  The output is a new
        `~astropy.table.TableGroups` which contains a copy of this table but
        sorted by row according to ``keys``.

        The ``keys`` input to `group_by` can be specified in different ways:

          - String or list of strings corresponding to table column name(s)
          - Numpy array (homogeneous or structured) with same length as this table
          - `~astropy.table.Table` with same length as this table

        Parameters
        ----------
        keys : str, list of str, numpy array, or `~astropy.table.Table`
            Key grouping object

        Returns
        -------
        out : `~astropy.table.Table`
            New table with groups set
        

## Table.to_pandas#if:index is not False/if:index in (None, True)/if:self.primary_key and len(self.primary_key) == 1 {lead}
Default is to use the table primary key if available and a single column

## Table.to_pandas._encode_mixins {doc}
Encode a Table ``tbl`` that may have mixin columns to a Table with only
            astropy Columns + appropriate meta-data to allow subsequent decoding.
            

## Table.to_pandas._encode_mixins#assign:time_cols {lead}
Convert any Time or TimeDelta columns and pay attention to masking

## Table.to_pandas._encode_mixins#if:time_cols/assign:new_cols {lead}
Make a light copy of table and clear any indices

## Table.to_pandas._encode_mixins#if:time_cols/for:col in tbl.itercols()~2 {lead}
Certain subclasses (e.g. TimeSeries) may generate new indices on
table creation, so make sure there are no indices on the table.

## Table.to_pandas._encode_mixins#if:time_cols/for:col in time_cols/if:isinstance(col, TimeDelta)/assign:new_col {lead}
Convert to nanoseconds (matches astropy datetime64 support)

## Table.to_pandas._encode_mixins#assign:encode_tbl {lead}
Convert the table to one with no mixins, only Column objects.

## Table.to_pandas#for:name, column in tbl.columns.items()/if:isinstance(column, MaskedColumn) and np.any(column.mask)/if:column.dtype.kind in ["i", "u"]/if:use_nullable_int/assign:pd_dtype {lead}
Convert int64 to Int64, uint32 to UInt32, etc for nullable types

## Table.to_pandas#for:name, column in tbl.columns.items()/if:isinstance(column, MaskedColumn) and np.any(column.mask)/if:column.dtype.kind in ["i", "u"]/if:column.dtype.kind != out[name].dtype.kind {lead}
If pandas is older than 0.24 the type may have turned to float

## Table.to_pandas#if:index~1/for:v in out.values() {lead}
We add the table index to Series inputs (MaskedColumn with int values) to override
its default RangeIndex, see #11432

## Table.to_pandas#if:index~2/assign:df.index.name {lead}
Explicitly set the pandas DataFrame index to the original table
index name.

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:column.dtype.kind in ["u", "i"] and np.any(mask)/assign:np_dtype {lead}
Special-case support for pandas nullable int

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:data.dtype.kind == "O"/assign:string_types {lead}
If all elements of an object array are string-like or np.nan
then coerce back to a native numpy str/unicode array.

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:data.dtype.kind == "O"/if:all(isinstance(x, string_types) or x is nan for x in data)/assign:data[mask] {lead}
Force any missing (null) values to b''.  Numpy will
upcast to str/unicode as needed.

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:data.dtype.kind == "O"/if:all(isinstance(x, string_types) or x is nan for x in data)/assign:data {lead}
When the numpy object array is represented as a list then
numpy initializes to the correct string or unicode type.

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:data.dtype.kind == "M" {lead}
Numpy datetime64

## Table.from_pandas#for:name, column, data, mask, unit in zip(names, columns, datas, masks, units)/if:data.dtype.kind == "M"/elif:data.dtype.kind == "m" {lead}
Numpy timedelta64

## QTable {doc}
A class to represent tables of heterogeneous data.

    `~astropy.table.QTable` provides a class for heterogeneous tabular data
    which can be easily modified, for instance adding columns or new rows.

    The `~astropy.table.QTable` class is identical to `~astropy.table.Table`
    except that columns with an associated ``unit`` attribute are converted to
    `~astropy.units.Quantity` objects.

    For more information see:

    - https://docs.astropy.org/en/stable/table/
    - https://docs.astropy.org/en/stable/table/mixin_columns.html

    Parameters
    ----------
    data : numpy ndarray, dict, list, table-like object, optional
        Data to initialize table.
    masked : bool, optional
        Specify whether the table is masked.
    names : list, optional
        Specify column names.
    dtype : list, optional
        Specify column data types.
    meta : dict, optional
        Metadata associated with the table.
    copy : bool, optional
        Copy the input data. Default is True.
    rows : numpy ndarray, list of list, optional
        Row-oriented data for table instead of ``data`` argument.
    copy_indices : bool, optional
        Copy any indices in the input data. Default is True.
    **kwargs : dict, optional
        Additional keyword args when converting table-like object.

    

## QTable._is_mixin_for_table {doc}

        Determine if ``col`` should be added to the table directly as
        a mixin column.
        

## QTable._convert_col_for_table#if:isinstance(col, Column) and getattr(col, "unit", None) is not None/assign:q_cls {lead}
We need to turn the column into a quantity; use subok=True to allow
Quantity subclasses identified in the unit (such as u.mag()).
