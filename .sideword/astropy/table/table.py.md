---
style: numpy
---

## <module>#import:.index~1 {lead}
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
        

## TableColumns.keys {lead}
Define keys and values for Python 2 and 3 source compatibility

## TableColumns.isinstance {doc}

        Return a list of columns which are instances of the specified classes.

        Parameters
        ----------
        cls : class or tuple of classes
            Column class (including mixin) or tuple of Column classes.

        Returns
        -------
        col_list : list of Columns
            List of Column objects which are instances of given classes.
        

## TableColumns.not_isinstance {doc}

        Return a list of columns which are not instances of the specified classes.

        Parameters
        ----------
        cls : class or tuple of classes
            Column class (including mixin) or tuple of Column classes.

        Returns
        -------
        col_list : list of Columns
            List of Column objects which are not instances of given classes.
        

## Table {doc}
A class to represent tables of heterogeneous data.

    `Table` provides a class for heterogeneous tabular data, making use of a
    `numpy` structured array internally to store the data values.  A key
    enhancement provided by the `Table` class is the ability to easily modify
    the structure of the table by adding or removing columns, or adding new
    rows of data.  In addition table and column metadata are fully supported.

    `Table` differs from `~astropy.nddata.NDData` by the assumption that the
    input data consists of columns of homogeneous data, where each column
    has a unique identifier and may contain additional metadata such as the
    data unit, format, and description.

    Parameters
    ----------
    data : numpy ndarray, dict, list, Table, or table-like object, optional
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
    rows : numpy ndarray, list of lists, optional
        Row-oriented data for table instead of ``data`` argument.
    copy_indices : bool, optional
        Copy any indices in the input data. Default is True.
    **kwargs : dict, optional
        Additional keyword args when converting table-like object.
    

## Table.Row {lead}
Define class attributes for core container objects to allow for subclass
customization.

## Table.as_array {doc}

        Return a new copy of the table in the form of a structured np.ndarray or
        np.ma.MaskedArray object (as appropriate).

        Parameters
        ----------
        keep_byteorder : bool, optional
            By default the returned array has all columns in native byte
            order.  However, if this option is `True` this preserves the
            byte order of all columns (if any are non-native).

        Returns
        -------
        table_array : np.ndarray (unmasked) or np.ma.MaskedArray (masked)
            Copy of table as a numpy structured array
        

## Table.as_array#for:col in cols~2/assign:data[col.info.name] {lead}
When assigning from one array into a field of a structured array,
Numpy will automatically swap those columns to their destination
byte order where applicable

## Table.__init__#call:self._set_masked {lead}
Set up a placeholder empty table

## Table._copy_indices {trail}
copy indices from this Table by default

## Table._init_indices {trail}
whether to copy indices in init

## Table.__init__#if:not copy and dtype is not None {lead}
Must copy if dtype are changing

## Table.__init__#assign:is_list_of_dict {lead}
Row-oriented input, e.g. list of lists or list of tuples, list of
dict, Row instance.  Set data to something that the subsequent code
will parse correctly.

## Table.__init__#if:rows is not None/if:all(isinstance(row, dict) for row in rows)/assign:is_list_of_dict {trail}
Avoid doing the all(...) test twice.

## Table.__init__#assign:default_names {lead}
Infer the type of the input data and set up the initialization
function, number of columns, and potentially the default col names

## Table.__init__#if:hasattr(data, '__astropy_table__')/assign:data {lead}
Data object implements the __astropy_table__ interface method.
Calling that method returns an appropriate instance of
self.__class__ and respects the `copy` arg.  The returned
Table object should NOT then be copied (though the meta
will be deep-copied anyway).

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, np.ndarray)/if:data.dtype.names/assign:init_func {trail}
_struct

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, np.ndarray)/if:data.dtype.names/else/assign:init_func {trail}
_homog

## Table.__init__#if:isinstance(data, (list, tuple))/elif:isinstance(data, Table)/assign:self._init_indices {lead}
don't copy indices if the input Table is in non-copy mode

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/if:names is None/if:dtype is None/return {trail}
Empty table

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/if:names is None/try/assign:dtype~1 {lead}
No data nor names but dtype is available.  This must be
valid to initialize a structured array.

