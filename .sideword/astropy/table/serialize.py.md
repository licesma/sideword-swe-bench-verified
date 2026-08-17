---
style: plain
---

## <module>#import:collections {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __construct_mixin_classes {lead}
TODO: some of this might be better done programmatically, through
code like
__construct_mixin_classes += tuple(
       f'astropy.coordinates.representation.{cls.__name__}'
       for cls in (list(coorep.REPRESENTATION_CLASSES.values())
                   + list(coorep.DIFFERENTIAL_CLASSES.values()))
       if cls.__name__ in coorep.__all__)
However, to avoid very hard to track import issues, the definition
should then be done at the point where it is actually needed,
using local imports.  See also
https://github.com/astropy/astropy/pull/10210#discussion_r419087286

## SerializedColumnInfo {doc}

    Minimal info to allow SerializedColumn to be recognized as a mixin Column.

    Used to help create a dict of columns in ColumnInfo for structured data.
    

## SerializedColumnInfo._represent_as_dict#return {lead}
SerializedColumn is already a `dict`, so we can return it directly.

## SerializedColumn {doc}
Subclass of dict used to serialize  mixin columns.

    It is used in the representation to contain the name and possible
    other info for a mixin column or attribute (either primary data or an
    array-like attribute) that is serialized as a column in the table.

    

## SerializedColumn.shape {doc}
Minimal shape implementation to allow use as a mixin column.

        Returns the shape of the first item that has a shape at all,
        or ``()`` if none of the values has a shape attribute.
        

## _represent_mixin_as_column {doc}
Carry out processing needed to serialize ``col`` in an output table
    consisting purely of plain ``Column`` or ``MaskedColumn`` columns.  This
    relies on the object determine if any transformation is required and may
    depend on the ``serialize_method`` and ``serialize_context`` context
    variables.  For instance a ``MaskedColumn`` may be stored directly to
    FITS, but can also be serialized as separate data and mask columns.

    This function builds up a list of plain columns in the ``new_cols`` arg (which
    is passed as a persistent list).  This includes both plain columns from the
    original table and plain columns that represent data from serialized columns
    (e.g. ``jd1`` and ``jd2`` arrays from a ``Time`` column).

    For serialized columns the ``mixin_cols`` dict is updated with required
    attributes and information to subsequently reconstruct the table.

    Table mixin columns are always serialized and get represented by one
    or more data columns.  In earlier versions of the code *only* mixin
    columns were serialized, hence the use within this code of "mixin"
    to imply serialization.  Starting with version 3.1, the non-mixin
    ``MaskedColumn`` can also be serialized.
    

## _represent_mixin_as_column#if:not obj_attrs or col.__class__ in exclude_classes {lead}
If serialization is not required (see function docstring above)
or explicitly specified as excluded, then treat as a normal column.

