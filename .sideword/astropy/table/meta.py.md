---
style: numpy
---

## ColumnOrderList {doc}

    List of tuples that sorts in a specific order that makes sense for
    astropy table column attributes.
    

## ColumnOrderList.sort#del:self[:] {lead}
Clear list in-place

## ColumnDict {doc}

    Specialized dict subclass to represent attributes of a Column
    and return items() in a preferred order.  This is only for use
    in generating a YAML map representation that has a fixed order.
    

## ColumnDict.items {doc}

        Return items as a ColumnOrderList, which sorts in the preferred
        way for column attributes.
        

## _repr_pairs {doc}

    This is the same code as BaseRepresenter.represent_sequence(),
    but the value passed to dump.represent_data() in the loop is a
    dictionary instead of a tuple.

    Source: https://gist.github.com/weaver/317164
    License: Unspecified
    

## _repr_column_dict {doc}

    Represent ColumnDict in yaml dump.

    This is the same as an ordinary mapping except that the keys
    are written in a fixed order that makes sense for astropy table
    columns.
    

## _get_variable_length_array_shape {doc}
Check if object-type ``col`` is really a variable length list.

    That is true if the object consists purely of list of nested lists, where
    the shape of every item can be represented as (m, n, ..., *) where the (m,
    n, ...) are constant and only the lists in the last axis have variable
    shape. If so the returned value of shape will be a tuple in the form (m, n,
    ..., None).

    If ``col`` is a variable length array then the return ``dtype`` corresponds
    to the type found by numpy for all the individual values. Otherwise it will
    be ``np.dtype(object)``.

    Parameters
    ----------
    col : column-like
        Input table column, assumed to be object-type

    Returns
    -------
    shape : tuple
        Inferred variable length shape or None
    dtype : np.dtype
        Numpy dtype that applies to col
    

## _get_variable_length_array_shape.ConvertError {doc}
Local conversion error used below.

## _get_variable_length_array_shape#assign:np_classes {lead}
Numpy types supported as variable-length arrays

## _get_variable_length_array_shape#try/except:ConvertError/assign:dtype {lead}
`col` is not a variable length array, return shape and dtype to
 the original. Note that this function is only called if
 col.shape[1:] was () and col.info.dtype is object.

## _get_datatype_from_dtype {doc}
Return string version of ``dtype`` for writing to ECSV ``datatype``.

## _get_datatype_from_dtype#if:datatype.endswith("_")/assign:datatype {trail}
string_ and bool_ lose the final _ for ECSV

## _get_col_attributes {doc}

    Extract information from a column (apart from the values) that is required
    to fully serialize the column.

    Parameters
    ----------
    col : column-like
        Input Table column

    Returns
    -------
    attrs : dict
        Dict of ECSV attributes for ``col``
    

## _get_col_attributes#assign:dtype {trail}
Type of column values that get written

## _get_col_attributes#assign:subtype {trail}
Type of data for object columns serialized with JSON

## _get_col_attributes#assign:shape {trail}
Shape of multidim / variable length columns

## _get_col_attributes#if:dtype.name == "object"/if:shape == ()/assign:dtype {lead}
1-d object type column might be a variable length array

## _get_col_attributes#if:dtype.name == "object"/if:shape == ()/else/assign:dtype {lead}
N-d object column is subtype object but serialized as JSON string

## _get_col_attributes#if:dtype.name == "object"/elif:shape/assign:dtype {lead}
N-d column which is not object is serialized as JSON string

## _get_col_attributes#assign:attrs {lead}
Set the output attributes

## _get_col_attributes#if:subtype/if:attrs["subtype"] == "object" {lead}
Numpy 'object' maps to 'subtype' of 'json' in ECSV

## get_yaml_from_table {doc}

    Return lines with a YAML representation of header content from the ``table``.

    Parameters
    ----------
    table : `~astropy.table.Table` object
        Table for which header content is output

    Returns
    -------
    lines : list
        List of text lines with YAML header content
    

## get_yaml_from_header {doc}

    Return lines with a YAML representation of header content from a Table.

    The ``header`` dict must contain these keys:

    - 'cols' : list of table column objects (required)
    - 'meta' : table 'meta' attribute (optional)

    Other keys included in ``header`` will be serialized in the output YAML
    representation.

    Parameters
    ----------
    header : dict
        Table header content

    Returns
    -------
    lines : list
        List of text lines with YAML header content
    

## get_yaml_from_header.TableDumper {doc}

        Custom Dumper that represents OrderedDict as an !!omap object.
        

## get_yaml_from_header.TableDumper.represent_mapping {doc}

            This is a combination of the Python 2 and 3 versions of this method
            in the PyYAML library to allow the required key ordering via the
            ColumnOrderList object.  The Python 3 version insists on turning the
            items() mapping into a list object and sorting, which results in
            alphabetical order for the column keys.
            

## get_yaml_from_header#assign:header/arg:header {trail}
Don't overwrite original

## get_header_from_yaml {doc}

    Get a header dict from input ``lines`` which should be valid YAML.  This
    input will typically be created by get_yaml_from_header.  The output is a
    dictionary which describes all the table and column meta.

    The get_cols() method in the io/ascii/ecsv.py file should be used as a
    guide to using the information when constructing a table using this
    header dict information.

    Parameters
    ----------
    lines : list
        List of text lines with YAML header content

    Returns
    -------
    header : dict
        Dictionary describing table and column meta

    

## get_header_from_yaml.TableLoader {doc}

        Custom Loader that constructs OrderedDict from an !!omap object.
        This does nothing but provide a namespace for adding the
        custom odict constructor.
        

## get_header_from_yaml#assign:header_yaml {lead}
Now actually load the YAML data structure into `meta`