## Table.__init__#if:isinstance(data, (list, tuple))/elif:data is None/assign:init_func {lead}
names is guaranteed to be set at this point

## Table.__init__#if:names is None {lead}
Set up defaults if names and/or dtype are not specified.
A value of None means the actual value will be inferred
within the appropriate initialization routine, either from
existing specification or auto-generated.

## Table.__init__#assign:names {lead}
Numpy does not support bytes column names on Python 3, so fix them
up now.

## Table.__init__#call:init_func {lead}
Finally do the real initialization

## Table.__init__#if:type(self.masked) is not bool {lead}
Whatever happens above, the masked property should be set to a boolean

## Table.mask~1#if:self.masked {lead}
Dynamic view of available masks

## Table.mask~1#if:self.masked/assign:mask_table._setitem_inplace {lead}
Set hidden attribute to force inplace setitem so that code like
t.mask['a'] = [1, 0, 1] will correctly set the underlying mask.
See #5556 for discussion.

## Table._mask {doc}
This is needed so that comparison of a masked Table and a
        MaskedArray works.  The requirement comes from numpy.ma.core
        so don't remove this property.

## Table.filled {doc}
Return a copy of self, with masked values filled.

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
        filled_table : Table
            New table with masked values filled
        

## Table.indices {doc}

        Return the indices associated with columns of the table
        as a TableIndices object.
        

## Table.indices#for:column in self.columns.values()/for:index in column.info.indices/if:sum([index is x for x in lst]) == 0 {trail}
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
            Indexing engine class to use, from among SortedArray, BST,
            FastBST, and FastRBT. If the supplied argument is None (by
            default), use SortedArray.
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
        

## Table.__array__#return {lead}
This limitation is because of the following unexpected result that
should have made a table copy while changing the column names.

>>> d = astropy.table.Table([[1,2],[3,4]])
>>> np.array(d, dtype=[('a', 'i8'), ('b', 'i8')])
array([(0, 0), (0, 0)],
      dtype=[('a', '<i8'), ('b', '<i8')])

## Table._check_names_dtype {doc}
Make sure that names and dtype are both iterable and have
        the same length as data.
        

## Table._init_from_list {doc}
Initialize table from a list of columns.  A column can be a
        Column object, np.ndarray, mixin, or any other iterable object.
        

## Table._init_from_list#call:self._set_masked_from_cols {lead}
Set self.masked appropriately, then get class to create column instances.

## Table._init_from_list#for:col, name, def_name, dtype in zip(data, names, def_names, dtype)/if:isinstance(col, np.ndarray) and len(col.dtype) > 1 and not self._add_as_mixin_column(col) {lead}
Structured ndarray gets viewed as a mixin unless already a valid
mixin class

## Table._init_from_list#for:col, name, def_name, dtype in zip(data, names, def_names, dtype)/if:isinstance(col, (Column, MaskedColumn))/elif:self._add_as_mixin_column(col)/if:copy {lead}
Copy the mixin column attributes if they exist since the copy below
may not get this attribute.

## Table._init_from_ndarray {doc}
Initialize table from an ndarray structured array

## Table._init_from_ndarray#call:self._set_masked_from_cols {lead}
Set self.masked appropriately, then get class to create column instances.

## Table._init_from_dict {doc}
Initialize table from a dictionary of columns

## Table._init_from_dict#if:not copy {lead}
TODO: is this restriction still needed with no ndarray?

## Table._init_from_table {doc}
Initialize table from an existing Table object 

## Table._init_from_table#assign:table {trail}
data is really a Table, rename for clarity

## Table._convert_col_for_table {doc}

        Make sure that all Column objects have correct class for this type of
        Table.  For a base Table this most commonly means setting to
        MaskedColumn if the table is masked.  Table subclasses like QTable
        override this method.
        

## Table._convert_col_for_table#if:col.__class__ is not self.ColumnClass and isinstance(col, Column)/assign:col/arg:col {trail}
copy attributes and reference data

## Table._init_from_cols {doc}
Initialize table from a list of Column or mixin objects

## Table._init_from_cols#call:self._set_masked_from_cols {lead}
Set the table masking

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

## Table._make_table_from_cols {doc}

        Make ``table`` in-place so that it represents the given list of ``cols``.
        

