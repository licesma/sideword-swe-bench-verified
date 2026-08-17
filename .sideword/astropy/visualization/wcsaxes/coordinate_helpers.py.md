---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This file defines the classes used to represent a 'coordinate', which includes
axes, ticks, tick labels, and grid lines.


## wrap_angle_at#with:np.errstate(invalid='ignore') {lead}
On ARM processors, np.mod emits warnings if there are NaN values in the
array, although this doesn't seem to happen on other processors.

## CoordinateHelper {doc}

    Helper class to control one of the coordinates in the
    :class:`~astropy.visualization.wcsaxes.WCSAxes`.

    Parameters
    ----------
    parent_axes : :class:`~astropy.visualization.wcsaxes.WCSAxes`
        The axes the coordinate helper belongs to.
    parent_map : :class:`~astropy.visualization.wcsaxes.CoordinatesMap`
        The :class:`~astropy.visualization.wcsaxes.CoordinatesMap` object this
        coordinate belongs to.
    transform : `~matplotlib.transforms.Transform`
        The transform corresponding to this coordinate system.
    coord_index : int
        The index of this coordinate in the
        :class:`~astropy.visualization.wcsaxes.CoordinatesMap`.
    coord_type : {'longitude', 'latitude', 'scalar'}
        The type of this coordinate, which is used to determine the wrapping and
        boundary behavior of coordinates. Longitudes wrap at ``coord_wrap``,
        latitudes have to be in the range -90 to 90, and scalars are unbounded
        and do not wrap.
    coord_unit : `~astropy.units.Unit`
        The unit that this coordinate is in given the output of transform.
    format_unit : `~astropy.units.Unit`, optional
        The unit to use to display the coordinates.
    coord_wrap : float
        The angle at which the longitude wraps (defaults to 360)
    frame : `~astropy.visualization.wcsaxes.frame.BaseFrame`
        The frame of the :class:`~astropy.visualization.wcsaxes.WCSAxes`.
    

## CoordinateHelper.parent_axes {lead}
Keep a reference to the parent axes and the transform

## CoordinateHelper.dpi_transform {lead}
Initialize ticks

## CoordinateHelper.ticklabels {lead}
Initialize tick labels

## CoordinateHelper.ticklabels#arg:transform {trail}
display coordinates

## CoordinateHelper.axislabels {lead}
Initialize axis labels

## CoordinateHelper.axislabels#arg:transform {trail}
display coordinates

## CoordinateHelper.grid_lines {lead}
Initialize container for the grid lines

## CoordinateHelper.__init__#assign:lines_to_patches_linestyle {lead}
Initialize grid style. Take defaults from matplotlib.rcParams.
Based on matplotlib.axis.YTick._get_gridline.

Matplotlib's gridlines use Line2D, but ours use PathPatch.
Patches take a slightly different format of linestyle argument.

## CoordinateHelper.grid {doc}

        Plot grid lines for this coordinate.

        Standard matplotlib appearance options (color, alpha, etc.) can be
        passed as keyword arguments.

        Parameters
        ----------
        draw_grid : bool
            Whether to show the gridlines
        grid_type : {'lines', 'contours'}
            Whether to plot the contours by determining the grid lines in
            world coordinates and then plotting them in world coordinates
            (``'lines'``) or by determining the world coordinates at many
            positions in the image and then drawing contours
            (``'contours'``). The first is recommended for 2-d images, while
            for 3-d (or higher dimensional) cubes, the ``'contours'`` option
            is recommended.
        

## CoordinateHelper.set_coord_type {doc}

        Set the coordinate type for the axis.

        Parameters
        ----------
        coord_type : str
            One of 'longitude', 'latitude' or 'scalar'
        coord_wrap : float, optional
            The value to wrap at for angular coordinates
        

## CoordinateHelper.set_coord_type#if:coord_type == 'scalar' {lead}
Initialize tick formatter/locator

## CoordinateHelper.set_major_formatter {doc}

        Set the formatter to use for the major tick labels.

        Parameters
        ----------
        formatter : str or Formatter
            The format or formatter to use.
        

## CoordinateHelper.set_major_formatter#if:isinstance(formatter, Formatter)/raise:NotImplementedError {trail}
figure out how to swap out formatter

## CoordinateHelper.format_coord {doc}

        Given the value of a coordinate, will format it according to the
        format of the formatter_locator.

        Parameters
        ----------
        value : float
            The value to format
        format : {'auto', 'ascii', 'latex'}, optional
            The format to use - by default the formatting will be adjusted
            depending on whether Matplotlib is using LaTeX or MathTex. To
            get plain ASCII strings, use format='ascii'.
        

