---
style: plain
---

## <module> {doc}

=================
Custom projection
=================

Showcase Hammer projection by alleviating many features of Matplotlib.


## GeoAxes {lead}
This example projection class is rather long, but it is designed to
illustrate many features, not all of which will be used every time.
It is also common to factor out a lot of these methods into common
code used by a number of projections with similar characteristics
(see geo.py).

## GeoAxes {doc}

    An abstract base class for geographic projections
    

## GeoAxes.ThetaFormatter {doc}

        Used to format the theta tick labels.  Converts the native
        unit of radians into degrees and adds a degree symbol.
        

## GeoAxes._init_axis#call:self._update_transScale {lead}
Do not register xaxis or yaxis with spines -- as done in
Axes._init_axis() -- until GeoAxes.xaxis.clear() works.
self.spines['geo'].register_axis(self.yaxis)

## GeoAxes.clear#call:super().clear {lead}
docstring inherited

## GeoAxes.clear#call:self.yaxis.set_tick_params/arg:label1On {post}
Why do we need to turn on yaxis tick labels, but
xaxis tick labels are already on?

## GeoAxes._set_lim_and_transforms#param:self {post}
A (possibly non-linear) projection on the (already scaled) data

## GeoAxes.transProjection {lead~1}
There are three important coordinate spaces going on here:

1. Data space: The space of the data itself

2. Axes space: The unit rectangle (0, 0) to (1, 1)
   covering the entire plot area.

3. Display space: The coordinates of the resulting image,
   often in pixels or dpi/inch.

## GeoAxes.transProjection {lead~2}
This function makes heavy use of the Transform classes in
``lib/matplotlib/transforms.py.`` For more information, see
the inline documentation there.

## GeoAxes.transProjection {lead~3}
The goal of the first two transformations is to get from the
data space (in this case longitude and latitude) to axes
space.  It is separated into a non-affine and affine part so
that the non-affine part does not have to be recomputed when
a simple affine change to the figure has been made (such as
resizing the window or changing the dpi).

## GeoAxes.transProjection {lead~4}
1) The core transformation from data space into
rectilinear space defined in the HammerTransform class.

## GeoAxes.transAffine {lead}
2) The above has an output range that is not in the unit
rectangle, so scale and translate it so it fits correctly
within the axes.  The peculiar calculations of xscale and
yscale are specific to a Aitoff-Hammer projection, so don't
worry about them too much.

## GeoAxes.transAxes {lead}
3) This is the transformation from axes space to display
space.

## GeoAxes.transData {lead}
Now put these 3 transforms together -- from data all the way
to display coordinates.  Using the '+' operator, these
transforms will be applied "in order".  The transforms are
automatically simplified, if possible, by the underlying
transformation framework.

## GeoAxes._xaxis_pretransform {lead~1}
The main data transformation is set up.  Now deal with
gridlines and tick labels.

## GeoAxes._xaxis_pretransform {lead~2}
Longitude gridlines and ticklabels.  The input to these
transforms are in display space in x and axes space in y.
Therefore, the input values will be in range (-xmin, 0),
(xmax, 1).  The goal of these transforms is to go from that
space to display space.  The tick labels will be offset 4
pixels from the equator.

## GeoAxes._set_lim_and_transforms#assign:yaxis_stretch {lead}
Now set up the transforms for the latitude ticks.  The input to
these transforms are in axes space in x and display space in
y.  Therefore, the input values will be in range (0, -ymin),
(1, ymax).  The goal of these transforms is to go from that
space to display space.  The tick labels will be offset 4
pixels from the edge of the axes ellipse.

## GeoAxes.get_xaxis_transform {doc}

        Override this method to provide a transformation for the
        x-axis tick labels.

        Returns a tuple of the form (transform, valign, halign)
        

## GeoAxes.get_xaxis_text2_transform {doc}

        Override this method to provide a transformation for the
        secondary x-axis tick labels.

        Returns a tuple of the form (transform, valign, halign)
        

## GeoAxes.get_yaxis_transform {doc}

        Override this method to provide a transformation for the
        y-axis grid and ticks.
        

