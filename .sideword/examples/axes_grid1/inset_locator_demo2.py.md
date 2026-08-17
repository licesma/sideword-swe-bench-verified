---
style: plain
---

## <module> {doc}

====================
Inset locator demo 2
====================

This demo shows how to create a zoomed inset via `.zoomed_inset_axes`.
In the first subplot an `.AnchoredSizeBar` shows the zoom effect.
In the second subplot a connection to the region of interest is
created via `.mark_inset`.

A version of the second subplot, not using the toolkit, is available in
:doc:`/gallery/subplots_axes_and_figures/zoom_inset_axes`.


## get_demo_image#return {lead}
z is a numpy array of 15x15

## <module>#call:ax.set_aspect {lead}
First subplot, showing an inset with a size bar.

## <module>#call:axins.yaxis.get_major_locator().set_params {lead}
fix the number of ticks on the inset axes

## <module>#assign:Z, extent {lead}
Second subplot, showing an image with an inset zoom
and a marked inset

## <module>#assign:x1, x2, y1, y2 {lead}
subregion of the original image

## <module>#call:axins2.yaxis.get_major_locator().set_params {lead}
fix the number of ticks on the inset axes

## <module>#call:mark_inset {lead}
draw a bbox of the region of the inset axes in the parent axes and
connecting lines between the bbox and the inset axes area
