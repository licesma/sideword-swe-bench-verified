---
style: plain
---

## <module> {doc}
Functions for converting to and from xarray objects


## _filter_attrs {doc}
 Return attrs that are not in ignored_attrs
    

## from_cdms2 {doc}
Convert a cdms2 variable into an DataArray
    

## to_cdms2 {doc}
Convert a DataArray into a cdms2 variable
    

## to_cdms2#import:cdms2 {lead}
we don't want cdms2 to be a hard dependency

## to_cdms2#assign:axes {lead}
1D axes

## to_cdms2#assign:var {lead}
Data

## to_cdms2#call:set_cdms2_attrs {lead}
Attributes

## to_cdms2#if:dataarray.name not in dataarray.coords {lead}
Curvilinear and unstructured grids

## _pick_attrs {doc}
 Return attrs with keys in keys list
    

## _get_iris_args {doc}
 Converts the xarray attrs into args that can be passed into Iris
    

## _get_iris_args#import:cf_units {lead}
iris.unit is deprecated in Iris v1.9

## to_iris {lead}
TODO: Add converting bounds from xarray to Iris and back

## to_iris {doc}
 Convert a DataArray into a Iris Cube
    

## to_iris#import:iris {lead}
Iris not a hard dependency

## _iris_obj_to_attrs {doc}
 Return a dictionary of attrs when given a Iris object
    

## _iris_cell_methods_to_str {doc}
 Converts a Iris cell methods into a string
    

## _name {doc}
 Mimicks `iris_obj.name()` but with different name resolution order.

    Similar to iris_obj.name() method, but using iris_obj.var_name first to
    enable roundtripping.
    

## from_iris {doc}
 Convert a Iris cube into an DataArray
    

## from_iris#assign:cube_data {lead}
Deal with iris 1.* and 2.*

## from_iris#if:isinstance(cube_data, dask_array_type) {lead}
Deal with dask and numpy masked arrays