## GeoAxes.get_yaxis_text1_transform {doc}

        Override this method to provide a transformation for the
        y-axis tick labels.

        Returns a tuple of the form (transform, valign, halign)
        

## GeoAxes.get_yaxis_text2_transform {doc}

        Override this method to provide a transformation for the
        secondary y-axis tick labels.

        Returns a tuple of the form (transform, valign, halign)
        

## GeoAxes._gen_axes_patch {doc}

        Override this method to define the shape that is used for the
        background of the plot.  It should be a subclass of Patch.

        In this case, it is a Circle (that may be warped by the axes
        transform into an ellipse).  Any data and gridlines will be
        clipped to this shape.
        

## GeoAxes.set_xscale {lead}
Prevent the user from applying scales to one or both of the
axes.  In this particular case, scaling the axes wouldn't make
sense, so we don't allow it.

## GeoAxes.set_xlim {lead}
Prevent the user from changing the axes limits.  In our case, we
want to display the whole sphere all the time, so we override
set_xlim and set_ylim to ignore any input.  This also applies to
interactive panning and zooming in the GUI interfaces.

## GeoAxes.format_coord {doc}

        Override this method to change how the values are displayed in
        the status bar.

        In this case, we want them to be displayed in degrees N/S/E/W.
        

## GeoAxes.set_longitude_grid {doc}

        Set the number of degrees between each longitude grid.

        This is an example method that is specific to this projection
        class -- it provides a more convenient interface to set the
        ticking than set_xticks would.
        

## GeoAxes.set_longitude_grid#assign:grid {lead}
Skip -180 and 180, which are the fixed limits.

## GeoAxes.set_latitude_grid {doc}

        Set the number of degrees between each longitude grid.

        This is an example method that is specific to this projection
        class -- it provides a more convenient interface than
        set_yticks would.
        

## GeoAxes.set_latitude_grid#assign:grid {lead}
Skip -90 and 90, which are the fixed limits.

## GeoAxes.set_longitude_grid_ends {doc}

        Set the latitude(s) at which to stop drawing the longitude grids.

        Often, in geographic projections, you wouldn't want to draw
        longitude gridlines near the poles.  This allows the user to
        specify the degree at which to stop drawing longitude grids.

        This is an example method that is specific to this projection
        class -- it provides an interface to something that has no
        analogy in the base Axes class.
        

## GeoAxes.get_data_ratio {doc}

        Return the aspect ratio of the data itself.

        This method should be overridden by any Axes that have a
        fixed data ratio.
        

## GeoAxes.can_zoom {lead}
Interactive panning and zooming is not supported with this projection,
so we override all of the following methods to disable it.

## GeoAxes.can_zoom {doc}

        Return whether this axes supports the zoom box button functionality.

        This axes object does not support interactive zoom box.
        

## GeoAxes.can_pan {doc}

        Return whether this axes supports the pan/zoom button functionality.

        This axes object does not support interactive pan/zoom.
        

## HammerAxes {doc}

    A custom class for the Aitoff-Hammer projection, an equal-area map
    projection.

    https://en.wikipedia.org/wiki/Hammer_projection
    

## HammerAxes.name {lead}
The projection must specify a name. This will be used by the
user to select the projection,
i.e. ``subplot(projection='custom_hammer')``.

## HammerAxes.HammerTransform {doc}
The base Hammer transform.

## HammerAxes.HammerTransform.__init__ {doc}

            Create a new Hammer transform.  Resolution is the number of steps
            to interpolate between each input line segment to approximate its
            path in curved Hammer space.
            

## HammerAxes.HammerTransform.transform_non_affine#assign:half_long {lead}
Pre-compute some values

## HammerAxes.HammerTransform.transform_path_non_affine#assign:ipath {lead}
vertices = path.vertices

## <module>#call:register_projection {lead}
Now register the projection with Matplotlib so the user can select it.

## <module>#if:__name__ == '__main__'/assign:fig, ax {lead}
Now make a simple example using the custom projection.
