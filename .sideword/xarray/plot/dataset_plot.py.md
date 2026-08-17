---
style: numpy
---

## _dsplot#assign:plotfunc.__doc__ {lead}
Build on the original docstring

## _dsplot.newplotfunc#if:args/assign:msg {lead}
TODO: Deprecated since 2022.10:

## _dsplot.newplotfunc#if:_is_facetgrid~1 {trail}
facetgrid call

## _dsplot.newplotfunc#if:col or row {lead}
handle facetgrids first

## _dsplot.newplotfunc#if:col or row/for:arg in ["meta_data", "kwargs", "ds"] {lead}
remove kwargs to avoid passing the information twice

## _dsplot.newplotfunc#if:hue_style == "continuous" and hue is not None/assign:cmap_params_subset {lead}
subset that can be passed to scatter, hist2d

## _dsplot.newplotfunc#if:_is_facetgrid~2 {trail}
if this was called from Facetgrid.map_dataset,

## _dsplot.newplotfunc#if:_is_facetgrid~2/return {trail}
finish here. Else, make labels

## _dsplot#del:newplotfunc.__wrapped__ {lead}
we want to actually expose the signature of newplotfunc
and not the copied **kwargs from the plotfunc which
functools.wraps adds, so delete the wrapped attr

## quiver~1#param:col {trail}
no wrap -> primitive

## quiver~1#param:row {trail}
no wrap -> primitive

## quiver~2#param:col {trail}
wrap -> FacetGrid

## quiver~3#param:row {trail}
wrap -> FacetGrid

## quiver~4 {doc}
Quiver plot of Dataset variables.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.quiver`.
    

## quiver~4#if:hue/if:not cmap_params["norm"] {lead}
TODO: Fix this by always returning a norm with vmin, vmax in cmap_params

## streamplot~1#param:col {trail}
no wrap -> primitive

## streamplot~1#param:row {trail}
no wrap -> primitive

## streamplot~2#param:col {trail}
wrap -> FacetGrid

## streamplot~3#param:row {trail}
wrap -> FacetGrid

## streamplot~4 {doc}
Plot streamlines of Dataset variables.

    Wraps :py:func:`matplotlib:matplotlib.pyplot.streamplot`.
    

## streamplot~4#assign:xdim {lead}
Matplotlib's streamplot has strong restrictions on what x and y can be, so need to
get arrays transposed the 'right' way around. 'x' cannot vary within 'rows', so
the dimension of x must be the second dimension. 'y' cannot vary with 'columns' so
the dimension of y must be the first dimension. If x and y are both 2d, assume the
user has got them right already.

## streamplot~4#if:xdim is not None and ydim is not None/assign:dx {lead}
Need to ensure the arrays are transposed correctly

## streamplot~4#if:hue/if:not cmap_params["norm"] {lead}
TODO: Fix this by always returning a norm with vmin, vmax in cmap_params

## streamplot~4#return {lead}
Return .lines so colorbar creation works properly

## _update_doc_to_dataset {doc}

    Add a common docstring by re-using the DataArray one.

    TODO: Reduce code duplication.

    * The goal is to reduce code duplication by moving all Dataset
      specific plots to the DataArray side and use this thin wrapper to
      handle the conversion between Dataset and DataArray.
    * Improve docstring handling, maybe reword the DataArray versions to
      explain Datasets better.

    Parameters
    ----------
    dataarray_plotfunc : Callable
        Function that returns a finished plot primitive.
    

## _update_doc_to_dataset#assign:da_doc {lead}
Build on the original docstring

## _update_doc_to_dataset#if:da_str in da_doc {lead}
TODO: improve this?

## _normalize_args#assign:locals_ {lead}
Determine positional arguments keyword by inspecting the
signature of the plotmethod:

## _temp_dataarray {doc}
Create a temporary datarray with extra coords.

## _temp_dataarray#assign:coords {lead}
Base coords:

## _temp_dataarray#assign:valid_coord_kwargs {lead}
Add extra coords to the DataArray from valid kwargs, if using all
kwargs there is a risk that we add unneccessary dataarrays as
coords straining RAM further for example:
ds.both and extend="both" would add ds.both to the coords:

## _temp_dataarray#assign:_y {lead}
The dataarray has to include all the dims. Broadcast to that shape
and add the additional coords:

## scatter~1#param:row {trail}
no wrap -> primitive

## scatter~1#param:col {trail}
no wrap -> primitive

## scatter~2#param:col {trail}
wrap -> FacetGrid

## scatter~3#param:row {trail}
wrap -> FacetGrid

## scatter~4 {doc}
Scatter plot Dataset data variables against each other.
