---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
This module contains functions and methods that relate to the DataInfo class
which provides a container for informational attributes as well as summary info
methods.

A DataInfo object is attached to the Quantity, SkyCoord, and Time classes in
astropy.  Here it allows those classes to be used in Tables and uniformly carry
table column attributes such as name, format, dtype, meta, and description.


## <module>#import:os {lead}
Note: these functions and classes are tested extensively in astropy table
tests via their use in providing mixin column info, and in
astropy/tests/test_info for providing table and column info summary data.

## IGNORE_WARNINGS {lead}
Tuple of filterwarnings kwargs to ignore when calling info

## STRING_TYPE_NAMES#key:(False, 'S') {trail}
not PY3

## STRING_TYPE_NAMES#key:(True, 'S') {trail}
PY3

## serialize_context_as {doc}
Set context for serialization.

    This will allow downstream code to understand the context in which a column
    is being serialized.  Objects like Time or SkyCoord will have different
    default serialization representations depending on context.

    Parameters
    ----------
    context : str
        Context name, e.g. 'fits', 'hdf5', 'ecsv', 'yaml'
    

## dtype_info_name {doc}
Return a human-oriented string name of the ``dtype`` arg.
    This can be use by astropy methods that present type information about
    a data object.

    The output is mostly equivalent to ``dtype.name`` which takes the form
    <type_name>[B] where <type_name> is like ``int`` or ``bool`` and [B] is an
    optional number of bits which gets included only for numeric types.

    For bytes, string and unicode types, the output is shown below, where <N>
    is the number of characters.  This representation corresponds to the Python
    type that matches the dtype::

      Numpy          S<N>      U<N>
      Python      bytes<N>   str<N>

    Parameters
    ----------
    dtype : str, np.dtype, type
        Input dtype as an object that can be converted via np.dtype()

    Returns
    -------
    dtype_info_name : str
        String name of ``dtype``
    

## _get_obj_attrs_map {doc}

    Get the values for object ``attrs`` and return as a dict.  This
    ignores any attributes that are None and in Py2 converts any unicode
    attribute names or values to str.  In the context of serializing the
    supported core astropy classes this conversion will succeed and results
    in more succinct and less python-specific YAML.
    

## _get_data_attribute {doc}

    Get a data object attribute for the ``attributes`` info summary method
    

## DataInfo {doc}

    Descriptor that data classes use to add an ``info`` attribute for storing
    data attributes in a uniform and portable way.  Note that it *must* be
    called ``info`` so that the DataInfo() object can be stored in the
    ``instance`` using the ``info`` key.  Because owner_cls.x is a descriptor,
    Python doesn't use __dict__['x'] normally, and the descriptor can safely
    store stuff there.  Thanks to http://nbviewer.ipython.org/urls/
    gist.github.com/ChrisBeaumont/5758381/raw/descriptor_writeup.ipynb for
    this trick that works for non-hashable classes.

    Parameters
    ----------
    bound : bool
        If True this is a descriptor attribute in a class definition, else it
        is a DataInfo() object that is bound to a data object instance. Default is False.
    

## DataInfo.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values.

## DataInfo.__get__#if:instance is None/assign:info {lead}
This is an unbound descriptor on the class

## DataInfo.__set__#if:instance is None/raise:ValueError {lead}
This is an unbound descriptor on the class

## DataInfo.__getattr__#try/except:KeyError/call:super().__getattribute__/arg:attr {trail}
Generate AttributeError

## DataInfo.__getattr__#if:attr == 'parent_table' and callable(value) {lead}
Weak ref for parent table

## DataInfo.__getattr__#if:attr == 'dtype' and value is None {lead}
Mixins have a default dtype of Object if nothing else was set

## DataInfo.__setattr__#if:attr in self.attrs_from_parent and not isinstance(propobj, property) {lead}
If attribute is taken from parent properties and there is not a
class property (getter/setter) for this attribute then set
attribute directly in parent.

## DataInfo.__setattr__#if:isinstance(propobj, property) {lead}
Check if there is a property setter and use it if possible.

## DataInfo.__setattr__#if:attr.startswith('_') {lead}
Private attr names get directly set

## DataInfo.__setattr__#if:attr not in self.attr_names {lead}
Finally this must be an actual data attribute that this class is handling.

## DataInfo._represent_as_dict {doc}
Get the values for the parent ``attrs`` and return as a dict.

## DataInfo.info_summary_stats {lead}
No nan* methods in numpy < 1.8