## CoordinateHelper.format_coord#if:not hasattr(self, "_fl_spacing")/return {trail}
_update_ticks has not been called yet

## CoordinateHelper.format_coord#if:isinstance(fl, AngleFormatterLocator)/if:self._coord_scale_to_deg is not None {lead}
Convert to degrees if needed

## CoordinateHelper.set_separator {doc}

        Set the separator to use for the angle major tick labels.

        Parameters
        ----------
        separator : The separator between numbers in sexagesimal
        representation. Can be either a string or a tuple.
        

## CoordinateHelper.set_format_unit {doc}

        Set the unit for the major tick labels.

        Parameters
        ----------
        unit : class:`~astropy.units.Unit`
            The unit to which the tick labels should be converted to.
        

## CoordinateHelper.set_ticks {doc}

        Set the location and properties of the ticks.

        At most one of the options from ``values``, ``spacing``, or
        ``number`` can be specified.

        Parameters
        ----------
        values : iterable, optional
            The coordinate values at which to show the ticks.
        spacing : float, optional
            The spacing between ticks.
        number : float, optional
            The approximate number of ticks shown.
        size : float, optional
            The length of the ticks in points
        color : str or tuple
            A valid Matplotlib color for the ticks
        exclude_overlapping : bool, optional
            Whether to exclude tick labels that overlap over each other.
        

## CoordinateHelper.set_ticks_position {doc}

        Set where ticks should appear

        Parameters
        ----------
        position : str
            The axes on which the ticks for this coordinate should appear.
            Should be a string containing zero or more of ``'b'``, ``'t'``,
            ``'l'``, ``'r'``. For example, ``'lb'`` will lead the ticks to be
            shown on the left and bottom axis.
        

## CoordinateHelper.set_ticks_visible {doc}

        Set whether ticks are visible or not.

        Parameters
        ----------
        visible : bool
            The visibility of ticks. Setting as ``False`` will hide ticks
            along this coordinate.
        

## CoordinateHelper.set_ticklabel {doc}

        Set the visual properties for the tick labels.

        Parameters
        ----------
        kwargs
            Keyword arguments are passed to :class:`matplotlib.text.Text`. These
            can include keywords to set the ``color``, ``size``, ``weight``, and
            other text properties.
        

## CoordinateHelper.set_ticklabel_position {doc}

        Set where tick labels should appear

        Parameters
        ----------
        position : str
            The axes on which the tick labels for this coordinate should
            appear. Should be a string containing zero or more of ``'b'``,
            ``'t'``, ``'l'``, ``'r'``. For example, ``'lb'`` will lead the
            tick labels to be shown on the left and bottom axis.
        

## CoordinateHelper.set_ticklabel_visible {doc}

        Set whether the tick labels are visible or not.

        Parameters
        ----------
        visible : bool
            The visibility of ticks. Setting as ``False`` will hide this
            coordinate's tick labels.
        

## CoordinateHelper.set_axislabel {doc}

        Set the text and optionally visual properties for the axis label.

        Parameters
        ----------
        text : str
            The axis label text.
        minpad : float, optional
            The padding for the label in terms of axis label font size.
        kwargs
            Keywords are passed to :class:`matplotlib.text.Text`. These
            can include keywords to set the ``color``, ``size``, ``weight``, and
            other text properties.
        

## CoordinateHelper.get_axislabel {doc}

        Get the text for the axis label

        Returns
        -------
        label : str
            The axis label
        

## CoordinateHelper.set_axislabel_position {doc}

        Set where axis labels should appear

        Parameters
        ----------
        position : str
            The axes on which the axis label for this coordinate should
            appear. Should be a string containing zero or more of ``'b'``,
            ``'t'``, ``'l'``, ``'r'``. For example, ``'lb'`` will lead the
            axis label to be shown on the left and bottom axis.
        

## CoordinateHelper.set_axislabel_visibility_rule {doc}

        Set the rule used to determine when the axis label is drawn.

        Parameters
        ----------
        rule : str
            If the rule is 'always' axis labels will always be drawn on the
            axis. If the rule is 'ticks' the label will only be drawn if ticks
            were drawn on that axis. If the rule is 'labels' the axis label
            will only be drawn if tick labels were drawn on that axis.
        

## CoordinateHelper.get_axislabel_visibility_rule {doc}

        Get the rule used to determine when the axis label is drawn.
        

