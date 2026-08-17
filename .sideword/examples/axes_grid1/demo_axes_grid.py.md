---
style: plain
---

## <module> {doc}

==============
Demo Axes Grid
==============

Grid of 2x2 images with single or own colorbar.


## get_demo_image#return {lead}
z is a numpy array of 15x15

## demo_simple_grid {doc}

    A grid of 2x2 images with 0.05 inch pad between images and only
    the lower-left axes is labeled.
    

## demo_simple_grid#assign:grid/arg:fig {trail}
similar to subplot(141)

## demo_simple_grid#call:grid.axes_llc.set_xticks {lead}
This only affects axes in first column and second row as share_all =
False.

## demo_grid_with_single_cbar {doc}

    A grid of 2x2 images with a single colorbar
    

## demo_grid_with_single_cbar#assign:grid/arg:fig {trail}
similar to subplot(142)

## demo_grid_with_single_cbar#call:grid.axes_llc.set_xticks {lead}
This affects all axes as share_all = True.

## demo_grid_with_each_cbar {doc}

    A grid of 2x2 images. Each image has its own colorbar.
    

## demo_grid_with_each_cbar#assign:grid/arg:fig {trail}
similar to subplot(143)

## demo_grid_with_each_cbar#call:grid.axes_llc.set_xticks {lead}
This affects all axes because we set share_all = True.

## demo_grid_with_each_cbar_labelled {doc}

    A grid of 2x2 images. Each image has its own colorbar.
    

## demo_grid_with_each_cbar_labelled#assign:grid/arg:fig {trail}
similar to subplot(144)

## demo_grid_with_each_cbar_labelled#assign:limits {lead}
Use a different colorbar range every time

## demo_grid_with_each_cbar_labelled#call:grid.axes_llc.set_xticks {lead}
This affects all axes because we set share_all = True.
