---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This file defines the classes used to represent a 'coordinate', which includes
axes, ticks, tick labels, and grid lines.


## LINES_TO_PATCHES_LINESTYLE {lead}
Matplotlib's gridlines use Line2D, but ours use PathPatch.
Patches take a slightly different format of linestyle argument.

## wrap_angle_at#with:np.errstate(invalid="ignore") {lead}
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
    coord_wrap : `astropy.units.Quantity`
        The angle at which the longitude wraps (defaults to 360 degrees).
    frame : `~astropy.visualization.wcsaxes.frame.BaseFrame`
        The frame of the :class:`~astropy.visualization.wcsaxes.WCSAxes`.
    

## CoordinateHelper.parent_axes {lead}
Keep a reference to the parent axes and the transform

## CoordinateHelper.__init__#if:issubclass(self.parent_axes.frame_class, EllipticalFrame) {lead}
Disable auto label for elliptical frames as it puts labels in
annoying places.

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

## CoordinateHelper.grid_lines_kwargs {lead}
Initialize grid style. Take defaults from matplotlib.rcParams.
Based on matplotlib.axis.YTick._get_gridline.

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
            is recommended. By default, 'lines' is used if the transform has
            an inverse, otherwise 'contours' is used.
        

## CoordinateHelper.set_coord_type {doc}

        Set the coordinate type for the axis.

        Parameters
        ----------
        coord_type : str
            One of 'longitude', 'latitude' or 'scalar'
        coord_wrap : `~astropy.units.Quantity`, optional
            The value to wrap at for angular coordinates.
        

## CoordinateHelper.set_coord_type#if:coord_type == "scalar" {lead}
Initialize tick formatter/locator

## CoordinateHelper.set_major_formatter {doc}

        Set the formatter to use for the major tick labels.

        Parameters
        ----------
        formatter : str or `~matplotlib.ticker.Formatter`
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
        separator : str or tuple or None
            The separator between numbers in sexagesimal representation. Can be
            either a string or a tuple (or `None` for default).
        

## CoordinateHelper.set_format_unit {doc}

        Set the unit for the major tick labels.

        Parameters
        ----------
        unit : class:`~astropy.units.Unit`
            The unit to which the tick labels should be converted to.
        decimal : bool, optional
            Whether to use decimal formatting. By default this is `False`
            for degrees or hours (which therefore use sexagesimal formatting)
            and `True` for all other units.
        show_decimal_unit : bool, optional
            Whether to include units when in decimal mode.
        

## CoordinateHelper.get_format_unit {doc}

        Get the unit for the major tick labels.
        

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
        color : str or tuple, optional
            A valid Matplotlib color for the ticks
        alpha : float, optional
            The alpha value (transparency) for the ticks.
        direction : {'in','out'}, optional
            Whether the ticks should point inwards or outwards.
        

## CoordinateHelper.set_ticks_position {doc}

        Set where ticks should appear.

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
        size : float, optional
            The size of the ticks labels in points
        color : str or tuple, optional
            A valid Matplotlib color for the tick labels
        pad : float, optional
            Distance in points between tick and label.
        exclude_overlapping : bool, optional
            Whether to exclude tick labels that overlap over each other.
        **kwargs
            Other keyword arguments are passed to :class:`matplotlib.text.Text`.
        

## CoordinateHelper.set_ticklabel_position {doc}

        Set where tick labels should appear.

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
        **kwargs
            Keywords are passed to :class:`matplotlib.text.Text`. These
            can include keywords to set the ``color``, ``size``, ``weight``, and
            other text properties.
        

## CoordinateHelper.set_axislabel#if:minpad is None {lead}
NOTE: When using plt.xlabel/plt.ylabel, minpad can get set explicitly
to None so we need to make sure that in that case we change to a
default numerical value.

## CoordinateHelper.get_axislabel {doc}

        Get the text for the axis label.

        Returns
        -------
        label : str
            The axis label
        

## CoordinateHelper.set_auto_axislabel {doc}

        Render default axis labels if no explicit label is provided.

        Parameters
        ----------
        auto_label : `bool`
            `True` if default labels will be rendered.
        

## CoordinateHelper.get_auto_axislabel {doc}

        Render default axis labels if no explicit label is provided.

        Returns
        -------
        auto_axislabel : `bool`
            `True` if default labels will be rendered.
        

