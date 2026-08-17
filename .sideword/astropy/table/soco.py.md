---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

The SCEngine class uses the ``sortedcontainers`` package to implement an
Index engine for Tables.


## SCEngine {doc}

    Fast tree-based implementation for indexing, using the
    ``sortedcontainers`` package.

    Parameters
    ----------
    data : Table
        Sorted columns of the original table
    row_index : Column object
        Row numbers corresponding to data columns
    unique : bool
        Whether the values of the index must be unique.
        Defaults to False.
    

## SCEngine.add {doc}

        Add a key, value pair.
        

## SCEngine.find {doc}

        Find rows corresponding to the given key.
        

## SCEngine.remove {doc}

        Remove data from the given key.
        

## SCEngine.shift_left {doc}

        Decrement rows larger than the given row.
        

## SCEngine.shift_right {doc}

        Increment rows greater than or equal to the given row.
        

## SCEngine.items {doc}

        Return a list of key, data tuples.
        

## SCEngine.sort {doc}

        Make row order align with key order.
        

## SCEngine.sorted_data {doc}

        Return a list of rows in order sorted by key.
        

## SCEngine.range {doc}

        Return row values in the given range.
        

## SCEngine.replace_rows {doc}

        Replace rows with the values in row_map.
        
