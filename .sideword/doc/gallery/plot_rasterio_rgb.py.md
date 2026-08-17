---
style: plain
---

## <module> {doc}

.. _recipes.rasterio_rgb:

============================
imshow() and map projections
============================

Using rasterio's projection information for more accurate plots.

This example extends :ref:`recipes.rasterio` and plots the image in the
original map projection instead of relying on pcolormesh and a map
transformation.


## url {lead}
Read the data

## crs {lead}
The data is in UTM projection. We have to set it manually until
https://github.com/SciTools/cartopy/issues/813 is implemented

## ax {lead}
Plot on a map
