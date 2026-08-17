---
style: plain
---

## <module> {doc}

==================
Inset Locator Demo
==================



## <module>#import:matplotlib.pyplot {lead}
\##############################################################################
The `.inset_locator`'s `~.inset_locator.inset_axes` allows
easily placing insets in the corners of the axes by specifying a width and
height and optionally a location (loc) that accepts locations as codes,
similar to `~matplotlib.axes.Axes.legend`.
By default, the inset is offset by some points from the axes,
controlled via the *borderpad* parameter.

## axins {lead}
Create inset of width 1.3 inches and height 0.9 inches
at the default upper right location

## axins2 {lead}
Create inset of width 30% and height 40% of the parent axes' bounding box
at the lower left corner (loc=3)

## axins3 {lead}
Create inset of mixed specifications in the second subplot;
width is 30% of parent axes' bounding box and
height is 1 inch at the upper left corner (loc=2)

## axins4 {lead}
Create an inset in the lower right corner (loc=4) with borderpad=1, i.e.
10 points padding (as 10pt is the default fontsize) to the parent axes

## <module>#for:axi in [axins, axins2, axins3, axins4] {lead}
Turn ticklabels of insets off

## fig {lead}
\##############################################################################
The parameters *bbox_to_anchor* and *bbox_transform* can be used for a more
fine grained control over the inset position and size or even to position
the inset at completely arbitrary positions.
The *bbox_to_anchor* sets the bounding box in coordinates according to the
*bbox_transform*.


## <module>#assign:axins~2 {lead}
We use the axes transform as bbox_transform. Therefore the bounding box
needs to be specified in axes coordinates ((0, 0) is the lower left corner
of the axes, (1, 1) is the upper right corner).
The bounding box (.2, .4, .6, .5) starts at (.2, .4) and ranges to (.8, .9)
in those coordinates.
Inside of this bounding box an inset of half the bounding box' width and
three quarters of the bounding box' height is created. The lower left corner
of the inset is aligned to the lower left corner of the bounding box (loc=3).
The inset is then offset by the default 0.5 in units of the font size.

## <module>#call:ax.add_patch {lead}
For visualization purposes we mark the bounding box by a rectangle

## <module>#call:ax.set {lead}
We set the axis limits to something other than the default, in order to not
distract from the fact that axes coordinates are used here.

## ax2 {lead}
Note how the two following insets are created at the same positions, one by
use of the default parent axes' bbox and the other via a bbox in axes
coordinates and the respective transform.

## <module>#call:ax2.add_patch {lead}
For visualization purposes we mark the bounding box by a rectangle

## <module>#for:axi in [axins2, axins3, ax2, ax3] {lead}
Turn ticklabels off

## <module>#assign:fig~2 {lead}
\##############################################################################
In the above the axes transform together with 4-tuple bounding boxes has been
used as it mostly is useful to specify an inset relative to the axes it is
an inset to. However other use cases are equally possible. The following
example examines some of those.


## <module>#assign:axins~3 {lead}
Create an inset outside the axes

## <module>#assign:axins2~3 {lead}
Create an inset with a 2-tuple bounding box. Note that this creates a
bbox without extent. This hence only makes sense when specifying
width and height in absolute units (inches).

## <module>#assign:axins3~3 {lead}
Create inset in data coordinates using ax.transData as transform

## <module>#import:matplotlib.transforms {lead}
Create an inset horizontally centered in figure coordinates and vertically
bound to line up with the axes.
