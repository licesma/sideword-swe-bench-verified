---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## from_table#if:isinstance(index, str) {lead}
Get row from table
string index uses the indexed column on the table to find the row index.

## from_table#if:isinstance(index, str)/if:not table.indices {trail}
no indexing column, find by string match

## from_table#if:isinstance(index, str)/if:not table.indices/else {trail}
has indexing column

## from_table#if:isinstance(index, str)/if:not table.indices/else/assign:indices {trail}
need to convert to row index (int)

## from_table#if:isinstance(index, str)/if:isinstance(indices, (int, np.integer)) {trail}
loc_indices

## from_table#if:isinstance(index, str)/if:isinstance(indices, (int, np.integer))/elif:len(indices) == 1 {trail}
only happens w/ np.where

## from_table#if:isinstance(index, str)/if:isinstance(indices, (int, np.integer))/elif:len(indices) == 0 {trail}
matches from loc_indices

## from_table#if:isinstance(index, str)/if:isinstance(indices, (int, np.integer))/else {trail}
like the Highlander, there can be only 1 Cosmology

## from_table#if:index is None {lead}
no index is needed for a 1-row table. For a multi-row table...

## from_table#if:index is None/if:len(table) != 1 {trail}
multi-row table and no index

## from_table#if:index is None/if:len(table) != 1/else {trail}
single-row table

## from_table#assign:row {trail}
index is now the row index (int)

## from_table#return {lead}
parse row to cosmo

## to_table#assign:data {lead}
Start by getting a map representation.

## to_table#assign:data["cosmology"] {trail}
change to str

## to_table#assign:meta {lead}
Metadata

## to_table#assign:meta/arg:"meta" {trail}
remove the meta

## to_table#assign:cosmo_cls {lead}
Need to turn everything into something Table can process:
- Column for Parameter
- list for anything else

## table_identify {doc}
Identify if object uses the Table format.

    Returns
    -------
    bool
    

## <module>#call:convert_registry.register_reader {lead}
===================================================================
Register
