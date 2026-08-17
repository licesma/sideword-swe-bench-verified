---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## from_row#assign:name {lead}
special values

## from_row#assign:name {trail}
get name from column

## from_row#for:col in row._table.itercols() {lead}
Now need to add the Columnar metadata. This is only available on the
parent table. If Row is ever separated from Table, this should be moved
to ``to_table``.

## from_row#for:col in row._table.itercols()/if:col.info.meta {trail}
Only add metadata if not empty

## from_row#assign:mapping {lead}
turn row into mapping, filling cosmo if not in a column

## from_row#return {lead}
build cosmology from map

## to_row#return {trail}
extract row from table

## row_identify {doc}
Identify if object uses the `~astropy.table.Row` format.

    Returns
    -------
    bool
    

## <module>#call:convert_registry.register_reader {lead}
===================================================================
Register
