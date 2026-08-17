---
style: numpy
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

AxisArtist can be considered as a container artist and has the following
children artists which will draw ticks, labels, etc.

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

    Axis helpers should define the methods listed below.  The *axes* argument
    will be the axes attribute of the caller artist.

    ::

        # Construct the spine.

        def get_line_transform(self, axes):
            return transform

        def get_line(self, axes):
            return path

        # Construct the label.

        def get_axislabel_transform(self, axes):
            return transform

        def get_axislabel_pos_angle(self, axes):
            return (x, y), angle

        # Construct the ticks.

        def get_tick_transform(self, axes):
            return transform

        def get_tick_iterators(self, axes):
            # A pair of iterables (one for major ticks, one for minor ticks)
            # that yield (tick_position, tick_angle, tick_label).
            return iter_major, iter_minor
    

## AxisArtistHelper._Base {doc}
Base class for axis helper.

## AxisArtistHelper.Fixed {doc}
Helper class for a fixed (in the axes coordinate) axis.

## AxisArtistHelper.Fixed.__init__ {doc}
``nth_coord = 0``: x-axis; ``nth_coord = 1``: y-axis.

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

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators#if:self._loc in ["bottom", "top"]/else {trail}
"left", "right"

## AxisArtistHelperRectlinear.Fixed.get_tick_iterators._f#for:loc, label in zip(locs, labels)/assign:c2 {lead}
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

        Parameters
        ----------
        which : {"both", "major", "minor"}
        axis : {"both", "x", "y"}
        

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

        Parameters
        ----------
        which : {"both", "major", "minor"}
        axis : {"both", "x", "y"}
        

## Axes.new_gridlines {doc}

        Create and return a new GridlineCollection instance.

        *which* : "major" or "minor"
        *axis* : "both", "x" or "y"

        

## Axes.clear#param:self {post}
docstring inherited

## Axes.clear#assign:self.gridlines {lead}
Init gridlines before clear() as clear() calls grid().

## Axes.clear#call:gridlines.set_clip_path {lead}
clip_path is set after Axes.clear(): that's when a patch is created.

## Axes._axislines {lead}
Init axis artists.

## Axes.grid {doc}

        Toggle the gridlines, and optionally set the properties of the lines.
        

## Axes.grid#call:super().grid {lead}
There are some discrepancies in the behavior of grid() between
axes_grid and Matplotlib, because axes_grid explicitly sets the
visibility of the gridlines.