## Table.has_mixin_columns {doc}

        True if table has any mixin columns (defined as columns that are not Column
        subclasses).
        

## Table._add_as_mixin_column {doc}

        Determine if ``col`` should be added to the table directly as
        a mixin column.
        

## Table._add_as_mixin_column#return {lead}
Is it a mixin but not not Quantity (which gets converted to Column with
unit set).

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

        Parameters
        ----------
        max_lines : int
            Maximum number of lines in table output.

        max_width : int or `None`
            Maximum character width of output.

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is True.

        align : str or list or tuple or `None`
            Left/right alignment of columns. Default is right (None) for all
            columns. Other allowed values are '>', '<', '^', and '0=' for
            right, left, centered, and 0-padded, respectively. A list of
            strings can be provided for alignment of tables with multiple
            columns.
        

## Table.show_in_notebook {doc}
Render the table in HTML and show it in the IPython notebook.

        Parameters
        ----------
        tableid : str or `None`
            An html ID tag for the table.  Default is ``table{id}-XXX``, where
            id is the unique integer id of the table object, id(self), and XXX
            is a random number to avoid conflicts when printing the same table
            multiple times.
        table_class : str or `None`
            A string with a list of HTML classes used to style the table.
            The special default string ('astropy-default') means that the string
            will be retrieved from the configuration item
            ``astropy.table.default_notebook_table_class``. Note that these
            table classes may make use of bootstrap, as this is loaded with the
            notebook.  See `this page <http://getbootstrap.com/css/#tables>`_
            for the list of classes.
        css : string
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
        tableid : str or `None`
            An html ID tag for the table.  Default is ``table{id}``, where id
            is the unique integer id of the table object, id(self).
        table_class : str or `None`
            A string with a list of HTML classes used to style the table.
            Default is "display compact", and other possible values can be
            found in https://www.datatables.net/manual/styling/classes
        css : string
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

        Parameters
        ----------
        max_lines : int or `None`
            Maximum number of rows to output

        max_width : int or `None`
            Maximum character width of output

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is True.

        html : bool
            Format the output as an HTML table. Default is False.

        tableid : str or `None`
            An ID tag for the table; only used if html is set.  Default is
            "table{id}", where id is the unique integer id of the table object,
            id(self)

        align : str or list or tuple or `None`
            Left/right alignment of columns. Default is right (None) for all
            columns. Other allowed values are '>', '<', '^', and '0=' for
            right, left, centered, and 0-padded, respectively. A list of
            strings can be provided for alignment of tables with multiple
            columns.

        tableclass : str or list of str or `None`
            CSS classes for the table; only used if html is set.  Default is
            None.

        Returns
        -------
        lines : list
            Formatted table as a list of strings.

        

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

        max_width : int or `None`
            Maximum character width of output

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit.  Default is to show a row
            for units only if one or more columns has a defined value
            for the unit.

        show_dtype : bool
            Include a header row for column dtypes. Default is True.
        

## Table.__getitem__#if:isinstance(item, str)/elif:(isinstance(item, np.ndarray) and item.size == 0) or (isinstance(item, (tuple, list)) and not item)/return {lead}
If item is an empty array/list/tuple then return the table with no rows

