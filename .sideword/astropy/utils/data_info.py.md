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

## serialize_context_as {doc}
Set context for serialization.

    This will allow downstream code to understand the context in which a column
    is being serialized.  Objects like Time or SkyCoord will have different
    default serialization representations depending on context.

    Parameters
    ----------
    context : str
        Context name, e.g. 'fits', 'hdf5', 'parquet', 'ecsv', 'yaml'
    

## dtype_info_name {doc}
Return a human-oriented string name of the ``dtype`` arg.
    This can be use by astropy methods that present type information about
    a data object.

    The output is mostly equivalent to ``dtype.name`` which takes the form
    <type_name>[B] where <type_name> is like ``int`` or ``bool`` and [B] is an
    optional number of bits which gets included only for numeric types.

    The output is shown below for ``bytes`` and ``str`` types, with <N> being
    the number of characters. This representation corresponds to the Python
    type that matches the dtype::

      Numpy          S<N>      U<N>
      Python      bytes<N>   str<N>

    Parameters
    ----------
    dtype : str, `~numpy.dtype`, type
        Input as an object that can be converted via :class:`numpy.dtype`.

    Returns
    -------
    dtype_info_name : str
        String name of ``dtype``
    

## _get_obj_attrs_map {doc}

    Get the values for object ``attrs`` and return as a dict.  This
    ignores any attributes that are None.  In the context of serializing
    the supported core astropy classes this conversion will succeed and
    results in more succinct and less python-specific YAML.
    

## _get_data_attribute {doc}

    Get a data object attribute for the ``attributes`` info summary method
    

## InfoAttribute.__set__#if:instance is None/raise:ValueError {lead}
This is an unbound descriptor on the class

## ParentAttribute.__set__#if:instance is None/raise:ValueError {lead}
This is an unbound descriptor on the class

## DataInfoMeta.__new__#call:dct.setdefault {lead}
Ensure that we do not gain a __dict__, which would mean
arbitrary attributes could be set.

## DataInfoMeta.__init__#for:attr in cls.attr_names {lead}
Define default getters/setters for attributes, if needed.

## DataInfoMeta.__init__#for:attr in cls.attr_names/if:attr not in dct/assign:cls_attr {lead}
If not defined explicitly for this class, did any of
its superclasses define it, and, if so, was this an
automatically defined look-up-on-parent attribute?

## DataInfoMeta.__init__#for:attr in cls.attr_names/if:attr not in dct/if:attr in cls.attrs_from_parent/if:'attrs_from_parent' in dct and not isinstance(cls_attr, ParentAttribute) {lead}
If the attribute is supposed to be stored on the parent,
and that is stated by this class yet it was not the case
on the superclass, override it.

## DataInfoMeta.__init__#for:attr in cls.attr_names/if:attr not in dct/if:attr in cls.attrs_from_parent/elif:not cls_attr or isinstance(cls_attr, ParentAttribute)/call:setattr {lead}
If the attribute is not meant to be stored on the parent,
and if it was not defined already or was previously defined
as an attribute on the parent, define a regular
look-up-on-info attribute

## DataInfo {doc}

    Descriptor that data classes use to add an ``info`` attribute for storing
    data attributes in a uniform and portable way.  Note that it *must* be
    called ``info`` so that the DataInfo() object can be stored in the
    ``instance`` using the ``info`` key.  Because owner_cls.x is a descriptor,
    Python doesn't use __dict__['x'] normally, and the descriptor can safely
    store stuff there.  Thanks to
    https://nbviewer.jupyter.org/urls/gist.github.com/ChrisBeaumont/5758381/raw/descriptor_writeup.ipynb
    for this trick that works for non-hashable classes.

    Parameters
    ----------
    bound : bool
        If True this is a descriptor attribute in a class definition, else it
        is a DataInfo() object that is bound to a data object instance. Default is False.
    

## DataInfo._represent_as_dict_attrs {lead}
This specifies the list of object attributes which must be stored in
order to re-create the object after serialization.  This is independent
of normal `info` attributes like name or description.  Subclasses will
generally either define this statically (QuantityInfo) or dynamically
(SkyCoordInfo).  These attributes may be scalars or arrays.  If arrays
that match the object length they will be serialized as an independent
column.