## CoordinateHelper.set_axislabel_position {doc}

        Set where axis labels should appear.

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
        

## CoordinateHelper._draw_ticks {doc}

        Draw all ticks and ticklabels.
        

## CoordinateHelper._draw_axislabels#if:self._auto_axislabel and not self.get_axislabel() {lead}
Render the default axis label if no axis label is set.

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
https://matplotlib.org/stable/tutorials/advanced/transforms_tutorial.html#the-transformation-pipeline

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:not isinstance(self.frame, RectangularFrame1D)/assign:pixel0 {lead}
Determine tick rotation in display coordinates and compare to
the normal angle in display coordinates.

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:not isinstance(self.frame, RectangularFrame1D)/assign:pixel1~1 {lead}
Advance 2 pixels in figure coordinates

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:not isinstance(self.frame, RectangularFrame1D)/assign:pixel2~1 {lead}
Advance 2 pixels in figure coordinates

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:not isinstance(self.frame, RectangularFrame1D)/assign:dx, dy {lead}
Rotate by 90 degrees

## CoordinateHelper._update_ticks#for:axis, spine in frame.items()/if:not isinstance(self.frame, RectangularFrame1D)/if:self.coord_type == "longitude"/assign:dx {lead}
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

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/with:np.errstate(invalid="ignore") {lead}
Find steps where a tick is present. We have to check
separately for the case where the tick falls exactly on the
frame points, otherwise we'll get two matches, one for w1 and
one for w2.

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/if:t - w2[-1] == 0 {lead}
But we also need to check for intersection with the last w2

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections {lead}
Loop over ticks, and find exact pixel coordinates by linear
interpolation

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections/if:np.allclose(w1[imin], w2[imin], rtol=1.0e-13, atol=1.0e-13)/continue {trail}
tick is exactly aligned with frame

## CoordinateHelper._compute_ticks#for:t in tick_world_coordinates_values/for:imin in intersections/if:ticks == "major"/call:self.lblinfo.append {lead}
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
        

## CoordinateHelper._update_grid_lines#param:self {post}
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

## CoordinateHelper.add_tickable_gridline {doc}

        Define a gridline that can be used for ticks and labels.

        This gridline is not itself drawn, but instead can be specified in calls to
        methods such as
        :meth:`~astropy.visualization.wcsaxes.coordinate_helpers.CoordinateHelper.set_ticklabel_position`
        for drawing ticks and labels.  Since the gridline has a constant value in this
        coordinate, and thus would not have any ticks or labels for the same coordinate,
        the call to
        :meth:`~astropy.visualization.wcsaxes.coordinate_helpers.CoordinateHelper.set_ticklabel_position`
        would typically be made on the complementary coordinate.

        Parameters
        ----------
        name : str
            The name for the gridline, usually a single character, but can be longer
        constant : `~astropy.units.Quantity`
            The constant coordinate value of the gridline

        Notes
        -----
        A limitation is that the tickable part of the gridline must be contiguous.  If
        the gridline consists of more than one disconnected segment within the plot
        extent, only one of those segments will be made tickable.
        

## CoordinateHelper.add_tickable_gridline#assign:xy_world {lead}
See comment in _update_grid_lines() about a WCS with more than 2 axes

## CoordinateHelper.add_tickable_gridline#if:self.parent_map[1 - self.coord_index].coord_type == "longitude" {lead}
If the complementary coordinate is longitude, we attempt to close the gridline
If such closure is a discontinuity, it will be filtered out later

## CoordinateHelper.add_tickable_gridline#assign:pixel {lead}
Transform line to pixel coordinates

## CoordinateHelper.add_tickable_gridline#assign:xy_world_round {lead}
Create round-tripped values for checking

## CoordinateHelper.add_tickable_gridline#assign:gridline {lead}
Get the path of the gridline, which masks hidden parts

## CoordinateHelper.add_tickable_gridline.data_for_spine#assign:xmin, xmax {lead}
Retain the parts of the gridline within the rectangular plot bounds.
We ought to use the potentially non-rectangular plot frame, but
calculating that patch requires updating all spines first, which is a
catch-22.

