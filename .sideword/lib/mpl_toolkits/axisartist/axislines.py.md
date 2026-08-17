---
style: plain
---

## <module> {doc}

Axislines includes modified implementation of the Axes class. The
biggest difference is that the artists responsible for drawing the axis spine,
ticks, ticklabels and axis labels are separated out from Matplotlib's Axis
class. Originally, this change was motivated to support curvilinear
grid. Here are a few reasons that I came up with a new axes class:

* "top" and "bottom" x-axis (or "left" and "right" y-axis) can have
  different ticks (tick locations and labels). This is not possible
  with the current Matplotlib, although some twin axes trick can help.

* Curvilinear grid.

* angled ticks.

In the new axes class, xaxis and yaxis is set to not visible by
default, and new set of artist (AxisArtist) are defined to draw axis
line, ticks, ticklabels and axis label. Axes.axis attribute serves as
a dictionary of these artists, i.e., ax.axis["left"] is a AxisArtist
instance responsible to draw left y-axis. The default Axes.axis contains
"bottom", "left", "top" and "right".

AxisArtist can be considered as a container artist and
has following children artists which will draw ticks, labels, etc.

* line
* major_ticks, major_ticklabels
* minor_ticks, minor_ticklabels
* offsetText
* label

Note that these are separate artists from `matplotlib.axis.Axis`, thus most
tick-related functions in Matplotlib won't work. For example, color and
markerwidth of the ``ax.axis["bottom"].major_ticks`` will follow those of
Axes.xaxis unless explicitly specified.

In addition to AxisArtist, the Axes will have *gridlines* attribute,
which obviously draws grid lines. The gridlines needs to be separated
from the axis as some gridlines can never pass any axis.


## AxisArtistHelper {doc}

    AxisArtistHelper should define
    following method with given APIs. Note that the first axes argument
    will be axes attribute of the caller artist.::


        # LINE (spinal line?)

        def get_line(self, axes):
            # path : Path
            return path

        def get_line_transform(self, axes):
            # ...
            # trans : transform
            return trans

        # LABEL

        def get_label_pos(self, axes):
            # x, y : position
            return (x, y), trans


        def get_label_offset_transform(self,
                axes,
                pad_points, fontprops, renderer,
                bboxes,
                ):
            # va : vertical alignment
            # ha : horizontal alignment
            # a : angle
            return trans, va, ha, a

        # TICK

        def get_tick_transform(self, axes):
            return trans

        def get_tick_iterators(self, axes):
            # iter : iterable object that yields (c, angle, l) where
            # c, angle, l is position, tick angle, and label

            return iter_major, iter_minor
    

## AxisArtistHelper._Base {doc}
Base class for axis helper.

## AxisArtistHelper.Fixed {doc}
Helper class for a fixed (in the axes coordinate) axis.

## AxisArtistHelper.Fixed.__init__ {doc}

            nth_coord = along which coordinate value varies
            in 2D, nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
            

## AxisArtistHelper.Fixed._path {lead}
axis line in transAxes

## AxisArtistHelper.Fixed.get_line {lead}
LINE

## AxisArtistHelper.Fixed.get_axislabel_transform {lead}
LABEL

## AxisArtistHelper.Fixed.get_axislabel_pos_angle {doc}

            Return the label reference position in transAxes.

            get_label_transform() returns a transform of (transAxes+offset)
            

## AxisArtistHelper.Fixed.get_axislabel_pos_angle#return/arg:left/item:(0., 0.5)/item:0. {trail}
(position, angle_tangent)

## AxisArtistHelper.Fixed.get_tick_transform {lead}
TICK

## AxisArtistHelperRectlinear.Fixed.__init__ {doc}

            nth_coord = along which coordinate value varies
            in 2D, nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
            

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators {lead}
TICK

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators._f#for:x, l in zip(locs, labels)/assign:c/arg:self.passthru_pt {trail}
copy

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators._f#for:x, l in zip(locs, labels)/assign:c2 {lead}
check if the tick point is inside axes

## AxisArtistHelperRectlinear.Floating.get_axislabel_pos_angle {doc}

            Return the label reference position in transAxes.

            get_label_transform() returns a transform of (transAxes+offset)
            

## AxisArtistHelperRectlinear.Floating.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label

## GridHelperBase._update_grid {doc}
Cache relevant computations when the axes limits have changed.

## GridHelperBase.get_gridlines {doc}

        Return list of grid lines as a list of paths (list of points).

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"
        

## GridHelperBase.new_gridlines {doc}

        Create and return a new GridlineCollection instance.

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"

        

## GridHelperBase.new_gridlines#call:ax.axes._set_artist_props/arg:gridlines {post}
gridlines.set_clip_path(self.axes.patch)
set_clip_path need to be deferred after Axes.cla is completed.
It is done inside the cla.

## GridHelperRectlinear.get_gridlines {doc}

        Return list of gridline coordinates in data coordinates.

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"
        

## Axes.new_gridlines {doc}

        Create and return a new GridlineCollection instance.

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"

        

## Axes.gridlines {lead}
It is done inside the cla.

## Axes.clear#call:self._init_gridlines {lead}
docstring inherited
gridlines need to be created before clear() since clear calls grid()

## Axes.clear#call:self.gridlines.set_clip_path {lead}
the clip_path should be set after Axes.clear() since that's
when a patch is created.

## Axes.grid {doc}

        Toggle the gridlines, and optionally set the properties of the lines.
        

## Axes.grid#call:super().grid {lead}
There are some discrepancies in the behavior of grid() between
axes_grid and Matplotlib, because axes_grid explicitly sets the
visibility of the gridlines.