## BaseColumnInfo {doc}

    Base info class for anything that can be a column in an astropy
    Table.  There are at least two classes that inherit from this:

      ColumnInfo: for native astropy Column / MaskedColumn objects
      MixinInfo: for mixin column objects

    Note that this class is defined here so that mixins can use it
    without importing the table package.
    

## BaseColumnInfo._serialize_context {lead}
Context for serialization.  This can be set temporarily via
``serialize_context_as(context)`` context manager to allow downstream
code to understand the context in which a column is being serialized.
Typical values are 'fits', 'hdf5', 'ecsv', 'yaml'.  Objects like Time or
SkyCoord will have different default serialization representations
depending on context.

## BaseColumnInfo.__init__#if:bound {lead}
If bound to a data object instance then add a _format_funcs dict
for caching functions for print formatting.

## BaseColumnInfo.iter_str_vals {doc}

        This is a mixin-safe version of Column.iter_str_vals.
        

## BaseColumnInfo.adjust_indices {doc}

        Adjust info indices after column modification.

        Parameters
        ----------
        index : slice, int, list, or ndarray
            Element(s) of column to modify. This parameter can
            be a single row number, a list of row numbers, an
            ndarray of row numbers, a boolean ndarray (a mask),
            or a column slice.
        value : int, list, or ndarray
            New value(s) to insert
        col_len : int
            Length of the column
        

## BaseColumnInfo.adjust_indices#if:isinstance(index, slice)/assign:t {lead}
run through each key in slice

## BaseColumnInfo.adjust_indices#if:isinstance(index, slice)/elif:isinstance(index, np.ndarray) and index.dtype.kind == 'b'/assign:keys {lead}
boolean mask

## BaseColumnInfo.adjust_indices#if:isinstance(index, slice)/else {trail}
single int

## BaseColumnInfo.adjust_indices#assign:value/arg:value {trail}
turn array(x) into array([x])

## BaseColumnInfo.adjust_indices#if:value.size == 1/assign:value {lead}
repeat single value

## BaseColumnInfo.slice_indices {doc}

        Given a sliced object, modify its indices
        to correctly represent the slice.

        Parameters
        ----------
        col_slice : Column or mixin
            Sliced object
        item : slice, list, or ndarray
            Slice used to create col_slice
        col_len : int
            Length of original object
        

## BaseColumnInfo.slice_indices#if:not getattr(self, '_copy_indices', True)/assign:col_slice.info.indices {lead}
Necessary because MaskedArray will perform a shallow copy

## BaseColumnInfo.slice_indices#if:not getattr(self, '_copy_indices', True)/elif:self.indices/if:isinstance(item, np.ndarray) and item.dtype.kind == 'b'/assign:item {lead}
boolean mask

## BaseColumnInfo.slice_indices#if:not getattr(self, '_copy_indices', True)/elif:self.indices/assign:small {lead}
Empirical testing suggests that recreating a BST/RBT index is
more effective than relabelling when less than ~60% of
the total number of rows are involved, and is in general
more effective for SortedArray.

## BaseColumnInfo.merge_cols_attributes {doc}

        Utility method to merge and validate the attributes ``attrs`` for the
        input table columns ``cols``.

        Note that ``dtype`` and ``shape`` attributes are handled specially.
        These should not be passed in ``attrs`` but will always be in the
        returned dict of merged attributes.

        Parameters
        ----------
        cols : list
            List of input Table column objects
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name
        attrs : list
            List of attribute names to be merged

        Returns
        -------
        attrs : dict of merged attributes

        

## BaseColumnInfo.merge_cols_attributes#assign:out['dtype'] {lead}
Output dtype is the superset of all dtypes in in_cols

## BaseColumnInfo.merge_cols_attributes#assign:uniq_shapes {lead}
Make sure all input shapes are the same

## MixinInfo.__setattr__#if:attr == 'name' and self.parent_table is not None {lead}
For mixin columns that live within a table, rename the column in the
table when setting the name attribute.  This mirrors the same
functionality in the BaseColumn class.

## MixinInfo.__setattr__#if:attr == 'name' and self.parent_table is not None/assign:new_name/arg:value {trail}
Ensure col name is numpy compatible

## ParentDtypeInfo {doc}
Mixin that gets info.dtype from parent

## ParentDtypeInfo.attrs_from_parent#arg:['dtype']/item:'dtype' {trail}
dtype and unit taken from parent