## Table.__getitem__#if:isinstance(item, str)/elif:isinstance(item, slice) or isinstance(item, np.ndarray) or isinstance(item, list) or isinstance(item, tuple) and all(isinstance(x, np.ndarray) for x in item)/return {lead}
here for the many ways to give a slice; a tuple of ndarray
is produced by np.where, as in t[np.where(t['a'] > 2)]
For all, a new table is constructed with slice of all columns

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames {lead}
If the item is a string then it must be the name of a column.
If that column doesn't already exist then create it now.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/if:not hasattr(value, 'dtype') and not self._add_as_mixin_column(value) {lead}
If value doesn't have a dtype and won't be added as a mixin then
convert to a numpy array.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/if:isinstance(value, np.ndarray) and len(value.dtype) > 1 and not self._add_as_mixin_column(value) {lead}
Structured ndarray gets viewed as a mixin (unless already a valid
mixin class).

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/assign:name {lead}
Make new column and assign the value.  If the table currently
has no rows (len=0) of the value is already a Column then
define new column directly from value.  In the latter case
this allows for propagation of Column metadata.  Otherwise
define a new column with the right length and shape and then
set it from value.  This allows for broadcasting, e.g. t['a']
= 1.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/if:isinstance(value, BaseColumn) or self._add_as_mixin_column(value) {lead}
If this is a column-like object that could be added directly to table

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/if:isinstance(value, BaseColumn) or self._add_as_mixin_column(value)/if:len(self) > 0 and (getattr(value, 'isscalar', False) or getattr(value, 'shape', None) == () or len(value) == 1) {lead}
If we're setting a new column to a scalar, broadcast it.
(things will fail in _init_from_cols if this doesn't work)

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/call:self.add_columns {lead}
Now add new column to the table

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/else/if:isinstance(item, str)/if:not getattr(self, '_setitem_inplace', False) and not conf.replace_inplace {lead}
Set an existing column by first trying to replace, and if
this fails do an in-place update.  See definition of mask
property for discussion of the _setitem_inplace attribute.

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/else/if:isinstance(item, str)/elif:isinstance(item, slice) or isinstance(item, np.ndarray) or isinstance(item, list) or (isinstance(item, tuple) and all(isinstance(x, np.ndarray) for x in item)) {lead}
output from np.where

## Table.__setitem__#if:isinstance(item, str) and item not in self.colnames/else/if:isinstance(item, str)/elif:isinstance(item, slice) or isinstance(item, np.ndarray) or isinstance(item, list) or (isinstance(item, tuple) and all(isinstance(x, np.ndarray) for x in item))/if:isinstance(value, Table)/else {trail}
Assume this is an iterable that will work

## Table.field {doc}
Return column[item] for recarray compatibility.

## Table._set_masked {doc}

        Set the table masked property.

        Parameters
        ----------
        masked : bool
            State of table masking (`True` or `False`)
        

## Table._set_masked#if:hasattr(self, '_masked')/if:self._masked is None and masked in [False, True] {lead}
The only allowed change is from None to False or True, or False to True

## Table._is_list_or_tuple_of_str {doc}
Check that ``names`` is a tuple or list of strings

## Table.add_columns#if:len(self.columns) == 0/assign:newcols {lead}
No existing table data, init from cols

## Table.add_columns#if:rename_duplicate/for:col in cols/while:col.info.name in existing_names/if:col.info.parent_table is not None {lead}
If the column belongs to another table then copy it
before renaming

## Table._replace_column_warnings {doc}

        Same as replace_column but issues warnings under various circumstances.
        

## Table._replace_column_warnings#call:self.replace_column {lead}
This may raise an exception (e.g. t['a'] = 1) in which case none of
the downstream code runs.

## Table._replace_column_warnings#if:'slice' in warns/try/if:isinstance(old_col.base, old_col.__class__) {lead}
Check for ndarray-subclass slice.  An unsliced instance
has an ndarray for the base while sliced has the same class
as parent.

## Table._replace_column_warnings#if:'refcount' in warns/assign:new_refcount {lead}
Did reference count change?

## Table._replace_column_warnings#if:'attributes' in warns/assign:changed_attrs {lead}
Any of the standard column attributes changed?

## Table._replace_column_warnings#if:'attributes' in warns/for:attr in DataInfo.attr_names {lead}
Check base DataInfo attributes that any column will have

## Table.remove_row#if:not isinstance(index, (int, np.integer)) {lead}
check the index against the types that work with np.delete

## Table.remove_rows#for:index in self.indices {lead}
Update indices

## Table.remove_rows#if:hasattr(self, '_groups') {lead}
Revert groups to default (ungrouped) state

## Table._convert_string_dtype {doc}

        Convert string-like columns to/from bytestring and unicode (internal only).

        Parameters
        ----------
        in_kind : str
            Input dtype.kind
        out_kind : str
            Output dtype.kind
        

## Table._convert_string_dtype#assign:cols {lead}
If there are no `in_kind` columns then do nothing

## Table.convert_bytestring_to_unicode {doc}

        Convert bytestring columns (dtype.kind='S') to unicode (dtype.kind='U') assuming
        ASCII encoding.

        Internally this changes string columns to represent each character
        in the string with a 4-byte UCS-4 equivalent, so it is inefficient
        for memory but allows scripts to manipulate string arrays with
        natural syntax.
        

## Table.convert_unicode_to_bytestring {doc}

        Convert ASCII-only unicode columns (dtype.kind='U') to bytestring (dtype.kind='S').

        When exporting a unicode string array to a file, it may be desirable
        to encode unicode columns as bytestrings.  This routine takes
        advantage of numpy automated conversion which works for strings that
        are pure ASCII.
        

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
        vals : tuple, list, dict or `None`
            Use the specified values in the new row
        mask : tuple, list, dict or `None`
            Use the specified mask values in the new row
        

## Table.insert_row._is_mapping {doc}
Minimal checker for mapping (dict-like) interface for obj

## Table.insert_row#if:mask is not None and not self.masked/call:self._set_masked {lead}
Possibly issue upgrade warning and update self.ColumnClass.  This
does not change the existing columns.

## Table.insert_row#if:_is_mapping(vals) or vals is None/if:mask is not None and not _is_mapping(mask) {lead}
From the vals and/or mask mappings create the corresponding lists
that have entries for each table column.

## Table.insert_row#if:_is_mapping(vals) or vals is None/if:mask is not None and set(vals.keys()) != set(mask.keys()) {lead}
Now check that the mask is specified for the same keys as the
values, otherwise things get really confusing.

## Table.insert_row#if:_is_mapping(vals) or vals is None/for:name in colnames/if:vals and name in vals/else/if:hasattr(col, 'dtype')/call:vals_list.append {lead}
Make a placeholder zero element of the right type which is masked.
This assumes the appropriate insert() method will broadcast a
numpy scalar to the right shape.

## Table.insert_row#if:_is_mapping(vals) or vals is None/for:name in colnames/if:vals and name in vals/else/if:hasattr(col, 'dtype')/call:mask_list.append {lead}
For masked table any unsupplied values are masked by default.

## Table.insert_row#try/for:name, col, val, mask_ in zip(colnames, self.columns.values(), vals, mask) {lead}
Insert val at index for each column

## Table.insert_row#try/for:name, col, val, mask_ in zip(colnames, self.columns.values(), vals, mask)/if:isinstance(col, Column) and not isinstance(col, self.ColumnClass) {lead}
If the new row caused a change in self.ColumnClass then
Column-based classes need to be converted first.  This is
typical for adding a row with mask values to an unmasked table.

## Table.insert_row#try/for:name, col, val, mask_ in zip(colnames, self.columns.values(), vals, mask)/if:self.masked {lead}
Set mask if needed

## Table.insert_row#try/for:table_index in self.indices {lead}
insert row in indices

## Table.insert_row#try/else/if:hasattr(self, '_groups') {lead}
Revert groups to default (ungrouped) state

## Table.argsort {doc}

        Return the indices which would sort the table according to one or
        more key columns.  This simply calls the `numpy.argsort` function on
        the table with the ``order`` parameter set to ``keys``.

        Parameters
        ----------
        keys : str or list of str
            The column name(s) to order the table by
        kind : {'quicksort', 'mergesort', 'heapsort'}, optional
            Sorting algorithm.

        Returns
        -------
        index_array : ndarray, int
            Array of indices that sorts the table by the specified key
            column(s).
        

## Table.argsort#if:keys is not None {lead}
use index sorted order if possible

## Table.sort#if:sort_index is not None~1/assign:prev_frozen {lead}
avoid inefficient relabelling of sorted index

## Table.sort#if:sort_index is not None~2/assign:sort_index._frozen {lead}
undo index freeze

## Table.sort#if:sort_index is not None~2/call:sort_index.sort {lead}
now relabel the sort index appropriately

## Table.read#if:cls is not out.__class__ {lead}
For some readers (e.g., ascii.ecsv), the returned `out` class is not
guaranteed to be the same as the desired output `cls`.  If so,
try coercing to desired class without copying (io.registry.read
would normally do a copy).  The normal case here is swapping
Table <=> QTable.

## Table.copy {doc}

        Return a copy of the table.

        Parameters
        ----------
        copy_data : bool
            If `True` (the default), copy the underlying data array.
            Otherwise, use the same data array. The ``meta`` is always
            deepcopied regardless of the value for ``copy_data``.
        

## Table.copy#if:hasattr(self, '_groups') {lead}
If the current table is grouped then do the same in the copy

## Table.__eq__#if:self.masked/if:isinstance(other, np.ma.MaskedArray)/else/assign:false_mask {lead}
If mask is True, then by definition the row doesn't match
because the other array is not masked.

## Table.__eq__#if:self.masked/else/if:isinstance(other, np.ma.MaskedArray)/assign:false_mask {lead}
If mask is True, then by definition the row doesn't match
because the other array is not masked.

## Table.group_by {doc}

        Group this table by the specified ``keys``

        This effectively splits the table into groups which correspond to
        unique values of the ``keys`` grouping object.  The output is a new
        `TableGroups` which contains a copy of this table but sorted by row
        according to ``keys``.

        The ``keys`` input to `group_by` can be specified in different ways:

          - String or list of strings corresponding to table column name(s)
          - Numpy array (homogeneous or structured) with same length as this table
          - `Table` with same length as this table

        Parameters
        ----------
        keys : str, list of str, numpy array, or `Table`
            Key grouping object

        Returns
        -------
        out : `Table`
            New table with groups set
        

## Table.to_pandas {doc}

        Return a :class:`pandas.DataFrame` instance

        Returns
        -------
        dataframe : :class:`pandas.DataFrame`
            A pandas :class:`pandas.DataFrame` instance

        Raises
        ------
        ImportError
            If pandas is not installed
        ValueError
            If the Table contains mixin or multi-dimensional columns
        

## Table.from_pandas {doc}

        Create a `Table` from a :class:`pandas.DataFrame` instance

        Parameters
        ----------
        dataframe : :class:`pandas.DataFrame`
            The pandas :class:`pandas.DataFrame` instance

        Returns
        -------
        table : `Table`
            A `Table` (or subclass) instance
        

## Table.from_pandas#for:name in dataframe.columns/if:data.dtype.kind == 'O'/assign:string_types {lead}
If all elements of an object array are string-like or np.nan
then coerce back to a native numpy str/unicode array.

## Table.from_pandas#for:name in dataframe.columns/if:data.dtype.kind == 'O'/if:all(isinstance(x, string_types) or x is nan for x in data)/assign:data[mask] {lead}
Force any missing (null) values to b''.  Numpy will
upcast to str/unicode as needed.

## Table.from_pandas#for:name in dataframe.columns/if:data.dtype.kind == 'O'/if:all(isinstance(x, string_types) or x is nan for x in data)/assign:data {lead}
When the numpy object array is represented as a list then
numpy initializes to the correct string or unicode type.

## QTable {doc}
A class to represent tables of heterogeneous data.

    `QTable` provides a class for heterogeneous tabular data which can be
    easily modified, for instance adding columns or new rows.

    The `QTable` class is identical to `Table` except that columns with an
    associated ``unit`` attribute are converted to `~astropy.units.Quantity`
    objects.

    Parameters
    ----------
    data : numpy ndarray, dict, list, Table, or table-like object, optional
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
    rows : numpy ndarray, list of lists, optional
        Row-oriented data for table instead of ``data`` argument.
    copy_indices : bool, optional
        Copy any indices in the input data. Default is True.
    **kwargs : dict, optional
        Additional keyword args when converting table-like object.

    

## QTable._add_as_mixin_column {doc}

        Determine if ``col`` should be added to the table directly as
        a mixin column.
        

## QTable._convert_col_for_table#if:isinstance(col, Column) and getattr(col, 'unit', None) is not None/assign:q_cls {lead}
We need to turn the column into a quantity, or a subclass
identified in the unit (such as u.mag()).

## NdarrayMixin {doc}

    Mixin column class to allow storage of arbitrary numpy
    ndarrays within a Table.  This is a subclass of numpy.ndarray
    and has the same initialization options as ndarray().
    

## NdarrayMixin.__array_finalize__#if:'info' in getattr(obj, '__dict__', ()) {lead}
Self was created from template (e.g. obj[slice] or (obj * 2))
or viewcast e.g. obj.view(Column).  In either case we want to
init Column attributes for self from obj if possible.

## NdarrayMixin.__reduce__#param:self {post}
patch to pickle Quantity objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html

## NdarrayMixin.__setstate__#param:self {post}
patch to unpickle NdarrayMixin objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html
