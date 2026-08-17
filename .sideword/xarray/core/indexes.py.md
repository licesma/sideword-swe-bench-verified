---
style: numpy
---

## remove_unused_levels_categories {doc}

    Remove unused levels from MultiIndex and unused categories from CategoricalIndex
    

## remove_unused_levels_categories#if:isinstance(index, pd.MultiIndex)/if:any(isinstance(lev, pd.CategoricalIndex) for lev in index.levels) {lead}
if it contains CategoricalIndex, we need to remove unused categories
manually. See https://github.com/pandas-dev/pandas/issues/30846

## remove_unused_levels_categories#if:isinstance(index, pd.MultiIndex)/if:any(isinstance(lev, pd.CategoricalIndex) for lev in index.levels)/assign:index {lead}
TODO: calling from_array() reorders MultiIndex levels. It would
be best to avoid this, if possible, e.g., by using
MultiIndex.remove_unused_levels() (which does not reorder) on the
part of the MultiIndex that is not categorical, or by fixing this
upstream in pandas.

## Indexes {doc}
Immutable proxy for Dataset or DataArrary indexes.

## Indexes.__init__ {doc}
Not for public consumption.

        Parameters
        ----------
        indexes : Dict[Any, pandas.Index]
           Indexes held by this object.
        

## default_indexes {doc}
Default indexes for a Dataset/DataArray.

    Parameters
    ----------
    coords : Mapping[Any, xarray.Variable]
       Coordinate variables from which to draw default indexes.
    dims : iterable
        Iterable of dimension names.

    Returns
    -------
    Mapping from indexing keys (levels/dimension names) to indexes used for
    indexing along that dimension.
    

## isel_variable_and_index {doc}
Index a Variable and pandas.Index together.

## isel_variable_and_index#if:not indexers/return {lead}
nothing to index

## isel_variable_and_index#if:new_variable.dims != (name,)/return {lead}
can't preserve a index if result has new dimensions

## isel_variable_and_index#assign:(dim,) {lead}
we need to compute the new index

## roll_index {doc}
Roll an pandas.Index.

## propagate_indexes {doc}
 Creates new indexes dict from existing dict optionally excluding some dimensions.
    
