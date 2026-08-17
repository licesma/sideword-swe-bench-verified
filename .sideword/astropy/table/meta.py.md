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
    

## _get_col_attributes {doc}

    Extract information from a column (apart from the values) that is required
    to fully serialize the column.
    

## _get_col_attributes#if:type_name.endswith('_')/assign:type_name {trail}
string_ and bool_ lose the final _ for ECSV

## _get_col_attributes#for:attr, nontrivial, xform in (('unit', lambda x: x is not None, str), ('format', lambda x: x is not None, None), ('description', lambda x: x is not None, None), ('meta', lambda x: x, None)) {lead}
Set the output attributes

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
