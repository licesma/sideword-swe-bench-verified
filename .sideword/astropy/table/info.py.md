---
style: plain
---

## <module> {doc}

Table property for providing information about table.


## <module>#import:sys {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## table_info#if:'class' in info.colnames {lead}
Since info is going to a filehandle for viewing then remove uninteresting
columns.

## table_info#if:'class' in info.colnames/assign:uniq_types {lead}
Remove 'class' info column if all table columns are the same class
and they are the default column class for that table.

## table_info#if:'length' in info.colnames and np.all(info['length'] == len(tbl)) {lead}
Standard attributes has 'length' but this is typically redundant