## CoordinateHelper._update_ticks#assign:coord_range {lead~1}
TODO: this method should be optimized for speed

## CoordinateHelper._update_ticks#assign:coord_range {lead~2}
Here we determine the location and rotation of all the ticks. For
each axis, we can check the intersections for the specific
coordinate and once we have the tick positions, we can use the WCS
to determine the rotations.

## CoordinateHelper._update_ticks#assign:coord_range {lead~3}
Find the range of coordinates in all directions

## CoordinateHelper._update_ticks#assign:tick_world_coordinates, self._fl_spacing {lead}
First find the ticks we want to show

## CoordinateHelper._update_ticks#import:. {lead}
We want to allow non-standard rectangular frames, so we just rely on
the parent axes to tell us what the bounding frame is.

## CoordinateHelper._update_ticks#assign:transData {lead}
Look up parent axes' transform from data to figure coordinates.

See:
http://matplotlib.org/users/transforms_tutorial.html#the-transformation-pipeline

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/assign:pixel0 {lead}
Determine tick rotation in display coordinates and compare to
the normal angle in display coordinates.

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/assign:pixel1~1 {lead}
Advance 2 pixels in figure coordinates

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/assign:pixel2~1 {lead}
Advance 2 pixels in figure coordinates

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/assign:dx, dy {lead}
Rotate by 90 degrees

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:self.coord_type == 'longitude'~1/assign:dx {lead}
Here we wrap at 180 not self.coord_wrap since we want to
always ensure abs(dx) < 180 and abs(dy) < 180

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/assign:w1 {lead}
We find for each interval the starting and ending coordinate,
ensuring that we take wrapping into account correctly for
longitudes.

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/call:self._compute_ticks {lead}
For longitudes, we need to check ticks as well as ticks + 360,
since the above can produce pairs such as 359 to 361 or 0.5 to
1.5, both of which would match a tick at 0.75. Otherwise we just
check the ticks determined above.

## CoordinateHelper._update_ticks#assign:text {lead}
format tick labels, add to scene

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/with:np.errstate(invalid='ignore') {lead}
Find steps where a tick is present. We have to check
separately for the case where the tick falls exactly on the
frame points, otherwise we'll get two matches, one for w1 and
one for w2.

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/if:t - w2[-1] == 0 {lead}
But we also need to check for intersection with the last w2

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections {lead}
Loop over ticks, and find exact pixel coordinates by linear
interpolation

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections/if:np.allclose(w1[imin], w2[imin], rtol=1.e-13, atol=1.e-13)/continue {trail}
tick is exactly aligned with frame

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections/if:ticks == 'major'/call:self.lblinfo.append {lead}
store information to pass to ticklabels.add
it's faster to format many ticklabels at once outside
of the loop

## CoordinateHelper.display_minor_ticks {doc}

        Display minor ticks for this coordinate.

        Parameters
        ----------
        display_minor_ticks : bool
            Whether or not to display minor ticks.
        

## CoordinateHelper.set_minor_frequency {doc}

        Set the frequency of minor ticks per major ticks.

        Parameters
        ----------
        frequency : int
            The number of minor ticks per major ticks.
        

## CoordinateHelper._update_grid_lines#assign:coord_range {lead}
For 3-d WCS with a correlated third axis, the *proper* way of
drawing a grid should be to find the world coordinates of all pixels
and drawing contours. What we are doing here assumes that we can
define the grid lines with just two of the coordinates (and
therefore assumes that the other coordinates are fixed and set to
the value in the slice). Here we basically assume that if the WCS
had a third axis, it has been abstracted away in the transformation.

## CoordinateHelper._update_grid_lines#assign:pixel {lead~1}
We now convert all the world coordinates to pixel coordinates in a
single go rather than doing this in the gridline to path conversion
to fully benefit from vectorized coordinate transformations.

## CoordinateHelper._update_grid_lines#assign:pixel {lead~2}
Transform line to pixel coordinates

## CoordinateHelper._update_grid_lines#assign:xy_world_round {lead}
Create round-tripped values for checking

## CoordinateHelper._update_grid_contour#assign:tick_world_coordinates_values {lead}
tick_world_coordinates is a Quantities array and we only needs its values

## CoordinateHelper._update_grid_contour#if:self.coord_type == 'longitude'/assign:mid {lead}
Find biggest gap in tick_world_coordinates and wrap in middle
For now just assume spacing is equal, so any mid-point will do

## CoordinateHelper._update_grid_contour#if:self.coord_type == 'longitude'/assign:reset {lead}
Replace wraps by NaN
