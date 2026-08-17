---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## table_group_by#with:table.index_mode('discard_on_copy') {lead}
index copies are unnecessary and slow down _table_group_by

## _table_group_by {doc}

    Get groups for ``table`` on specified ``keys``.

    Parameters
    ----------
    table : `Table`
        Table to group
    keys : str, list of str, `Table`, or Numpy array
        Grouping key specifier

    Returns
    -------
    grouped_table : Table object with groups attr set accordingly
    

## _table_group_by#if:isinstance(keys, str) {lead}
Pre-convert string to tuple of strings, or Table to the underlying structured array

## _table_group_by#if:isinstance(keys, (list, tuple))/assign:table_keys {lead}
Make a column slice of the table without copying

## _table_group_by#if:isinstance(keys, (list, tuple))/assign:table_index {lead}
If available get a pre-existing index for these columns

## _table_group_by#if:not table_index and isinstance(table_keys, Table) {lead}
If there is not already an available index and table_keys is a Table then ensure
that all cols (including mixins) are in a form that can sorted with the code below.

## _table_group_by#try {lead}
Get the argsort index `idx_sort`, accounting for particulars

## _table_group_by#try/if:table_index is not None {lead}
take advantage of index internal sort if possible

## _table_group_by#try/except:TypeError/assign:idx_sort {lead}
Some versions (likely 1.6 and earlier) of numpy don't support
'mergesort' for all data types.  MacOSX (Darwin) doesn't have a stable
sort by default, nor does Windows, while Linux does (or appears to).

## _table_group_by#assign:table_keys {lead}
Finally do the actual sort of table_keys values

## _table_group_by#assign:diffs {lead}
Get all keys

## _table_group_by#if:not stable_sort {lead}
If the sort is not stable (preserves original table order) then sort idx_sort in
place within each group.

## _table_group_by#assign:out {lead}
Make a new table and set the _groups to the appropriate TableGroups object.
Take the subset of the original keys at the indices values (group boundaries).

## column_group_by {doc}

    Get groups for ``column`` on specified ``keys``

    Parameters
    ----------
    column : Column object
        Column to group
    keys : Table or Numpy array of same length as col
        Grouping key specifier

    Returns
    -------
    grouped_column : Column object with groups attr set accordingly
    

## column_group_by#assign:diffs {lead}
Get all keys

## column_group_by#assign:out {lead}
Make a new column and set the _groups to the appropriate ColumnGroups object.
Take the subset of the original keys at the indices values (group boundaries).

## BaseGroups {doc}

    A class to represent groups within a table of heterogeneous data.

      - ``keys``: key values corresponding to each group
      - ``indices``: index values in parent table or column corresponding to group boundaries
      - ``aggregate()``: method to create new table by aggregating within groups
    

## BaseGroups.__getitem__#if:isinstance(item, (int, np.integer))/else/for:i0, i1 in zip(i0s, i1s) {lead}
Is there a way to vectorize this in numpy?

## ColumnGroups.parent_column {trail}
parent Column

## ColumnGroups.indices#if:self.parent_table {lead}
If the parent column is in a table then use group indices from table

## ColumnGroups.keys#if:self.parent_table {lead}
If the parent column is in a table then use group indices from table

## ColumnGroups.aggregate#try/if:not masked and (reduceat or sum_case or mean_case)/if:NUMPY_LT_1_20 and not isinstance(par_col, Column) and len(par_col) > 0 {lead}
For numpy < 1.20 there is a bug where reduceat will fail to
raise an exception for mixin columns that do not support the
operation. For details see:
https://github.com/astropy/astropy/pull/12825#issuecomment-1082412447
Instead we try the function directly with a 2-element version
of the column

## ColumnGroups.filter {doc}

        Filter groups in the Column based on evaluating function ``func`` on each
        group sub-table.

        The function which is passed to this method must accept one argument:

        - ``column`` : `Column` object

        It must then return either `True` or `False`.  As an example, the following
        will select all column groups with only positive values::

          def all_positive(column):
              if np.any(column < 0):
                  return False
              return True

        Parameters
        ----------
        func : function
            Filter function

        Returns
        -------
        out : Column
            New column with the aggregated rows.
        

## TableGroups.parent_table {trail}
parent Table

## TableGroups.key_colnames {doc}

        Return the names of columns in the parent table that were used for grouping.
        

## TableGroups.key_colnames#assign:grouped_by_table_cols {lead}
If the table was grouped by key columns *in* the table then treat those columns
differently in aggregation.  In this case keys will be a Table with
keys.meta['grouped_by_table_cols'] == True.  Keys might not be a Table so we
need to handle this.

## TableGroups.aggregate {doc}

        Aggregate each group in the Table into a single row by applying the reduction
        function ``func`` to group values in each column.

        Parameters
        ----------
        func : function
            Function that reduces an array of values to a single value

        Returns
        -------
        out : Table
            New table with the aggregated rows.
        

## TableGroups.aggregate#for:col in parent_table.columns.values()/if:col.info.name in self.key_colnames {lead}
For key columns just pick off first in each group since they are identical

## TableGroups.filter {doc}

        Filter groups in the Table based on evaluating function ``func`` on each
        group sub-table.

        The function which is passed to this method must accept two arguments:

        - ``table`` : `Table` object
        - ``key_colnames`` : tuple of column names in ``table`` used as keys for grouping

        It must then return either `True` or `False`.  As an example, the following
        will select all table groups with only positive values in the non-key columns::

          def all_positive(table, key_colnames):
              colnames = [name for name in table.colnames if name not in key_colnames]
              for colname in colnames:
                  if np.any(table[colname] < 0):
                      return False
              return True

        Parameters
        ----------
        func : function
            Filter function

        Returns
        -------
        out : Table
            New table with the aggregated rows.
        
