---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#try {lead}
Remove this when Numpy no longer emits this warning and that Numpy version
becomes the minimum required version for Astropy.
https://github.com/astropy/astropy/issues/6285

## MaskedArrayFutureWarning {lead}
For Numpy versions that do not raise this warning.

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
    

## col_copy#assign:parent_table {lead}
The new column should have None for the parent_table ref.  If the
original parent_table weakref there at the point of copying then it
generates an infinite recursion.  Instead temporarily remove the weakref
on the original column and restore after the copy in an exception-safe
manner.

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
    

## ColumnInfo {doc}

    Container for meta information like name, description, format.

    This is required when the object is used as a mixin column within a table,
    but can be used as a general way to store meta information.
    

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

        

## BaseColumn.__new__#if:data is None/elif:isinstance(data, BaseColumn) and hasattr(data, '_name')/assign:self_data {lead}
When unpickling a MaskedColumn, ``data`` will be a bare
BaseColumn with none of the expected attributes.  In this case
do NOT execute this block which initializes from ``data``
attributes.

## BaseColumn.parent_table~1#if:getattr(self, '_parent_table', None) is None {lead}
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

## BaseColumn.__array_finalize__#if:not hasattr(self, 'indices') {trail}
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
        equal : boolean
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

        equivalencies : list of equivalence pairs, optional
           A list of equivalence pairs to try if the unit are not
           directly convertible.  See :ref:`unit_equivalencies`.

        Raises
        ------
        astropy.units.UnitsError
            If units are inconsistent
        

## BaseColumn.group_by {doc}

        Group this column by the specified ``keys``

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

        Copy current groups into a copy of self ``out``
        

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
        unit : `~astropy.units.Unit` or str
            The unit to convert to (i.e., a valid argument to the
            :meth:`astropy.units.Quantity.to` method).
        equivalencies : list of equivalence pairs, optional
            Equivalencies to use for this conversion.  See
            :meth:`astropy.units.Quantity.to` for more details.

        Returns
        -------
        quantity : `~astropy.units.Quantity`
            A quantity object with the contents of this column in the units
            ``unit``.
        

## BaseColumn._copy_attrs {doc}

        Copy key column attributes from ``obj`` to self
        

## BaseColumn._encode_str {doc}

        Encode anything that is unicode-ish as utf-8.  This method is only
        called for Py3+.
        

## Column {doc}
Define a data column for use in a Table object.

    Parameters
    ----------
    data : list, ndarray or None
        Column data values
    name : str
        Column name and key for reference within Table
    dtype : numpy.dtype compatible value
        Data type for column
    shape : tuple or ()
        Dimensions of a single row element in the column data
    length : int or 0
        Number of row elements in column data
    description : str or None
        Full description of column
    unit : str or None
        Physical unit
    format : str or None or function or callable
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
      `<https://docs.scipy.org/doc/numpy/reference/arrays.dtypes.html>`_.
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
    

## Column.__setattr__#if:item == 'unit' and issubclass(self.dtype.type, np.number)/try/except:AttributeError {trail}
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

## Column._make_compare {doc}

        Make comparison methods which encode the ``other`` object to utf-8
        in the case of a bytestring dtype for Py3+.
        

## Column._make_compare._compare#assign:op {trail}
copy enclosed ref to allow swap below

## Column._make_compare._compare#if:isinstance(self, MaskedColumn) and self.dtype.kind == 'U' and isinstance(other, MaskedColumn) and other.dtype.kind == 'S' {lead}
Special case to work around #6838.  Other combinations work OK,
see tests.test_column.test_unicode_sandwich_compare().  In this
case just swap self and other.

This is related to an issue in numpy that was addressed in np 1.13.
However that fix does not make this problem go away, but maybe
future numpy versions will do so.  NUMPY_LT_1_13 to get the
attention of future maintainers to check (by deleting or versioning
the if block below).  See #6899 discussion.

## Column.insert {doc}

        Insert values before the given indices in the column and return
        a new `~astropy.table.Column` object.

        Parameters
        ----------
        obj : int, slice or sequence of ints
            Object that defines the index or indices before which ``values`` is
            inserted.
        values : array_like
            Value(s) to insert.  If the type of ``values`` is different
            from that of quantity, ``values`` is converted to the matching type.
            ``values`` should be shaped so that it can be broadcast appropriately
        axis : int, optional
            Axis along which to insert ``values``.  If ``axis`` is None then
            the column array is flattened before insertion.  Default is 0,
            which will insert a row.

        Returns
        -------
        out : `~astropy.table.Column`
            A copy of column with ``values`` and ``mask`` inserted.  Note that the
            insertion does not occur in-place: a new column is returned.
        