## DataInfo._construct_from_dict_args {lead}
This specifies attributes which are to be provided to the class
initializer as ordered args instead of keyword args.  This is needed
for Quantity subclasses where the keyword for data varies (e.g.
between Quantity and Angle).

## DataInfo._represent_as_dict_primary_data {lead}
This specifies the name of an attribute which is the "primary" data.
Then when representing as columns
(table.serialize._represent_mixin_as_column) the output for this
attribute will be written with the just name of the mixin instead of the
usual "<name>.<attr>".

## DataInfo.__init__#if:bound {lead}
If bound to a data object instance then create the dict of attributes
which stores the info attribute values. Default of None for "unset"
except for dtype where the default is object.

## DataInfo._parent_cls {lead}
This is an unbound descriptor on the class

## DataInfo.__get__#assign:info._parent_ref {lead}
We set _parent_ref on every call, since if one makes copies of
instances, 'info' will be copied as well, which will lose the
reference.

## DataInfo.__set__#if:instance is None/raise:ValueError {lead}
This is an unbound descriptor on the class

## DataInfo.__set__#if:isinstance(value, DataInfo)/if:value.__class__ is self.__class__/assign:attr_names {lead}
For same class, attributes are guaranteed to be stored in
_attrs, so speed matters up by not accessing defaults.
Doing this before difference in for loop helps speed.

## DataInfo.__set__#if:isinstance(value, DataInfo)/if:value.__class__ is self.__class__/assign:attr_names {trail}
NOT in-place!

## DataInfo.__set__#if:isinstance(value, DataInfo)/if:value.__class__ is self.__class__/else/assign:attr_names {lead}
For different classes, copy over the attributes in common.

## DataInfo._represent_as_dict {doc}
Get the values for the parent ``attrs`` and return as a dict.

        By default, uses '_represent_as_dict_attrs'.
        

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
Typical values are 'fits', 'hdf5', 'parquet', 'ecsv', 'yaml'.  Objects
like Time or SkyCoord will have different default serialization
representations depending on context.

## BaseColumnInfo.__init__#if:bound {lead}
If bound to a data object instance then add a _format_funcs dict
for caching functions for print formatting.

## BaseColumnInfo.__set__#try {lead}
For Table columns do not set `info` when the instance is a scalar.

## BaseColumnInfo.iter_str_vals {doc}

        This is a mixin-safe version of Column.iter_str_vals.
        

## BaseColumnInfo.indices~1#return {lead}
Implementation note: the auto-generation as an InfoAttribute cannot
be used here, since on access, one should not just return the
default (empty list is this case), but set _attrs['indices'] so that
if the list is appended to, it is registered here.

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
        col_slice : `~astropy.table.Column` or mixin
            Sliced object. If not a column, it must be a valid mixin, see
            https://docs.astropy.org/en/stable/table/mixin_columns.html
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
        attrs : dict
            Of merged attributes.

        

## BaseColumnInfo.merge_cols_attributes#assign:out['dtype'] {lead}
Output dtype is the superset of all dtypes in in_cols

## BaseColumnInfo.merge_cols_attributes#assign:uniq_shapes {lead}
Make sure all input shapes are the same

## BaseColumnInfo.merge_cols_attributes#if:name is not None {lead}
"Merged" output name is the supplied name

## BaseColumnInfo.get_sortable_arrays {doc}

        Return a list of arrays which can be lexically sorted to represent
        the order of the parent column.

        The base method raises NotImplementedError and must be overridden.

        Returns
        -------
        arrays : list of ndarray
        

## MixinInfo.name~2#if:self.parent_table is not None {lead}
For mixin columns that live within a table, rename the column in the
table when setting the name attribute.  This mirrors the same
functionality in the BaseColumn class.

## MixinInfo.groups#import:astropy.table {lead}
This implementation for mixin columns essentially matches the Column
property definition.  `groups` is a read-only property here and
depends on the parent table of the column having `groups`. This will
allow aggregating mixins as long as they support those operations.

## ParentDtypeInfo {doc}
Mixin that gets info.dtype from parent

## ParentDtypeInfo.attrs_from_parent#item:'dtype' {trail}
dtype and unit taken from parent
