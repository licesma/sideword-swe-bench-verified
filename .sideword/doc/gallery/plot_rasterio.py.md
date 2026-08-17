---
style: plain
---

## <module> {doc}

.. _recipes.rasterio:

=================================
Parsing rasterio's geocoordinates
=================================


Converting a projection's cartesian coordinates into 2D longitudes and
latitudes.

These new coordinates might be handy for plotting and indexing, but it should
be kept in mind that a grid which is regular in projection coordinates will
likely be irregular in lon/lat. It is often recommended to work in the data's
original map projection (see :ref:`recipes.rasterio_rgb`).


## url {lead}
Read the data

## <module>#assign:ny, nx {lead}
Compute the lon/lat coordinates with rasterio.warp.transform

## <module>#assign:lon, lat {lead}
Rasterio works with 1D arrays

## greyscale {lead}
Compute a greyscale out of the rgb image

## ax {lead}
Plot on a map
