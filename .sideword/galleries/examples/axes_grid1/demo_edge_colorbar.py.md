---
style: plain
---

## <module> {doc}

===============================
Per-row or per-column colorbars
===============================

This example shows how to use one common colorbar for each row or column
of an image grid.


## get_demo_image#return {lead}
z is a numpy array of 15x15

## demo_bottom_cbar {doc}

    A grid of 2x2 images with a colorbar for each column.
    

## demo_bottom_cbar#assign:grid/arg:fig {trail}
similar to subplot(121)

## demo_bottom_cbar#call:grid.axes_llc.set_xticks {lead}
This affects all axes as share_all = True.

## demo_right_cbar {doc}

    A grid of 2x2 images. Each row has its own colorbar.
    

## demo_right_cbar#assign:grid/arg:fig {trail}
similar to subplot(122)

## demo_right_cbar#call:grid.axes_llc.set_xticks {lead}
This affects all axes because we set share_all = True.
