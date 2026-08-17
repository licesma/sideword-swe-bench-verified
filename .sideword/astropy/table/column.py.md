---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:._column_mixins {lead}
These "shims" provide __getitem__ implementations for Column and MaskedColumn

## FORMATTER {lead}
Create a generic TableFormatter object for use by bare columns with no
parent table.

## StringTruncateWarning {doc}

    Warning class for when a string column is assigned a value
    that gets truncated because the base (numpy) string length
    is too short.

    This does not inherit from AstropyWarning because we want to use
    stacklevel=2 to show the user where the issue occurred in their code.
    

## <module>#call:warnings.simplefilter {lead}
Always emit this warning, not just the first instance

## _comparison_functions {lead}
list of one and two-dimensional comparison functions, which sometimes return
a Column class and sometimes a plain array. Used in __array_wrap__ to ensure
they only return plain (masked) arrays (see #1446 and #1685)

## col_copy {doc}

    Mixin-safe version of Column.copy() (with copy_data=True).

    Parameters
    ----------
    col : Column or mixin column
        Input column
    copy_indices : bool
        Copy the column ``indices`` attribute

    Returns
    -------
    col : Copy of input column
    

## col_copy#if:"info" in col.__dict__ {lead}
If the column has info defined, we copy it and adjust any indices
to point to the copied column.  By guarding with the if statement,
we avoid side effects (of creating the default info instance).

## FalseArray {doc}

    Boolean mask array that is always False.

    This is used to create a stub ``mask`` property which is a boolean array of
    ``False`` used by default for mixin columns and corresponding to the mixin
    column data shape.  The ``mask`` looks like a normal numpy array but an
    exception will be raised if ``True`` is assigned to any element.  The
    consequences of the limitation are most obvious in the high-level table
    operations.

    Parameters
    ----------
    shape : tuple
        Data shape
    

## _expand_string_array_for_values {doc}

    For string-dtype return a version of ``arr`` that is wide enough for ``values``.
    If ``arr`` is not string-dtype or does not need expansion then return ``arr``.

    Parameters
    ----------
    arr : np.ndarray
        Input array
    values : scalar or array-like
        Values for width comparison for string arrays

    Returns
    -------
    arr_expanded : np.ndarray

    

## _expand_string_array_for_values#if:arr.dtype.kind in ("U", "S") and values is not np.ma.masked/assign:values_str_len {lead}
Find the length of the longest string in the new values.

## _expand_string_array_for_values#if:arr.dtype.kind in ("U", "S") and values is not np.ma.masked/assign:arr_str_len {lead}
Determine character repeat count of arr.dtype.  Returns a positive
int or None (something like 'U0' is not possible in numpy).  If new values
are longer than current then make a new (wider) version of arr.

## _convert_sequence_data_to_array {doc}
Convert N-d sequence-like data to ndarray or MaskedArray.

    This is the core function for converting Python lists or list of lists to a
    numpy array. This handles embedded np.ma.masked constants in ``data`` along
    with the special case of an homogeneous list of MaskedArray elements.

    Considerations:

    - np.ma.array is about 50 times slower than np.array for list input. This
      function avoids using np.ma.array on list input.
    - np.array emits a UserWarning for embedded np.ma.masked, but only for int
      or float inputs. For those it converts to np.nan and forces float dtype.
      For other types np.array is inconsistent, for instance converting
      np.ma.masked to "0.0" for str types.
    - Searching in pure Python for np.ma.masked in ``data`` is comparable in
      speed to calling ``np.array(data)``.
    - This function may end up making two additional copies of input ``data``.

    Parameters
    ----------
    data : N-d sequence
        Input data, typically list or list of lists
    dtype : None or dtype-like
        Output datatype (None lets np.array choose)

    Returns
    -------
    np_data : np.ndarray or np.ma.MaskedArray

    

## _convert_sequence_data_to_array#assign:np_ma_masked {trail}
Avoid repeated lookups of this object

## _convert_sequence_data_to_array#if:hasattr(data, "__len__") and len(data) > 0 and all( isinstance(val, np.ma.MaskedArray) and val is not np_ma_masked for val in data ) {lead}
Special case of an homogeneous list of MaskedArray elements (see #8977).
np.ma.masked is an instance of MaskedArray, so exclude those values.

## _convert_sequence_data_to_array#with:warnings.catch_warnings(record=True) {lead}
First convert data to a plain ndarray. If there are instances of np.ma.masked
in the data this will issue a warning for int and float.

## _convert_sequence_data_to_array#with:warnings.catch_warnings(record=True)/call:warnings.filterwarnings~1 {lead}
Ensure this warning from numpy is always enabled and that it is not
converted to an error (which can happen during pytest).

## _convert_sequence_data_to_array#with:warnings.catch_warnings(record=True)/call:warnings.filterwarnings~2 {lead}
FutureWarning in numpy 1.21. See https://github.com/astropy/astropy/issues/11291
and https://github.com/numpy/numpy/issues/18425.

## _convert_sequence_data_to_array#with:warnings.catch_warnings(record=True)/try/except:np.ma.MaskError/assign:np_data {lead}
Catches case of dtype=int with masked values, instead let it
convert to float

## _convert_sequence_data_to_array#with:warnings.catch_warnings(record=True)/try/except:Exception/try {lead}
Conversion failed for some reason, e.g. [2, 1*u.m] gives TypeError in Quantity.
First try to interpret the data as Quantity. If that still fails then fall
through to object

## _convert_sequence_data_to_array#if:np_data.ndim == 0 or (np_data.ndim > 0 and len(np_data) == 0)/return {lead}
Implies input was a scalar or an empty list (e.g. initializing an
empty table with pre-declared names and dtypes but no data).  Here we
need to fall through to initializing with the original data=[].

## _convert_sequence_data_to_array#if:len(warns) == 0 and np_data.dtype.kind in ("i", "f") {lead}
If there were no warnings and the data are int or float, then we are done.
Other dtypes like string or complex can have masked values and the
np.array() conversion gives the wrong answer (e.g. converting np.ma.masked
to the string "0.0").

## _convert_sequence_data_to_array#assign:any_statement {lead~1}
Now we need to determine if there is an np.ma.masked anywhere in input data.

## _convert_sequence_data_to_array#assign:any_statement {lead~2}
Make a statement like below to look for np.ma.masked in a nested sequence.
Because np.array(data) succeeded we know that `data` has a regular N-d
structure. Find ma_masked:
  any(any(any(d2 is ma_masked for d2 in d1) for d1 in d0) for d0 in data)
Using this eval avoids creating a copy of `data` in the more-usual case of
no masked elements.

## _convert_sequence_data_to_array#if:has_masked {lead}
If there are any masks then explicitly change each one to a fill value and
set a mask boolean array. If not has_masked then we're done.

## _convert_sequence_data_to_array#if:has_masked/if:np_data.dtype.kind == "U" {lead}
Make type-appropriate fill value based on initial conversion.

## _convert_sequence_data_to_array#if:has_masked/if:np_data.dtype.kind == "U"/else/assign:fill {lead}
Zero works for every numeric type.

## _convert_sequence_data_to_array#if:has_masked/for:idxs in itertools.product(*ranges)/if:val is np_ma_masked/elif:isinstance(val, bool) and dtype is None/assign:dtype {lead}
If we see a bool and dtype not specified then assume bool for
the entire array. Not perfect but in most practical cases OK.
Unfortunately numpy types [False, 0] as int, not bool (and
[False, np.ma.masked] => array([0.0, np.nan])).

## _convert_sequence_data_to_array#if:has_masked/if:dtype is None {lead}
If no dtype is provided then need to convert back to list so np.array
does type autodetection.

## _convert_sequence_data_to_array#if:has_masked/assign:np_data {lead}
Use np.array first to convert `data` to ndarray (fast) and then make
masked array from an ndarray with mask (fast) instead of from `data`.

## _make_compare {doc}

    Make Column comparison methods which encode the ``other`` object to utf-8
    in the case of a bytestring dtype for Py3+.

    Parameters
    ----------
    oper : str
        Operator name
    

## _make_compare._compare#assign:op {trail}
copy enclosed ref to allow swap below

## _make_compare._compare#if:isinstance(other, Quantity) {lead}
If other is a Quantity, we should let it do the work, since
it can deal with our possible unit (which, for MaskedColumn,
would get dropped below, as '.data' is accessed in super()).

## _make_compare._compare#if:self.dtype.kind == "U" and isinstance(other, Column) and other.dtype.kind == "S" {lead}
If we are unicode and other is a column with bytes, defer to it for
doing the unicode sandwich.  This avoids problems like those
discussed in #6838 and #6899.

## _make_compare._compare#if:self.dtype.char == "S" {lead}
If we are bytes, encode other as needed.

## _make_compare._compare#assign:result {lead}
Now just let the regular ndarray.__eq__, etc., take over.

## _make_compare._compare#return {lead}
But we should not return Column instances for this case.

## ColumnInfo {doc}

    Container for meta information like name, description, format.

    This is required when the object is used as a mixin column within a table,
    but can be used as a general way to store meta information.
    

## ColumnInfo._represent_as_dict_primary_data {lead}
For structured columns, data is used to store a dict of columns.
Store entries in that dict as name.key instead of name.data.key.

## ColumnInfo._represent_as_dict#if:names is None {lead}
For a regular column, we are done, but for a structured
column, we use a SerializedColumns to store the pieces.

## ColumnInfo._represent_as_dict#assign:unit {lead}
If this column has a StructuredUnit, we split it and store
it on the corresponding part. Otherwise, we just store it
as an attribute below.  All other attributes we remove from
the parts, so that we do not store them multiple times.
(Note that attributes are not linked to the parent, so it
is safe to reset them.)
TODO: deal with (some of) this in Column.__getitem__?
Alternatively: should we store info on the first part?
TODO: special-case format somehow? Can we have good formats
for structured columns?

## ColumnInfo._represent_as_dict#if:isinstance(unit, StructuredUnit) and len(unit) == len(names)/assign:unit {trail}
No need to store as an attribute as well.

## ColumnInfo._represent_as_dict#assign:result["data"] {lead}
Create the attributes required to reconstruct the column.

## ColumnInfo._represent_as_dict#if:shape := self._parent.shape[1:] {lead}
Store the shape if needed. Just like scalar data, a structured data
column (e.g. with dtype `f8,i8`) can be multidimensional within each
row and have a shape, and that needs to be distinguished from the
case that each entry in the structure has the same shape (e.g.,
distinguist a column with dtype='f8,i8' and 2 elements per row from
one with dtype '2f8,2i8' and just one element per row).

## ColumnInfo._represent_as_dict#if:unit is not None and unit != "" {lead}
Also store the standard info attributes since these are
stored on the parent and can thus just be passed on as
arguments.  TODO: factor out with essentially the same
code in serialize._represent_mixin_as_column.

## ColumnInfo._construct_from_dict#assign:data {lead}
Reconstruct a structured Column, by first making an empty column
and then filling it with the structured data.

## ColumnInfo._construct_from_dict#assign:dtype {lead}
There are three elements in the shape of `part`:
(table length, shape of structured column, shape of part like '3f8')
The column `shape` only includes the second, so by adding one to its
length to include the table length, we pick off a possible last bit.

## ColumnInfo._construct_from_dict#assign:result {lead}
Construct the empty column from `map` (note: 'data' removed above).

## ColumnInfo._construct_from_dict#for:name in dtype.names {lead}
Fill it with the structured data.

## ColumnInfo.new_like {doc}

        Return a new Column instance which is consistent with the
        input ``cols`` and has ``length`` rows.

        This is intended for creating an empty column object whose elements can
        be set in-place for table operations like join or vstack.

        Parameters
        ----------
        cols : list
            List of input columns
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : Column (or subclass)
            New instance of this class consistent with ``cols``

        

## ColumnInfo.get_sortable_arrays {doc}

        Return a list of arrays which can be lexically sorted to represent
        the order of the parent column.

        For Column this is just the column itself.

        Returns
        -------
        arrays : list of ndarray
        

## BaseColumn.__new__#if:data is None/elif:isinstance(data, BaseColumn) and hasattr(data, "_name")/assign:self_data {lead}
When unpickling a MaskedColumn, ``data`` will be a bare
BaseColumn with none of the expected attributes.  In this case
do NOT execute this block which initializes from ``data``
attributes.

## BaseColumn.__new__#if:data is None/elif:isinstance(data, Quantity)/if:"info" in data.__dict__ {lead}
If 'info' has been defined, copy basic properties (if needed).

## BaseColumn.value {doc}

        An alias for the existing ``data`` attribute.
        

## BaseColumn.parent_table~1#if:getattr(self, "_parent_table", None) is None {lead}
Note: It seems there are some cases where _parent_table is not set,
such after restoring from a pickled Column.  Perhaps that should be
fixed, but this is also okay for now.

## BaseColumn.copy {doc}

        Return a copy of the current instance.

        If ``data`` is supplied then a view (reference) of ``data`` is used,
        and ``copy_data`` is ignored.

        Parameters
        ----------
        order : {'C', 'F', 'A', 'K'}, optional
            Controls the memory layout of the copy. 'C' means C-order,
            'F' means F-order, 'A' means 'F' if ``a`` is Fortran contiguous,
            'C' otherwise. 'K' means match the layout of ``a`` as closely
            as possible. (Note that this function and :func:numpy.copy are very
            similar, but have different default values for their order=
            arguments.)  Default is 'C'.
        data : array, optional
            If supplied then use a view of ``data`` instead of the instance
            data.  This allows copying the instance attributes and meta.
        copy_data : bool, optional
            Make a copy of the internal numpy array instead of using a
            reference.  Default is True.

        Returns
        -------
        col : Column or MaskedColumn
            Copy of the current column (same type as original)
        

## BaseColumn.copy#if:self.meta is not None {lead}
If there is meta on the original column then deepcopy (since "copy" of column
implies complete independence from original).  __array_finalize__ will have already
made a light copy.  I'm not sure how to avoid that initial light copy.

## BaseColumn.copy#if:self.meta is not None/assign:out.meta {trail}
MetaData descriptor does a deepcopy here

## BaseColumn.copy#if:isinstance(self, MaskedColumn) {lead}
for MaskedColumn, MaskedArray.__array_finalize__ also copies mask
from self, which is not the idea here, so undo

## BaseColumn.__setstate__ {doc}

        Restore the internal state of the Column/MaskedColumn for pickling
        purposes.  This requires that the last element of ``state`` is a
        5-tuple that has Column-specific state values.
        

## BaseColumn.__setstate__#assign:names {lead}
Get the Column attributes

## BaseColumn.__setstate__#assign:super_class {lead}
Using super().__setstate__(state) gives
"TypeError 'int' object is not iterable", raised in
astropy.table._column_mixins._ColumnGetitemShim.__setstate_cython__()
Previously, it seems to have given an infinite recursion.
Hence, manually call the right super class to actually set up
the array object.

## BaseColumn.__setstate__#for:name, val in attrs.items() {lead}
Set the Column attributes

## BaseColumn.__reduce__ {doc}

        Return a 3-tuple for pickling a Column.  Use the super-class
        functionality but then add in a 5-tuple of Column-specific values
        that get used in __setstate__.
        

## BaseColumn.__reduce__#assign:column_state {lead}
Define Column-specific attrs and meta that gets added to state.

## BaseColumn.__array_finalize__#if:obj is None {lead}
Obj will be none for direct call to Column() creator

## BaseColumn.__array_finalize__#assign:self.parent_table {lead}
Self was created from template (e.g. obj[slice] or (obj * 2))
or viewcast e.g. obj.view(Column).  In either case we want to
init Column attributes for self from obj if possible.

## BaseColumn.__array_finalize__#if:not hasattr(self, "indices") {trail}
may have been copied in __new__

## BaseColumn.__array_wrap__ {doc}

        __array_wrap__ is called at the end of every ufunc.

        Normally, we want a Column object back and do not have to do anything
        special. But there are two exceptions:

        1) If the output shape is different (e.g. for reduction ufuncs
           like sum() or mean()), a Column still linking to a parent_table
           makes little sense, so we return the output viewed as the
           column content (ndarray or MaskedArray).
           For this case, we use "[()]" to select everything, and to ensure we
           convert a zero rank array to a scalar. (For some reason np.sum()
           returns a zero rank scalar array while np.mean() returns a scalar;
           So the [()] is needed for this case.

        2) When the output is created by any function that returns a boolean
           we also want to consistently return an array rather than a column
           (see #1446 and #1685)
        

## BaseColumn.name~1 {doc}

        The name of this column.
        

## BaseColumn.format~1 {doc}

        Format string for displaying values in this column.
        

## BaseColumn.format~2#assign:self._format {trail}
set new format string

## BaseColumn.format~2#try/call:self.pformat {lead}
test whether it formats without error exemplarily

## BaseColumn.format~2#try/except:Exception/assign:self._format {lead}
revert to restore previous format if there was one

## BaseColumn.descr {doc}
Array-interface compliant full description of the column.

        This returns a 3-tuple (name, type, shape) that can always be
        used in a structured array dtype definition.
        

## BaseColumn.iter_str_vals {doc}

        Return an iterator that yields the string-formatted values of this
        column.

        Returns
        -------
        str_vals : iterator
            Column values formatted as strings
        

## BaseColumn.iter_str_vals#assign:_pformat_col_iter {lead}
Iterate over formatted values with no max number of lines, no column
name, no unit, and ignoring the returned header info in outs.

## BaseColumn.attrs_equal {doc}
Compare the column attributes of ``col`` to this object.

        The comparison attributes are: ``name``, ``unit``, ``dtype``,
        ``format``, ``description``, and ``meta``.

        Parameters
        ----------
        col : Column
            Comparison column

        Returns
        -------
        equal : bool
            True if all attributes are equal
        

## BaseColumn.pformat {doc}
Return a list of formatted string representation of column values.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default will be
        determined using the ``astropy.conf.max_lines`` configuration
        item. If a negative value of ``max_lines`` is supplied then
        there is no line limit applied.

        Parameters
        ----------
        max_lines : int
            Maximum lines of output (header + data rows)

        show_name : bool
            Include column name. Default is True.

        show_unit : bool
            Include a header row for unit. Default is False.

        show_dtype : bool
            Include column dtype. Default is False.

        html : bool
            Format the output as an HTML table. Default is False.

        Returns
        -------
        lines : list
            List of lines with header and formatted column values

        

## BaseColumn.pprint {doc}
Print a formatted string representation of column values.

        If no value of ``max_lines`` is supplied then the height of the
        screen terminal is used to set ``max_lines``.  If the terminal
        height cannot be determined then the default will be
        determined using the ``astropy.conf.max_lines`` configuration
        item. If a negative value of ``max_lines`` is supplied then
        there is no line limit applied.

        Parameters
        ----------
        max_lines : int
            Maximum number of values in output

        show_name : bool
            Include column name. Default is True.

        show_unit : bool
            Include a header row for unit. Default is False.

        show_dtype : bool
            Include column dtype. Default is True.
        

## BaseColumn.more {doc}
Interactively browse column with a paging interface.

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
            Maximum number of lines in table output.

        show_name : bool
            Include a header row for column names. Default is True.

        show_unit : bool
            Include a header row for unit. Default is False.

        

## BaseColumn.unit~1 {doc}

        The unit associated with this column.  May be a string or a
        `astropy.units.UnitBase` instance.

        Setting the ``unit`` property does not change the values of the
        data.  To perform a unit conversion, use ``convert_unit_to``.
        

## BaseColumn.searchsorted#assign:a {lead}
For bytes type data, encode the `v` value as UTF-8 (if necessary) before
calling searchsorted. This prevents a factor of 1000 slowdown in
searchsorted in this case.

## BaseColumn.convert_unit_to {doc}

        Converts the values of the column in-place from the current
        unit to the given unit.

        To change the unit associated with this column without
        actually changing the data values, simply set the ``unit``
        property.

        Parameters
        ----------
        new_unit : str or `astropy.units.UnitBase` instance
            The unit to convert to.

        equivalencies : list of tuple
           A list of equivalence pairs to try if the unit are not
           directly convertible.  See :ref:`astropy:unit_equivalencies`.

        Raises
        ------
        astropy.units.UnitsError
            If units are inconsistent
        

## BaseColumn.group_by {doc}

        Group this column by the specified ``keys``.

        This effectively splits the column into groups which correspond to
        unique values of the ``keys`` grouping object.  The output is a new
        `Column` or `MaskedColumn` which contains a copy of this column but
        sorted by row according to ``keys``.

        The ``keys`` input to ``group_by`` must be a numpy array with the
        same length as this column.

        Parameters
        ----------
        keys : numpy array
            Key grouping object

        Returns
        -------
        out : Column
            New column with groups attribute set accordingly
        

## BaseColumn._copy_groups {doc}

        Copy current groups into a copy of self ``out``.
        

## BaseColumn.__repr__ {lead}
Strip off the BaseColumn-ness for repr and str so that
MaskedColumn.data __repr__ does not include masked_BaseColumn(data =
[1 2], ...).

## BaseColumn.quantity {doc}

        A view of this table column as a `~astropy.units.Quantity` object with
        units given by the Column's `unit` parameter.
        

## BaseColumn.quantity#return {lead}
the Quantity initializer is used here because it correctly fails
if the column's values are non-numeric (like strings), while .view
will happily return a quantity with gibberish for numerical values

## BaseColumn.to {doc}

        Converts this table column to a `~astropy.units.Quantity` object with
        the requested units.

        Parameters
        ----------
        unit : unit-like
            The unit to convert to (i.e., a valid argument to the
            :meth:`astropy.units.Quantity.to` method).
        equivalencies : list of tuple
            Equivalencies to use for this conversion.  See
            :meth:`astropy.units.Quantity.to` for more details.

        Returns
        -------
        quantity : `~astropy.units.Quantity`
            A quantity object with the contents of this column in the units
            ``unit``.
        

## BaseColumn._copy_attrs {doc}

        Copy key column attributes from ``obj`` to self.
        

## BaseColumn._copy_attrs#assign:obj_meta {lead}
Light copy of meta if it is not empty

## BaseColumn._encode_str {doc}

        Encode anything that is unicode-ish as utf-8.  This method is only
        called for Py3+.
        

## Column {doc}
Define a data column for use in a Table object.

    Parameters
    ----------
    data : list, ndarray, or None
        Column data values
    name : str
        Column name and key for reference within Table
    dtype : `~numpy.dtype`-like
        Data type for column
    shape : tuple or ()
        Dimensions of a single row element in the column data
    length : int or 0
        Number of row elements in column data
    description : str or None
        Full description of column
    unit : str or None
        Physical unit
    format : str, None, or callable
        Format string for outputting column values.  This can be an
        "old-style" (``format % value``) or "new-style" (`str.format`)
        format specification string or a function or any callable object that
        accepts a single value and returns a string.
    meta : dict-like or None
        Meta-data associated with the column

    Examples
    --------
    A Column can be created in two different ways:

    - Provide a ``data`` value but not ``shape`` or ``length`` (which are
      inferred from the data).

      Examples::

        col = Column(data=[1, 2], name='name')  # shape=(2,)
        col = Column(data=[[1, 2], [3, 4]], name='name')  # shape=(2, 2)
        col = Column(data=[1, 2], name='name', dtype=float)
        col = Column(data=np.array([1, 2]), name='name')
        col = Column(data=['hello', 'world'], name='name')

      The ``dtype`` argument can be any value which is an acceptable
      fixed-size data-type initializer for the numpy.dtype() method.  See
      `<https://numpy.org/doc/stable/reference/arrays.dtypes.html>`_.
      Examples include:

      - Python non-string type (float, int, bool)
      - Numpy non-string type (e.g. np.float32, np.int64, np.bool\\_)
      - Numpy.dtype array-protocol type strings (e.g. 'i4', 'f8', 'S15')

      If no ``dtype`` value is provide then the type is inferred using
      ``np.array(data)``.

    - Provide ``length`` and optionally ``shape``, but not ``data``

      Examples::

        col = Column(name='name', length=5)
        col = Column(name='name', dtype=int, length=10, shape=(3,4))

      The default ``dtype`` is ``np.float64``.  The ``shape`` argument is the
      array shape of a single cell in the column.

    To access the ``Column`` data as a raw `numpy.ndarray` object, you can use
    one of the ``data`` or ``value`` attributes (which are equivalent)::

        col.data
        col.value
    

## Column.__setattr__#if:item == "unit" and issubclass(self.dtype.type, np.number)/try/except:AttributeError {trail}
Either no parent table or parent table is None

## Column._base_repr_#if:self.ndim == 0 {lead}
If scalar then just convert to correct numpy type and use numpy repr

## Column.__str__#if:self.ndim == 0 {lead}
If scalar then just convert to correct numpy type and use numpy repr

## Column._check_string_truncate {doc}

        Emit a warning if any elements of ``value`` will be truncated when
        ``value`` is assigned to self.
        

## Column._check_string_truncate#assign:value {lead}
Convert input ``value`` to the string dtype of this column and
find the length of the longest string in the array.

## Column._check_string_truncate#assign:self_str_len {lead}
Parse the array-protocol typestring (e.g. '|U15') of self.dtype which
has the character repeat count on the right side.

## Column.__setitem__#if:issubclass(self.dtype.type, np.character) {lead}
Issue warning for string assignment that truncates ``value``

## Column.__setitem__#call:self.info.adjust_indices {lead}
update indices

## Column.__setitem__#assign:self.data[index] {lead}
Set items using a view of the underlying data, as it gives an
order-of-magnitude speed-up. [#2994]

## Column.insert {doc}

        Insert values before the given indices in the column and return
        a new `~astropy.table.Column` object.

        Parameters
        ----------
        obj : int, slice or sequence of int
            Object that defines the index or indices before which ``values`` is
            inserted.
        values : array-like
            Value(s) to insert.  If the type of ``values`` is different from
            that of the column, ``values`` is converted to the matching type.
            ``values`` should be shaped so that it can be broadcast appropriately.
        axis : int, optional
            Axis along which to insert ``values``.  If ``axis`` is None then
            the column array is flattened before insertion.  Default is 0,
            which will insert a row.

        Returns
        -------
        out : `~astropy.table.Column`
            A copy of column with ``values`` and ``mask`` inserted.  Note that the
            insertion does not occur in-place: a new column is returned.
        

## Column.insert#if:self.dtype.kind == "O"/assign:data {lead}
Even if values is array-like (e.g. [1,2,3]), insert as a single
object.  Numpy.insert instead inserts each element in an array-like
input individually.

## Column.name {lead}
We do this to make the methods show up in the API docs

## MaskedColumnInfo {doc}

    Container for meta information like name, description, format.

    This is required when the object is used as a mixin column within a table,
    but can be used as a general way to store meta information.  In this case
    it just adds the ``mask_val`` attribute.
    

## MaskedColumnInfo.attr_names {lead}
Add `serialize_method` attribute to the attrs that MaskedColumnInfo knows
about.  This allows customization of the way that MaskedColumn objects
get written to file depending on format.  The default is to use whatever
the writer would normally do, which in the case of FITS or ECSV is to use
a NULL value within the data itself.  If serialize_method is 'data_mask'
then the mask is explicitly written out as a separate column if there
are any masked values.  See also code below.

## MaskedColumnInfo._represent_as_dict_primary_data {lead}
When `serialize_method` is 'data_mask', and data and mask are being written
as separate columns, use column names <name> and <name>.mask (instead
of default encoding as <name>.data and <name>.mask).

## MaskedColumnInfo.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values.

## MaskedColumnInfo.serialize_method {lead}
Specify how to serialize this object depending on context.

## MaskedColumnInfo._represent_as_dict#if:self._parent.dtype.names is not None {lead}
If we are a structured masked column, then our parent class,
ColumnInfo, will already have set up a dict with masked parts,
which will be serialized later, so no further work needed here.

## MaskedColumnInfo._represent_as_dict#assign:method {lead}
If the serialize method for this context (e.g. 'fits' or 'ecsv') is
'data_mask', that means to serialize using an explicit mask column.

## MaskedColumnInfo._represent_as_dict#if:method == "data_mask"/assign:out["data"] {lead}
Note: a driver here is a performance issue in #8443 where repr() of a
np.ma.MaskedArray value is up to 10 times slower than repr of a normal array
value.  So regardless of whether there are masked elements it is useful to
explicitly define this as a serialized column and use col.data.data (ndarray)
instead of letting it fall through to the "standard" serialization machinery.

## MaskedColumnInfo._represent_as_dict#if:method == "data_mask"/if:np.any(col.mask)/assign:out["mask"] {lead}
Only if there are actually masked elements do we add the ``mask`` column

## MaskedColumn {doc}
Define a masked data column for use in a Table object.

    Parameters
    ----------
    data : list, ndarray, or None
        Column data values
    name : str
        Column name and key for reference within Table
    mask : list, ndarray or None
        Boolean mask for which True indicates missing or invalid data
    fill_value : float, int, str, or None
        Value used when filling masked column elements
    dtype : `~numpy.dtype`-like
        Data type for column
    shape : tuple or ()
        Dimensions of a single row element in the column data
    length : int or 0
        Number of row elements in column data
    description : str or None
        Full description of column
    unit : str or None
        Physical unit
    format : str, None, or callable
        Format string for outputting column values.  This can be an
        "old-style" (``format % value``) or "new-style" (`str.format`)
        format specification string or a function or any callable object that
        accepts a single value and returns a string.
    meta : dict-like or None
        Meta-data associated with the column

    Examples
    --------
    A MaskedColumn is similar to a Column except that it includes ``mask`` and
    ``fill_value`` attributes.  It can be created in two different ways:

    - Provide a ``data`` value but not ``shape`` or ``length`` (which are
      inferred from the data).

      Examples::

        col = MaskedColumn(data=[1, 2], name='name')
        col = MaskedColumn(data=[1, 2], name='name', mask=[True, False])
        col = MaskedColumn(data=[1, 2], name='name', dtype=float, fill_value=99)

      The ``mask`` argument will be cast as a boolean array and specifies
      which elements are considered to be missing or invalid.

      The ``dtype`` argument can be any value which is an acceptable
      fixed-size data-type initializer for the numpy.dtype() method.  See
      `<https://numpy.org/doc/stable/reference/arrays.dtypes.html>`_.
      Examples include:

      - Python non-string type (float, int, bool)
      - Numpy non-string type (e.g. np.float32, np.int64, np.bool\\_)
      - Numpy.dtype array-protocol type strings (e.g. 'i4', 'f8', 'S15')

      If no ``dtype`` value is provide then the type is inferred using
      ``np.array(data)``.  When ``data`` is provided then the ``shape``
      and ``length`` arguments are ignored.

    - Provide ``length`` and optionally ``shape``, but not ``data``

      Examples::

        col = MaskedColumn(name='name', length=5)
        col = MaskedColumn(name='name', dtype=int, length=10, shape=(3,4))

      The default ``dtype`` is ``np.float64``.  The ``shape`` argument is the
      array shape of a single cell in the column.

    To access the ``Column`` data as a raw `numpy.ma.MaskedArray` object, you can
    use one of the ``data`` or ``value`` attributes (which are equivalent)::

        col.data
        col.value
    

## MaskedColumn.__new__#if:mask is None/assign:mask {lead}
If mask is None then we need to determine the mask (if any) from the data.
The naive method is looking for a mask attribute on data, but this can fail,
see #8816.  Instead use ``MaskedArray`` to do the work.

## MaskedColumn.__new__#if:mask is None/if:mask is np.ma.nomask/assign:mask {lead}
Handle odd-ball issue with np.ma.nomask (numpy #13758), and see below.

## MaskedColumn.__new__#if:mask is None/elif:mask is np.ma.nomask/assign:mask {lead}
Force the creation of a full mask array as nomask is tricky to
use and will fail in an unexpected manner when setting a value
to the mask.

## MaskedColumn.__new__#assign:self_data {lead~1}
Create self using MaskedArray as a wrapper class, following the example of
class MSubArray in
https://github.com/numpy/numpy/blob/maintenance/1.8.x/numpy/ma/tests/test_subclassing.py
This pattern makes it so that __array_finalize__ is called as expected (e.g. #1471 and
https://github.com/astropy/astropy/commit/ff6039e8)

## MaskedColumn.__new__#assign:self_data {lead~2}
First just pass through all args and kwargs to BaseColumn, then wrap that object
with MaskedArray.

## MaskedColumn.__new__#if:"info" in getattr(data, "__dict__", {}) {lead}
The above process preserves info relevant for Column, but this does
not include serialize_method (and possibly other future attributes)
relevant for MaskedColumn, so we set info explicitly.

## MaskedColumn.__new__#if:fill_value is None {lead}
Note: do not set fill_value in the MaskedArray constructor because this does not
go through the fill_value workarounds.

## MaskedColumn.__new__#for:index in self.indices {lead}
needs to be done here since self doesn't come from BaseColumn.__new__

## MaskedColumn.fill_value~1#return {trail}
defer to native ma.MaskedArray method

## MaskedColumn.fill_value~2 {doc}
Set fill value both in the masked column view and in the parent table
        if it exists.  Setting one or the other alone doesn't work.
        

## MaskedColumn._fill_value {lead}
another ma bug workaround: If the value of fill_value for a string array is
requested but not yet set then it gets created as 'N/A'.  From this point onward
any new fill_values are truncated to 3 characters.  Note that this does not
occur if the masked array is a structured array (as in the previous block that
deals with the parent table).

>>> x = ma.array(['xxxx'])
>>> x.fill_value  # fill_value now gets represented as an 'S3' array
'N/A'
>>> x.fill_value='yyyy'
>>> x.fill_value
'yyy'

To handle this we are forced to reset a private variable first:

## MaskedColumn.fill_value~2#call:self.set_fill_value/arg:val {trail}
defer to native ma.MaskedArray method

## MaskedColumn.data {doc}
The plain MaskedArray data held by this column.

## MaskedColumn.data#assign:out._baseclass {lead}
By default, a MaskedArray view will set the _baseclass to be the
same as that of our own class, i.e., BaseColumn.  Since we want
to return a plain MaskedArray, we reset the baseclass accordingly.

## MaskedColumn.filled {doc}
Return a copy of self, with masked values filled with a given value.

        Parameters
        ----------
        fill_value : scalar; optional
            The value to use for invalid entries (`None` by default).  If
            `None`, the ``fill_value`` attribute of the array is used
            instead.

        Returns
        -------
        filled_column : Column
            A copy of ``self`` with masked entries replaced by `fill_value`
            (be it the function argument or the attribute of ``self``).
        

## MaskedColumn.filled#assign:column_cls {lead}
Use parent table definition of Column if available

## MaskedColumn.insert {doc}

        Insert values along the given axis before the given indices and return
        a new `~astropy.table.MaskedColumn` object.

        Parameters
        ----------
        obj : int, slice or sequence of int
            Object that defines the index or indices before which ``values`` is
            inserted.
        values : array-like
            Value(s) to insert.  If the type of ``values`` is different from
            that of the column, ``values`` is converted to the matching type.
            ``values`` should be shaped so that it can be broadcast appropriately.
        mask : bool or array-like
            Mask value(s) to insert.  If not supplied, and values does not have
            a mask either, then False is used.
        axis : int, optional
            Axis along which to insert ``values``.  If ``axis`` is None then
            the column array is flattened before insertion.  Default is 0,
            which will insert a row.

        Returns
        -------
        out : `~astropy.table.MaskedColumn`
            A copy of column with ``values`` and ``mask`` inserted.  Note that the
            insertion does not occur in-place: a new masked column is returned.
        

## MaskedColumn.insert#assign:self_ma {trail}
self viewed as MaskedArray

## MaskedColumn.insert#if:self.dtype.kind == "O"/assign:new_data {lead}
Even if values is array-like (e.g. [1,2,3]), insert as a single
object.  Numpy.insert instead inserts each element in an array-like
input individually.

## MaskedColumn._copy_attrs_slice#if:out.__class__ is self.__class__ {lead}
Fixes issue #3023: when calling getitem with a MaskedArray subclass
the original object attributes are not copied.

## MaskedColumn._copy_attrs_slice#if:out.__class__ is self.__class__/if:"info" in self.__dict__ {lead}
TODO: this part is essentially the same as what is done in
__array_finalize__ and could probably be called directly in our
override of __getitem__ in _columns_mixins.pyx). Refactor?

## MaskedColumn._copy_attrs_slice#if:out.__class__ is self.__class__/if:out.indices is self.indices {lead}
we need this because __getitem__ does a shallow copy of indices

## MaskedColumn.__setitem__#if:self.dtype.char == "S" {lead}
Issue warning for string assignment that truncates ``value``

## MaskedColumn.__setitem__#if:issubclass(self.dtype.type, np.character)/assign:value {lead}
Account for a bug in np.ma.MaskedArray setitem.
https://github.com/numpy/numpy/issues/8624

## MaskedColumn.__setitem__#if:issubclass(self.dtype.type, np.character)/call:self._check_string_truncate {lead}
Check for string truncation after filling masked items with
empty (zero-length) string.  Note that filled() does not make
a copy if there are no masked items.

## MaskedColumn.__setitem__#call:self.info.adjust_indices {lead}
update indices

## MaskedColumn.name {lead}
We do this to make the methods show up in the API docs