## _represent_mixin_as_column#assign:info {lead}
Subtlety here is handling mixin info attributes.  The basic list of such
attributes is: 'name', 'unit', 'dtype', 'format', 'description', 'meta'.
- name: handled directly [DON'T store]
- unit: DON'T store if this is a parent attribute
- dtype: captured in plain Column if relevant [DON'T store]
- format: possibly irrelevant but settable post-object creation [DO store]
- description: DO store
- meta: DO store

## _represent_mixin_as_column#assign:data_attrs {lead}
Find column attributes that have the same length as the column itself.
These will be stored in the table as new columns (aka "data attributes").
Examples include SkyCoord.ra (what is typically considered the data and is
always an array) and Skycoord.obs_time (which can be a scalar or an
array).

## _represent_mixin_as_column#for:data_attr in data_attrs/assign:is_primary {lead}
New column name combines the old name and attribute
(e.g. skycoord.ra, skycoord.dec).unless it is the primary data
attribute for the column (e.g. value for Quantity or data for
MaskedColumn).  For primary data, we attempt to store any info on
the format, etc., on the column, but not for ancillary data (e.g.,
no sense to use a float format for a mask).

## _represent_mixin_as_column#for:data_attr in data_attrs/if:not has_info_class(data, MixinInfo)/if:is_primary/assign:info {lead}
Don't store info in the __serialized_columns__ dict for this column
since this is redundant with info stored on the new column.

## _represent_mixin_as_column#for:data_attr in data_attrs/call:_represent_mixin_as_column {lead}
Recurse. If this is anything that needs further serialization (i.e.,
a Mixin column, a structured Column, a MaskedColumn for which mask is
stored, etc.), it will define obj_attrs[new_name]. Otherwise, it will
just add to new_cols and all we have to do is to link to the new name.

## _represent_mixin_as_column#for:attr in col.info.attrs_from_parent {lead}
Strip out from info any attributes defined by the parent,
and store whatever remains.

## _represent_mixin_as_column#if:not isinstance(col, SerializedColumn) {lead}
Store the fully qualified class name

## represent_mixins_as_columns#assign:mixin_cols {lead}
Dict of metadata for serializing each column, keyed by column name.
Gets filled in place by _represent_mixin_as_column().

## represent_mixins_as_columns#assign:new_cols {lead}
List of columns for the output table.  For plain Column objects
this will just be the original column object.

## represent_mixins_as_columns#for:col in tbl.itercols() {lead}
Go through table columns and represent each column as one or more
plain Column objects (in new_cols) + metadata (in mixin_cols).

## represent_mixins_as_columns#if:mixin_cols {lead}
If no metadata was created then just return the original table.

## represent_mixins_as_columns#for:col in out.itercols()/if:not isinstance(col, Column) and col.__class__ not in exclude_classes/raise:TypeError {lead}
This catches columns for which info has not been set up right and
therefore were not converted. See the corresponding test in
test_mixin.py for an example.

## _construct_mixin_from_obj_attrs_and_info#assign:cls_full_name {lead}
If this is a supported class then import the class and run
the _construct_from_col method.  Prevent accidentally running
untrusted code by only importing known astropy classes.

## _construct_mixin_from_obj_attrs_and_info#if:cls_full_name is None/assign:mixin {lead}
We're dealing with a SerializedColumn holding columns, stored in
obj_attrs. For this case, info holds the name (and nothing else).

## _TableLite {doc}

    Minimal table-like object for _construct_mixin_from_columns.  This allows
    manipulating the object like a Table but without the actual overhead
    for a full Table.

    More pressing, there is an issue with constructing MaskedColumn, where the
    encoded Column components (data, mask) are turned into a MaskedColumn.
    When this happens in a real table then all other columns are immediately
    Masked and a warning is issued. This is not desirable.
    

## _construct_mixin_from_columns#for:name, val in obj_attrs.items()/if:isinstance(val, SerializedColumn)/if:"name" in val and isinstance(val["name"], str) {lead}
A SerializedColumn can just link to a serialized column using a name
(e.g., time.jd1), or itself be a mixin (e.g., coord.obstime).  Note
that in principle a mixin could have include a column called 'name',
hence we check whether the value is actually a string (see gh-13232).

## _construct_mixin_from_columns#assign:names {lead}
The order of data_attrs_map may not match the actual order, as it is set
by the yaml description.  So, sort names by position in the serialized table.
Keep the index of the first column, so we can insert the new one there later.

## _construct_mixin_from_columns#for:name in names {lead}
Name is the column name in the table (e.g. "coord.ra") and
data_attr is the object attribute name  (e.g. "ra").  A different
example would be a formatted time object that would have (e.g.)
"time_col" and "value", respectively.

## _construct_mixin_from_columns#if:len(names) == 1/assign:col {lead}
col is the first and only serialized column; in that case, use info
stored on the column. First step is to get that first column which
has been moved from `out` to `obj_attrs` above.

## _construct_mixin_from_columns#if:len(names) == 1/for:attr, nontrivial in ( ("unit", lambda x: x not in (None, "")), ("format", lambda x: x is not None), ("description", lambda x: x is not None), ("meta", lambda x: x), ) {lead}
Now copy the relevant attributes

## _construct_mixins_from_columns#assign:has_quantities {lead}
If no quantity subclasses are in the output then output as Table.
For instance ascii.read(file, format='ecsv') doesn't specify an
output class and should return the minimal table class that
represents the table file.
