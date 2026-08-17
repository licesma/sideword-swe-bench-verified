---
style: plain
---

## <module> {doc}

==================================
Multiple plots and map projections
==================================

Control the map projection parameters on multiple axes

This example illustrates how to plot multiple maps and control their extent
and aspect ratio.

For more details see `this discussion`_ on github.

.. _this discussion: https://github.com/pydata/xarray/issues/1397#issuecomment-299190567


## ds {lead}
Load the data

## map_proj {lead}
This is the map projection we want to plot *onto*

## p#arg:transform {trail}
the data's projection

## p#arg:col_wrap {trail}
multiplot settings

## p#arg:aspect {trail}
for a sensible figsize

## p#arg:subplot_kws/key:projection {trail}
the plot's projection

## <module>#for:ax in p.axes.flat {lead}
We have to set the map's options on all four axes

## <module>#for:ax in p.axes.flat/call:ax.set_aspect {lead}
Without this aspect attributes the maps will look chaotic and the
"extent" attribute above will be ignored
