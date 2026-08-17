---
style: plain
---

## SerializedColumn {doc}

    Subclass of dict that is a used in the representation to contain the name
    (and possible other info) for a mixin attribute (either primary data or an
    array-like attribute) that is serialized as a column in the table.

    Normally contains the single key ``name`` with the name of the column in the
    table.
    

## _represent_mixin_as_column {doc}
Convert a mixin column to a plain columns or a set of mixin columns.

## _represent_mixin_as_column#if:not has_info_class(col, MixinInfo) or col.__class__ in exclude_classes {lead}
If not a mixin, or if class in ``exclude_classes`` tuple then
treat as a normal column.  Excluded sub-classes must be explicitly
specified.

## _represent_mixin_as_column#assign:info {lead}
Subtlety here is handling mixin info attributes.  The basic list of such
attributes is: 'name', 'unit', 'dtype', 'format', 'description', 'meta'.
- name: handled directly [DON'T store]
- unit: DON'T store if this is a parent attribute
- dtype: captured in plain Column if relevant [DON'T store]
- format: possibly irrelevant but settable post-object creation [DO store]
- description: DO store
- meta: DO store

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/call:new_cols.append {lead}
For one non-mixin attribute, we need only one serialized column.
We can store info there, and keep the column name as is.

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/for:attr in info {lead}
Remove attributes that are already on the serialized column.

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/else/assign:new_name {lead}
New column name combines the old name and attribute
(e.g. skycoord.ra, skycoord.dec).

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/else/if:not has_info_class(data, MixinInfo) {lead}
TODO masking, MaskedColumn

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/else/if:not has_info_class(data, MixinInfo)/else/call:_represent_mixin_as_column {lead}
recurse. This will define obj_attrs[new_name].

## _represent_mixin_as_column#for:data_attr in data_attrs/if:len(data_attrs) == 1 and not has_info_class(data, MixinInfo)/else/for:attr in col.info.attrs_from_parent {lead}
Strip out from info any attributes defined by the parent

## _represent_mixin_as_column#assign:obj_attrs['__class__'] {lead}
Store the fully qualified class name

## _represent_mixins_as_columns {doc}

    Convert any mixin columns to plain Column or MaskedColumn and
    return a new table.  Exclude any mixin columns in ``exclude_classes``,
    which must be a tuple of classes.
    

## _construct_mixin_from_obj_attrs_and_info#if:cls_full_name not in __construct_mixin_classes {lead}
If this is a supported class then import the class and run
the _construct_from_col method.  Prevent accidentally running
untrusted code by only importing known astropy classes.

## _construct_mixin_from_columns#assign:idx {lead}
Get the index where to add new column

## _construct_mixin_from_columns#for:name, data_attr in data_attrs_map.items() {lead}
Name is the column name in the table (e.g. "coord.ra") and
data_attr is the object attribute name  (e.g. "ra").  A different
example would be a formatted time object that would have (e.g.)
"time_col" and "value", respectively.

## _construct_mixin_from_columns#if:len(data_attrs_map) == 1/for:attr, nontrivial in (('unit', lambda x: x not in (None, '')), ('format', lambda x: x is not None), ('description', lambda x: x is not None), ('meta', lambda x: x)) {lead}
col is the first and only serialized column; in that case, use info
stored on the column.

## _construct_mixins_from_columns#assign:out {lead}
Don't know final output class but assume QTable so no columns get
downgraded.

## _construct_mixins_from_columns#assign:has_quantities {lead}
If no quantity subclasses are in the output then output as Table.
For instance ascii.read(file, format='ecsv') doesn't specify an
output class and should return the minimal table class that
represents the table file.
