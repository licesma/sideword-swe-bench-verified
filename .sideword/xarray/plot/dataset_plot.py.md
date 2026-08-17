---
style: plain
---

## _MARKERSIZE_RANGE {lead}
copied from seaborn

## _parse_size {lead}
copied from seaborn

## _parse_size#assign:min_width, max_width {post}
width_range = min_width, max_width

## _parse_size#if:not norm.scaled() {post}
limits = norm.vmin, norm.vmax

## _Dataset_PlotMethods {doc}

    Enables use of xarray.plot functions as attributes on a Dataset.
    For example, Dataset.plot.scatter
    

## _dsplot#assign:plotfunc.__doc__ {lead}
Build on the original docstring

## _dsplot.newplotfunc#if:_is_facetgrid~1 {trail}
facetgrid call

## _dsplot.newplotfunc#if:col or row {lead}
handle facetgrids first

## _dsplot.newplotfunc#if:col or row/for:arg in ["meta_data", "kwargs", "ds"] {lead}
TODO dcherian: why do I need to remove kwargs?

## _dsplot.newplotfunc#if:hue_style == "continuous" and hue is not None/assign:cmap_params_subset {lead}
subset that can be passed to scatter, hist2d

## _dsplot.newplotfunc#if:_is_facetgrid~2 {trail}
if this was called from Facetgrid.map_dataset,

## _dsplot.newplotfunc#if:_is_facetgrid~2/return {trail}
finish here. Else, make labels

## _dsplot.plotmethod {doc}

        The method should have the same signature as the function.

        This just makes the method work on Plotmethods objects,
        and passes all the other arguments straight through.
        

## _dsplot#call:setattr {lead}
Add to class _PlotMethods

## scatter#assign:size_mapping/arg:"size_mapping" {trail}
set by facetgrid

## scatter#assign:data {lead}
need to infer size_mapping with full dataset