## Column.insert#if:self.dtype.kind == 'O'/assign:data {lead}
Even if values is array-like (e.g. [1,2,3]), insert as a single
object.  Numpy.insert instead inserts each element in an array-like
input individually.

## Column.insert#if:self.dtype.kind == 'O'/else/assign:values {lead}
Explicitly convert to dtype of this column.  Needed because numpy 1.7
enforces safe casting by default, so .  This isn't the case for 1.6 or 1.8+.

## Column.name {lead}
We do this to make the methods show up in the API docs

## MaskedColumnInfo {doc}

    Container for meta information like name, description, format.

    This is required when the object is used as a mixin column within a table,
    but can be used as a general way to store meta information.  In this case
    it just adds the ``mask_val`` attribute.
    

## MaskedColumn {doc}
Define a masked data column for use in a Table object.

    Parameters
    ----------
    data : list, ndarray or None
        Column data values
    name : str
        Column name and key for reference within Table
    mask : list, ndarray or None
        Boolean mask for which True indicates missing or invalid data
    fill_value : float, int, str or None
        Value used when filling masked column elements
    dtype : numpy.dtype compatible value
        Data type for column
    shape : tuple or ()
        Dimensions of a single row element in the column data
    length : int or 0
        Number of row elements in column data
    description : str or None
        Full description of column
    unit : str or None
        Physical unit
    format : str or None or function or callable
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
      `<https://docs.scipy.org/doc/numpy/reference/arrays.dtypes.html>`_.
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
    

## MaskedColumn.__new__#assign:self_data {lead~1}
Create self using MaskedArray as a wrapper class, following the example of
class MSubArray in
https://github.com/numpy/numpy/blob/maintenance/1.8.x/numpy/ma/tests/test_subclassing.py
This pattern makes it so that __array_finalize__ is called as expected (e.g. #1471 and
https://github.com/astropy/astropy/commit/ff6039e8)

## MaskedColumn.__new__#assign:self_data {lead~2}
First just pass through all args and kwargs to BaseColumn, then wrap that object
with MaskedArray.

## MaskedColumn.__new__#if:fill_value is None and getattr(data, 'fill_value', None) is not None {lead}
Note: do not set fill_value in the MaskedArray constructor because this does not
go through the fill_value workarounds.

## MaskedColumn.__new__#if:fill_value is None and getattr(data, 'fill_value', None) is not None/assign:fill_value {lead}
Coerce the fill_value to the correct type since `data` may be a
different dtype than self.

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

## MaskedColumn.data#assign:out.fill_value {lead}
The following is necessary because of a bug in Numpy, which was
fixed in numpy/numpy#2703. The fix should be included in Numpy 1.8.0.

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
        obj : int, slice or sequence of ints
            Object that defines the index or indices before which ``values`` is
            inserted.
        values : array_like
            Value(s) to insert.  If the type of ``values`` is different
            from that of quantity, ``values`` is converted to the matching type.
            ``values`` should be shaped so that it can be broadcast appropriately
        mask : boolean array_like
            Mask value(s) to insert.  If not supplied then False is used.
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

## MaskedColumn.insert#if:self.dtype.kind == 'O'/assign:new_data {lead}
Even if values is array-like (e.g. [1,2,3]), insert as a single
object.  Numpy.insert instead inserts each element in an array-like
input individually.

## MaskedColumn.insert#if:self.dtype.kind == 'O'/else/assign:values {lead}
Explicitly convert to dtype of this column.  Needed because numpy 1.7
enforces safe casting by default, so .  This isn't the case for 1.6 or 1.8+.

## MaskedColumn._copy_attrs_slice#if:out.__class__ is self.__class__ {lead}
Fixes issue #3023: when calling getitem with a MaskedArray subclass
the original object attributes are not copied.

## MaskedColumn._copy_attrs_slice#if:out.__class__ is self.__class__/if:out.indices is self.indices {lead}
we need this because __getitem__ does a shallow copy of indices

## MaskedColumn.__setitem__#if:self.dtype.char == 'S' {lead}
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

## MaskedColumn.__setitem__#if:MaskedArrayFutureWarning is None {lead}
Remove this when Numpy no longer emits this warning and that
Numpy version becomes the minimum required version for Astropy.
https://github.com/astropy/astropy/issues/6285

## MaskedColumn.name {lead}
We do this to make the methods show up in the API docs
