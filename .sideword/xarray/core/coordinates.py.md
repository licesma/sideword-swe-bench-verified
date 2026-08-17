---
style: numpy
---

## _THIS_ARRAY {lead}
Used as the key corresponding to a DataArray's variable when converting
arbitrary DataArray objects to datasets

## GenericAlias {lead}
TODO: Remove when min python version >= 3.9:

## Coordinates.__class_getitem__ {lead}
TODO: Remove when min python version >= 3.9:

## Coordinates.__iter__#for:k in self.variables {lead}
needs to be in the same order as the dataset variables

## Coordinates.to_index {doc}
Convert all index coordinates into a :py:class:`pandas.Index`.

        Parameters
        ----------
        ordered_dims : sequence of hashable, optional
            Possibly reordered version of this object's dimensions indicating
            the order in which dimensions should appear on the result.

        Returns
        -------
        pandas.Index
            Index subclass corresponding to the outer-product of all dimension
            coordinates. This will be a MultiIndex if this object is has more
            than more dimension.
        

## Coordinates.to_index#if:len(ordered_dims) == 0/else/assign:index_lengths {lead}
compute the sizes of the repeat and tile for the cartesian product
(taken from pandas.core.reshape.util)

## Coordinates.to_index#if:len(ordered_dims) == 0/else/if:cumprod_lengths[-1] == 0/assign:repeat_counts {lead}
if any factor is empty, the cartesian product is empty

## Coordinates.to_index#if:len(ordered_dims) == 0/else/if:cumprod_lengths[-1] == 0/else/assign:repeat_counts {lead}
sizes of the repeats

## Coordinates.to_index#if:len(ordered_dims) == 0/else/assign:tile_counts {lead}
sizes of the tiles

## Coordinates.to_index#if:len(ordered_dims) == 0/else/assign:code_list {lead}
loop over the indexes
for each MultiIndex or Index compute the cartesian product of the codes

## Coordinates.to_index#if:len(ordered_dims) == 0/else/for:i, index in enumerate(indexes)/assign:code_list {lead}
compute the cartesian product

## Coordinates._merge_raw {doc}
For use with binary arithmetic.

## Coordinates._merge_inplace {doc}
For use with in-place binary arithmetic.

## Coordinates._merge_inplace#if:other is None/else/assign:prioritized {lead}
don't include indexes in prioritized, because we didn't align
first and we want indexes to be checked

## Coordinates.merge {doc}
Merge two sets of coordinates to create a new Dataset

        The method implements the logic used for joining coordinates in the
        result of a binary operation performed on xarray objects:

        - If two index coordinates conflict (are not equal), an exception is
          raised. You must align your data before passing it to this method.
        - If an index coordinate and a non-index coordinate conflict, the non-
          index coordinate is dropped.
        - If two non-index coordinates conflict, both are dropped.

        Parameters
        ----------
        other : DatasetCoordinates or DataArrayCoordinates
            The coordinates from another dataset or data array.

        Returns
        -------
        merged : Dataset
            A new Dataset with merged coordinates.
        

## DatasetCoordinates {doc}
Dictionary like container for Dataset coordinates.

    Essentially an immutable dictionary with keys given by the array's
    dimensions and the values given by the corresponding xarray.Coordinate
    objects.
    

## DatasetCoordinates.dtypes {doc}
Mapping from coordinate names to dtypes.

        Cannot be modified directly, but is updated when adding new variables.

        See Also
        --------
        Dataset.dtypes
        

## DatasetCoordinates.to_dataset {doc}
Convert these coordinates into a new Dataset

## DatasetCoordinates._update_coords#assign:dims {lead}
check for inconsistent state *before* modifying anything in-place

## DatasetCoordinates._update_coords#assign:original_indexes {lead}
TODO(shoyer): once ._indexes is always populated by a dict, modify
it to update inplace instead.

## DatasetCoordinates._maybe_drop_multiindex_coords {doc}
Drops variables in coords, and any associated variables as well.

## DatasetCoordinates._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython.

## DataArrayCoordinates {doc}
Dictionary like container for DataArray coordinates.

    Essentially a dict with keys given by the array's
    dimensions and the values given by corresponding DataArray objects.
    

## DataArrayCoordinates.dtypes {doc}
Mapping from coordinate names to dtypes.

        Cannot be modified directly, but is updated when adding new variables.

        See Also
        --------
        DataArray.dtype
        

## DataArrayCoordinates._update_coords#assign:original_indexes {lead}
TODO(shoyer): once ._indexes is always populated by a dict, modify
it to update inplace instead.

## DataArrayCoordinates._maybe_drop_multiindex_coords {doc}
Drops variables in coords, and any associated variables as well.

## DataArrayCoordinates._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython.

## drop_coords {doc}
Drop index variables associated with variables in coords_to_drop.

## drop_coords#assign:new_variables {lead}
Only warn when we're dropping the dimension with the multi-indexed coordinate
If asked to drop a subset of the levels in a multi-index, we raise an error
later but skip the warning here.

## assert_coordinate_consistent {doc}
Make sure the dimension coordinate of obj is consistent with coords.

    obj: DataArray or Dataset
    coords: Dict-like of variables
    

## assert_coordinate_consistent#for:k in obj.dims/if:k in coords and k in obj.coords and not coords[k].equals(obj[k].variable) {lead}
make sure there are no conflict in dimension coordinates
