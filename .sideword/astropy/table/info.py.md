---
style: numpy
---

## <module> {doc}

Table property for providing information about table.


## <module>#import:sys {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## table_info#if:"class" in info.colnames {lead}
Since info is going to a filehandle for viewing then remove uninteresting
columns.

## table_info#if:"class" in info.colnames/assign:uniq_types {lead}
Remove 'class' info column if all table columns are the same class
and they are the default column class for that table.

## table_info#if:"length" in info.colnames and np.all(info["length"] == len(tbl)) {lead}
Standard attributes has 'length' but this is typically redundant

## serialize_method_as {doc}
Context manager to temporarily override individual
    column info.serialize_method dict values.  The serialize_method
    attribute is an optional dict which might look like ``{'fits':
    'jd1_jd2', 'ecsv': 'formatted_value', ..}``.

    ``serialize_method`` is a str or dict.  If str then it the the value
    is the ``serialize_method`` that will be used for all formats.
    If dict then the key values can be either:

    - Column name.  This has higher precedence than the second option of
      matching class.
    - Class (matches any column which is an instance of the class)

    This context manager is expected to be used only within ``Table.write``.
    It could have been a private method on Table but prefer not to add
    clutter to that class.

    Parameters
    ----------
    tbl : Table object
        Input table
    serialize_method : dict, str
        Dict with key values of column names or types, or str

    Returns
    -------
    None (context manager)
    

## serialize_method_as.get_override_sm {doc}

        Determine if the ``serialize_method`` str or dict specifies an
        override of column presets for ``col``.  Returns the matching
        serialize_method value or ``None``.
        

## serialize_method_as.get_override_sm#if:isinstance(serialize_method, str) {lead}
If a string then all columns match

## serialize_method_as.get_override_sm#if:col.info.name in serialize_method {lead}
If column name then return that serialize_method

## serialize_method_as.get_override_sm#for:key in serialize_method {lead}
Otherwise look for subclass matches

## serialize_method_as#assign:original_sms {lead~1}
Setup for the context block.  Set individual column.info.serialize_method
values as appropriate and keep a backup copy.  If ``serialize_method``
is None or empty then don't do anything.

## serialize_method_as#assign:original_sms {lead~2}
Original serialize_method dict, keyed by column name.  This only
gets used and set if there is an override.

## serialize_method_as#if:serialize_method/for:col in tbl.itercols() {lead}
Go through every column and if it has a serialize_method info
attribute then potentially update it for the duration of the write.

## serialize_method_as#if:serialize_method/for:col in tbl.itercols()/if:hasattr(col.info, "serialize_method")/if:override_sm/assign:original_sms[col.info.name] {lead}
Make a reference copy of the column serialize_method
dict which maps format (e.g. 'fits') to the
appropriate method (e.g. 'data_mask').

## serialize_method_as#if:serialize_method/for:col in tbl.itercols()/if:hasattr(col.info, "serialize_method")/if:override_sm/assign:col.info.serialize_method {lead}
Set serialize method for *every* available format.  This is
brute force, but at this point the format ('fits', 'ecsv', etc)
is not actually known (this gets determined by the write function
in registry.py).  Note this creates a new temporary dict object
so that the restored version is the same original object.

## serialize_method_as#try {lead}
Finally yield for the context block

## serialize_method_as#try/finally/if:serialize_method {lead}
Teardown (restore) for the context block.  Be sure to do this even
if an exception occurred.