## CoordinateHelper.add_tickable_gridline.data_for_spine#assign:lineto {lead~1}
We isolate the last segment (the last run of LINETOs), which must be preceded
by at least one MOVETO and may be succeeded by MOVETOs.
We have to account for longitude wrapping as well.

## CoordinateHelper.add_tickable_gridline.data_for_spine#assign:lineto {lead~2}
Bail out if there is no visible segment

## CoordinateHelper.add_tickable_gridline.data_for_spine#assign:last_segment {lead}
Find the start of the last segment (the last MOVETO before the LINETOs)

## CoordinateHelper.add_tickable_gridline.data_for_spine#if:vertices[0, 0] == vertices[-1, 0] and vertices[0, 1] == vertices[-1, 1] {lead}
Double the gridline if it is closed (i.e., spans all longitudes)

## CoordinateHelper.add_tickable_gridline.data_for_spine#assign:moveto {lead}
Stop the last segment before any trailing MOVETOs

## CoordinateHelper._update_grid_contour#assign:tick_world_coordinates_values {lead}
tick_world_coordinates is a Quantities array and we only needs its values

## CoordinateHelper._update_grid_contour#if:self.coord_type == "longitude"/assign:mid {lead}
Find biggest gap in tick_world_coordinates and wrap in middle
For now just assume spacing is equal, so any mid-point will do

## CoordinateHelper._update_grid_contour#if:self.coord_type == "longitude"/with:np.errstate(invalid="ignore") {lead}
Replace wraps by NaN

## CoordinateHelper.tick_params {doc}

        Method to set the tick and tick label parameters in the same way as the
        :meth:`~matplotlib.axes.Axes.tick_params` method in Matplotlib.

        This is provided for convenience, but the recommended API is to use
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticks`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticklabel`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticks_position`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticklabel_position`,
        and :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.grid`.

        Parameters
        ----------
        which : {'both', 'major', 'minor'}, optional
            Which ticks to apply the settings to. By default, setting are
            applied to both major and minor ticks. Note that if ``'minor'`` is
            specified, only the length of the ticks can be set currently.
        direction : {'in', 'out'}, optional
            Puts ticks inside the axes, or outside the axes.
        length : float, optional
            Tick length in points.
        width : float, optional
            Tick width in points.
        color : color, optional
            Tick color (accepts any valid Matplotlib color)
        pad : float, optional
            Distance in points between tick and label.
        labelsize : float or str, optional
            Tick label font size in points or as a string (e.g., 'large').
        labelcolor : color, optional
            Tick label color (accepts any valid Matplotlib color)
        colors : color, optional
            Changes the tick color and the label color to the same value
             (accepts any valid Matplotlib color).
        bottom, top, left, right : bool, optional
            Where to draw the ticks. Note that this will not work correctly if
            the frame is not rectangular.
        labelbottom, labeltop, labelleft, labelright : bool, optional
            Where to draw the tick labels. Note that this will not work
            correctly if the frame is not rectangular.
        grid_color : color, optional
            The color of the grid lines (accepts any valid Matplotlib color).
        grid_alpha : float, optional
            Transparency of grid lines: 0 (transparent) to 1 (opaque).
        grid_linewidth : float, optional
            Width of grid lines in points.
        grid_linestyle : str, optional
            The style of the grid lines (accepts any valid Matplotlib line
            style).
        

## CoordinateHelper.tick_params#param:self {post}
First do some sanity checking on the keyword arguments

## CoordinateHelper.tick_params#if:"colors" in kwargs {lead}
colors= is a fallback default for color and labelcolor

## CoordinateHelper.tick_params#if:which == "minor" {lead}
The only property that can be set *specifically* for minor ticks is
the length. In future we could consider having a separate Ticks instance
for minor ticks so that e.g. the color can be set separately.

## CoordinateHelper.tick_params#call:self.set_ticks {lead~1}
At this point, we can now ignore the 'which' argument.

## CoordinateHelper.tick_params#call:self.set_ticks {lead~2}
Set the tick arguments

## CoordinateHelper.tick_params#assign:position~1 {lead}
Set the tick position

## CoordinateHelper.tick_params#call:self.set_ticklabel {lead}
Set the tick label arguments.

## CoordinateHelper.tick_params#assign:position~2 {lead}
Set the tick label position

## CoordinateHelper.tick_params#if:"grid_color" in kwargs {lead}
And the grid settings
