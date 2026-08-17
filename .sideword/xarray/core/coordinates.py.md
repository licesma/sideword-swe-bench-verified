---
style: numpy
---

## _THIS_ARRAY {lead}
Used as the key corresponding to a DataArray's variable when converting
arbitrary DataArray objects to datasets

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
    

## DatasetCoordinates.to_dataset {doc}
Convert these coordinates into a new Dataset
        

## DatasetCoordinates._update_coords#assign:dims {lead}
check for inconsistent state *before* modifying anything in-place

## DatasetCoordinates._update_coords#assign:original_indexes {lead}
TODO(shoyer): once ._indexes is always populated by a dict, modify
it to update inplace instead.

## DatasetCoordinates._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython. 

## DataArrayCoordinates {doc}
Dictionary like container for DataArray coordinates.

    Essentially a dict with keys given by the array's
    dimensions and the values given by corresponding DataArray objects.
    

## DataArrayCoordinates._update_coords#assign:original_indexes {lead}
TODO(shoyer): once ._indexes is always populated by a dict, modify
it to update inplace instead.

## DataArrayCoordinates._ipython_key_completions_ {doc}
Provide method for the key-autocompletions in IPython. 

## LevelCoordinatesSource {doc}
Iterator for MultiIndex level coordinates.

    Used for attribute style lookup with AttrAccessMixin. Not returned directly
    by any public methods.
    

## LevelCoordinatesSource.__getitem__#raise:KeyError {lead}
not necessary -- everything here can already be found in coords.

## assert_coordinate_consistent {doc}
Make sure the dimension coordinate of obj is consistent with coords.

    obj: DataArray or Dataset
    coords: Dict-like of variables
    

## assert_coordinate_consistent#for:k in obj.dims/if:k in coords and k in obj.coords {lead}
make sure there are no conflict in dimension coordinates

## remap_label_indexers {trail}
TODO more precise return type after annotations in indexing

## remap_label_indexers {doc}
Remap indexers from obj.coords.
    If indexer is an instance of DataArray and it has coordinate, then this coordinate
    will be attached to pos_indexers.

    Returns
    -------
    pos_indexers: Same type of indexers.
        np.ndarray or Variable or DataArray
    new_indexes: mapping of new dimensional-coordinate.
    

## remap_label_indexers#for:k, v in indexers.items() {lead}
attach indexer's coordinate to pos_indexers

## remap_label_indexers#for:k, v in indexers.items()/if:isinstance(v, Variable)/elif:isinstance(v, DataArray)/assign:coords {lead}
drop coordinates found in indexers since .sel() already
ensures alignments
