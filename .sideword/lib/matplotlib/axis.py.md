---
style: numpy
---

## <module> {doc}

Classes for the ticks and x and y axis.


## _line_AI {lead}
This list is being used for compatibility with Axes.grid, which
allows all Line2D kwargs.

## Tick {doc}

    Abstract base class for the axis ticks, grid lines and labels.

    Ticks mark a position on an Axis. They contain two lines as markers and
    two labels; one each for the bottom and top positions (in case of an
    `.XAxis`) or for the left and right positions (in case of a `.YAxis`).

    Attributes
    ----------
    tick1line : `.Line2D`
        The left/bottom tick marker.
    tick2line : `.Line2D`
        The right/top tick marker.
    gridline : `.Line2D`
        The grid line associated with the label position.
    label1 : `.Text`
        The left/bottom tick label.
    label2 : `.Text`
        The right/top tick label.

    

## Tick.__init__#param:size {trail}
points

## Tick.__init__#param:gridOn {trail}
defaults to axes.grid depending on

## Tick.__init__#param:gridOn {post}
axes.grid.which

## Tick.__init__#param:kw {trail}
Other Line2D kwargs applied to gridlines.

## Tick.__init__ {doc}

        bbox is the Bound2D bounding box in display coords of the Axes
        loc is the tick location in data coords
        size is the tick size in points
        

## Tick.apply_tickdir {doc}
Calculate self._pad and self._tickmarkers.

## Tick.get_tick_padding {doc}
Get the length of the tick outside of the axes.

## Tick.set_clip_path#call:martist.Artist.set_clip_path {lead}
docstring inherited

## Tick.contains {doc}

        Test whether the mouse event occurred in the Tick marks.

        This function always returns false.  It is more useful to test if the
        axis as a whole contains the mouse rather than the set of tick marks.
        

## Tick.set_pad {doc}

        Set the tick label pad in points

        Parameters
        ----------
        val : float
        

## Tick.get_pad {doc}
Get the value of the tick label pad in points

## Tick._get_text1 {doc}
Get the default Text 1 instance

## Tick._get_text2 {doc}
Get the default Text 2 instance

## Tick._get_tick1line {doc}
Get the default line2D instance for tick1

## Tick._get_tick2line {doc}
Get the default line2D instance for tick2

## Tick._get_gridline {doc}
Get the default grid Line2d instance for this tick

## Tick.get_loc {doc}
Return the tick location (data coords) as a scalar

## Tick.set_label1 {doc}

        Set the label1 text.

        Parameters
        ----------
        s : str
        

## Tick.set_label2 {doc}

        Set the label2 text.

        Parameters
        ----------
        s : str
        

## Tick.get_view_interval {doc}
return the view Interval instance for the axis this tick is ticking

## Tick._apply_params#if:any(k in kw for k in ['size', 'width', 'pad', 'tickdir'])/assign:self._width {lead}
Width could be handled outside this block, but it is
convenient to leave it here.

## Tick._apply_params#if:any(k in kw for k in ['size', 'width', 'pad', 'tickdir'])/call:self.apply_tickdir {lead}
apply_tickdir uses _size and _base_pad to make _pad,
and also makes _tickmarkers.

## Tick._apply_params#if:any(k in kw for k in ['size', 'width', 'pad', 'tickdir'])/assign:trans~1 {lead}
_get_text1_transform uses _pad from apply_tickdir.

## Tick._apply_params#for:k, v in label_kw.items()/assign:v {lead}
for labelsize the text objects covert str ('small')
-> points. grab the integer from the `Text` object
instead of saving the string representation

## Tick.update_position {doc}
Set the location of tick in data coords with scalar *loc*

## XTick {doc}

    Contains all the Artists needed to make an x tick - the tick line,
    the label text and the grid line
    

## XTick._get_text1 {doc}
Get the default Text instance

## XTick._get_text1#assign:trans, vert, horiz {lead}
the y loc is 3 points below the min of y axis
get the affine as an a,b,c,d,tx,ty list
x in data coords, y in axes coords

## XTick._get_text2 {doc}
Get the default Text 2 instance

## XTick._get_text2#assign:trans, vert, horiz {lead}
x in data coords, y in axes coords

## XTick._get_tick1line {doc}
Get the default line2D instance

## XTick._get_tick1line#assign:l {lead}
x in data coords, y in axes coords

## XTick._get_tick2line {doc}
Get the default line2D instance

## XTick._get_tick2line#assign:l {lead}
x in data coords, y in axes coords

## XTick._get_gridline {doc}
Get the default line2D instance

## XTick._get_gridline#assign:l {lead}
x in data coords, y in axes coords

## XTick.update_position {doc}
Set the location of tick in data coords with scalar *loc*.

## XTick.get_view_interval#return {lead}
docstring inherited

## YTick {doc}

    Contains all the Artists needed to make a Y tick - the tick line,
    the label text and the grid line
    

## YTick._get_text1 {lead}
how far from the y axis line the right of the ticklabel are

## YTick._get_text1 {doc}
Get the default Text instance

## YTick._get_text1#assign:trans, vert, horiz {lead}
x in axes coords, y in data coords

## YTick._get_text2 {doc}
Get the default Text instance

## YTick._get_text2#assign:trans, vert, horiz {lead}
x in axes coords, y in data coords

## YTick._get_tick1line {doc}
Get the default line2D instance

## YTick._get_tick1line#param:self {post}
x in axes coords, y in data coords

## YTick._get_tick2line {doc}
Get the default line2D instance

## YTick._get_tick2line#assign:l {lead}
x in axes coords, y in data coords

## YTick._get_gridline {doc}
Get the default line2D instance

## YTick._get_gridline#assign:l {lead}
x in axes coords, y in data coords

## YTick.update_position {doc}
Set the location of tick in data coords with scalar *loc*.

## YTick.get_view_interval {doc}
Return the Interval instance for this axis view limits.

## Ticker {doc}

    A container for the objects defining tick position and format.

    Attributes
    ----------
    locator : `matplotlib.ticker.Locator` subclass
        Determines the positions of the ticks.
    formatter : `matplotlib.ticker.Formatter` subclass
        Determines the format of the tick labels.
    

## _LazyTickList {doc}

    A descriptor for lazy instantiation of tick lists.

    See comment above definition of the ``majorTicks`` and ``minorTicks``
    attributes.
    

## _LazyTickList.__get__#if:instance is None/else/if:self._major {lead}
instance._get_tick() can itself try to access the majorTicks
attribute (e.g. in certain projection classes which override
e.g. get_xaxis_text1_transform).  In order to avoid infinite
recursion, first set the majorTicks on the instance to an empty
list, then create the tick and append it.

## Axis {doc}

    Base class for `.XAxis` and `.YAxis`.

    Attributes
    ----------
    isDefault_label : bool

    axes : `matplotlib.axes.Axes`
        The `~.axes.Axes` to which the Axis belongs.
    major : `matplotlib.axis.Ticker`
        Determines the major tick positions and their label format.
    minor : `matplotlib.axis.Ticker`
        Determines the minor tick positions and their label format.
    callbacks : `matplotlib.cbook.CallbackRegistry`

    label : `.Text`
        The axis label.
    labelpad : float
        The distance between the axis label and the tick labels.
        Defaults to :rc:`axes.labelpad` = 4.
    offsetText : `.Text`
        A `.Text` object containing the data offset of the ticks (if any).
    pickradius : float
        The acceptance radius for containment tests. See also `.Axis.contains`.
    majorTicks : list of `.Tick`
        The major ticks.
    minorTicks : list of `.Tick`
        The minor ticks.
    

## Axis.__init__ {doc}

        Parameters
        ----------
        axes : `matplotlib.axes.Axes`
            The `~.axes.Axes` to which the created Axis belongs.
        pickradius : float
            The acceptance radius for containment tests. See also
            `.Axis.contains`.
        

## Axis._major_tick_kw {lead}
Initialize here for testing; later add API

## Axis.majorTicks {lead}
During initialization, Axis objects often create ticks that are later
unused; this turns out to be a very slow step.  Instead, use a custom
descriptor to make the tick lists lazy and instantiate them as needed.

## Axis.set_label_coords {doc}

        Set the coordinates of the label.

        By default, the x coordinate of the y label is determined by the tick
        label bounding boxes, but this can lead to poor alignment of multiple
        ylabels if there are multiple axes.  Ditto for the y coordinate of
        the x label.

        You can also specify the coordinate system of the label with
        the transform.  If None, the default coordinate system will be
        the axes coordinate system (0,0) is (left,bottom), (0.5, 0.5)
        is middle, etc
        

## Axis.cla {doc}
clear the current axis

## Axis.cla#call:self.label.set_text/arg:'' {trail}
self.set_label_text would change isDefault_

## Axis.cla#assign:self.callbacks {lead}
Clear the callback registry for this axis, or it may "leak"

## Axis._gridOnMajor {lead}
whether the grids are on

## Axis.reset_ticks {doc}

        Re-initialize the major and minor Tick lists.

        Each list starts with a single fresh Tick.
        

## Axis.reset_ticks#try~1 {lead}
Restore the lazy tick lists.

## Axis.set_tick_params {doc}

        Set appearance parameters for ticks, ticklabels, and gridlines.

        For documentation of keyword arguments, see
        :meth:`matplotlib.axes.Axes.tick_params`.
        

## Axis.set_tick_params#for:d in dicts {lead}
this stashes the parameter changes so any new ticks will
automatically get them

## Axis.set_tick_params#if:reset/else/if:which == 'major' or which == 'both' {lead}
apply the new kwargs to the existing ticks

## Axis.set_tick_params#if:reset/else/if:'labelcolor' in kwtrans {lead}
special-case label color to also apply to the offset
text

## Axis._translate_tick_kw#assign:kwkeys {lead}
The following lists may be moved to a more accessible location.

## Axis._translate_tick_kw#for:key in kw {lead}
Maybe move the checking up to the caller of this method.

## Axis.get_view_interval {doc}
Return the Interval instance for this axis view limits.

## Axis.set_view_interval {doc}

        Set the axis view limits.  This method is for internal use; Matplotlib
        users should typically use e.g. `~Axes.set_xlim` and `~Axes.set_ylim`.

        If *ignore* is False (the default), this method will never reduce the
        preexisting view limits, only expand them if *vmin* or *vmax* are not
        within them.  Moreover, the order of *vmin* and *vmax* does not matter;
        the orientation of the axis will not change.

        If *ignore* is True, the view limits will be set exactly to ``(vmin,
        vmax)`` in that order.
        

## Axis.get_data_interval {doc}
Return the Interval instance for this axis data limits.

## Axis.set_data_interval {doc}

        Set the axis data limits.  This method is for internal use.

        If *ignore* is False (the default), this method will never reduce the
        preexisting data limits, only expand them if *vmin* or *vmax* are not
        within them.  Moreover, the order of *vmin* and *vmax* does not matter;
        the orientation of the axis will not change.

        If *ignore* is True, the data limits will be set exactly to ``(vmin,
        vmax)`` in that order.
        

## Axis.get_inverted {doc}

        Return whether the axis is oriented in the "inverse" direction.

        The "normal" direction is increasing to the right for the x-axis and to
        the top for the y-axis; the "inverse" direction is increasing to the
        left for the x-axis and to the bottom for the y-axis.
        

## Axis.set_inverted {doc}

        Set whether the axis is oriented in the "inverse" direction.

        The "normal" direction is increasing to the right for the x-axis and to
        the top for the y-axis; the "inverse" direction is increasing to the
        left for the x-axis and to the bottom for the y-axis.
        

## Axis.set_default_intervals {doc}

        Set the default limits for the axis data and view interval if they
        have not been not mutated yet.
        

## Axis.set_default_intervals {post}
this is mainly in support of custom object plotting.  For
example, if someone passes in a datetime object, we do not
know automagically how to set the default min/max of the
data and view limits.  The unit conversion AxisInfo
interface provides a hook for custom types to register
default limits through the AxisInfo.default_limits
attribute, and the derived code below will check for that
and use it if is available (else just use 0..1)

## Axis.iter_ticks {doc}

        Yield ``(Tick, location, label)`` tuples for major and minor ticks.
        

## Axis.get_ticklabel_extents {doc}

        Get the extents of the tick labels on either side
        of the axes.
        

## Axis.set_smart_bounds {doc}
Set the axis to have smart bounds.

## Axis.get_smart_bounds {doc}
Return whether the axis has smart bounds.

## Axis._update_ticks {doc}

        Update ticks (position and labels) using the current data interval of
        the axes.  Return the list of ticks that will be drawn.
        

## Axis._update_ticks#if:self._smart_bounds and ticks/assign:data_low, data_high {lead}
handle inverted limits

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_low <= view_low/assign:ilow {lead}
data extends beyond view, take view as limit

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_low <= view_low/else/assign:good_locs {lead}
data stops within view, take best tick

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_low <= view_low/else/if:len(good_locs)/assign:ilow {lead}
last tick prior or equal to first data point

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_low <= view_low/else/if:len(good_locs)/else/assign:ilow {lead}
No ticks (why not?), take first tick

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_high >= view_high/assign:ihigh {lead}
data extends beyond view, take view as limit

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_high >= view_high/else/assign:good_locs {lead}
data stops within view, take best tick

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_high >= view_high/else/if:len(good_locs)/assign:ihigh {lead}
first tick after or equal to last data point

## Axis._update_ticks#if:self._smart_bounds and ticks/if:data_high >= view_high/else/if:len(good_locs)/else/assign:ihigh {lead}
No ticks (why not?), take last tick

## Axis._update_ticks#for:tick in ticks/try/except:AssertionError/pass {lead}
transforms.transform doesn't allow masked values but
some scales might make them, so we need this try/except.

## Axis._get_tick_bboxes {doc}
Return lists of bboxes for ticks' label1's and label2's.

## Axis.get_tightbbox {doc}

        Return a bounding box that encloses the axis. It only accounts
        tick labels, axis label, and offsetText.
        

## Axis.get_tightbbox#assign:ticklabelBoxes, ticklabelBoxes2 {lead}
go back to just this axis's tick labels

## Axis.draw {doc}
Draw the axis lines, grid lines, tick lines and labels

## Axis.draw#call:self._update_label_position {lead}
scale up the axis label box to also find the neighbors, not
just the tick labels that actually overlap note we need a
*copy* of the axis label box because we don't wan't to scale
the actual bbox

## Axis.get_gridlines {doc}
Return the grid lines as a list of Line2D instance

## Axis.get_label {doc}
Return the axis label as a Text instance

## Axis.get_offset_text {doc}
Return the axis offsetText as a Text instance

## Axis.get_pickradius {doc}
Return the depth of the axis used by the picker

## Axis.get_majorticklabels {doc}
Return a list of Text instances for the major ticklabels.

## Axis.get_minorticklabels {doc}
Return a list of Text instances for the minor ticklabels.

## Axis.get_ticklabels {doc}

        Get the tick labels as a list of `~matplotlib.text.Text` instances.

        Parameters
        ----------
        minor : bool
           If True return the minor ticklabels,
           else return the major ticklabels

        which : None, ('minor', 'major', 'both')
           Overrides `minor`.

           Selects which ticklabels to return

        Returns
        -------
        ret : list
           List of `~matplotlib.text.Text` instances.
        

## Axis.get_majorticklines {doc}
Return the major tick lines as a list of Line2D instances

## Axis.get_minorticklines {doc}
Return the minor tick lines as a list of Line2D instances

## Axis.get_ticklines {doc}
Return the tick lines as a list of Line2D instances

## Axis.get_majorticklocs {doc}
Get the array of major tick locations in data coordinates.

## Axis.get_minorticklocs {doc}
Get the array of minor tick locations in data coordinates.

## Axis.get_minorticklocs#assign:major_locs {lead}
Remove minor ticks duplicating major ticks.

## Axis.get_minorticklocs#assign:tol {lead}
Use the transformed view limits as scale.  1e-5 is the default rtol
for np.isclose.

## Axis.get_ticklocs {doc}
Get the array of tick locations in data coordinates.

## Axis.get_ticks_direction {doc}

        Get the tick directions as a numpy array

        Parameters
        ----------
        minor : boolean
            True to return the minor tick directions,
            False to return the major tick directions,
            Default is False

        Returns
        -------
        numpy array of tick directions
        

## Axis._get_tick {doc}
return the default tick instance

## Axis._copy_tick_props {doc}
Copy the props from src tick to dest tick

## Axis.get_label_text {doc}
Get the text of the label

## Axis.get_major_locator {doc}
Get the locator of the major ticker

## Axis.get_minor_locator {doc}
Get the locator of the minor ticker

## Axis.get_major_formatter {doc}
Get the formatter of the major ticker

## Axis.get_minor_formatter {doc}
Get the formatter of the minor ticker

## Axis.get_major_ticks {doc}
Get the tick instances; grow as necessary.

## Axis.get_major_ticks#while:len(self.majorTicks) < numticks/assign:tick {lead}
Update the new tick label properties from the old.

## Axis.get_minor_ticks {doc}
Get the minor tick instances; grow as necessary.

## Axis.get_minor_ticks#while:len(self.minorTicks) < numticks/assign:tick {lead}
Update the new tick label properties from the old.

## Axis.grid {doc}

        Configure the grid lines.

        Parameters
        ----------
        b : bool or None
            Whether to show the grid lines. If any *kwargs* are supplied,
            it is assumed you want the grid on and *b* will be set to True.

            If *b* is *None* and there are no *kwargs*, this toggles the
            visibility of the lines.

        which : {'major', 'minor', 'both'}
            The grid lines to apply the changes on.

        **kwargs : `.Line2D` properties
            Define the line properties of the grid, e.g.::

                grid(color='r', linestyle='-', linewidth=2)

        

## Axis.grid#if:len(kwargs)/if:not b and b is not None {trail}
something false-like but not None

## Axis.update_units {doc}

        introspect *data* for units converter and update the
        axis.converter instance if necessary. Return *True*
        if *data* is registered for unit conversion.
        

## Axis._update_axisinfo {doc}

        check the axis converter for the stored units to see if the
        axis info needs to be updated
        

## Axis.convert_units#if:munits.ConversionInterface.is_numlike(x) {lead}
If x is already a number, doesn't need converting

## Axis.set_units {doc}

        Set the units for axis.

        Parameters
        ----------
        u : units tag
        

## Axis.get_units {doc}
Return the units for axis.

## Axis.set_label_text {doc}

        Set the text value of the axis label.

        Parameters
        ----------
        label : str
            Text string.
        fontdict : dict
            Text properties.
        **kwargs
            Merged into fontdict.
        

## Axis.set_major_formatter {doc}

        Set the formatter of the major ticker.

        Parameters
        ----------
        formatter : `~matplotlib.ticker.Formatter`
        

## Axis.set_minor_formatter {doc}

        Set the formatter of the minor ticker.

        Parameters
        ----------
        formatter : `~matplotlib.ticker.Formatter`
        

## Axis.set_major_locator {doc}

        Set the locator of the major ticker.

        Parameters
        ----------
        locator : `~matplotlib.ticker.Locator`
        

## Axis.set_minor_locator {doc}

        Set the locator of the minor ticker.

        Parameters
        ----------
        locator : `~matplotlib.ticker.Locator`
        

## Axis.set_pickradius {doc}

        Set the depth of the axis used by the picker.

        Parameters
        ----------
        pickradius :  float
        

## Axis.set_ticklabels {doc}

        Set the text values of the tick labels.

        Parameters
        ----------
        ticklabels : sequence of str or of `Text`\s
            List of texts for tick labels; must include values for non-visible
            labels.
        minor : bool
            If True, set minor ticks instead of major ticks.
        **kwargs
            Text properties.

        Returns
        -------
        labels : list of `Text`\s
            For each tick, includes ``tick.label1`` if it is visible, then
            ``tick.label2`` if it is visible, in that order.
        

## Axis.set_ticklabels#for:t in ticklabels/try {lead}
try calling get_text() to check whether it is Text object
if it is Text, get label content

## Axis.set_ticklabels#for:t in ticklabels/try/except:AttributeError {lead}
otherwise add the label to the list directly

## Axis.set_ticklabels#assign:ticklabels {lead}
replace the ticklabels list with the processed one

## Axis.set_ticklabels#for:tick_label, tick in zip(ticklabels, ticks)/call:tick.label1.set_text {lead}
deal with label1

## Axis.set_ticklabels#for:tick_label, tick in zip(ticklabels, ticks)/call:tick.label2.set_text {lead}
deal with label2

## Axis.set_ticklabels#for:tick_label, tick in zip(ticklabels, ticks)/if:tick.label1.get_visible() {lead}
only return visible tick labels

## Axis.set_ticks {doc}

        Set the locations of the tick marks from sequence ticks

        Parameters
        ----------
        ticks : sequence of floats
        minor : bool
        

## Axis.set_ticks#assign:ticks {lead}
XXX if the user changes units, the information will be lost here

## Axis._get_tick_boxes_siblings {doc}

        Get the bounding boxes for this `.axis` and its siblings
        as set by `.Figure.align_xlabels` or  `.Figure.align_ylablels`.

        By default it just gets bboxes for self.
        

## Axis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine.
        

## Axis._update_offset_text_position {doc}

        Update the offset text position based on the sequence of bounding
        boxes of all the ticklabels.
        

## Axis.pan {doc}
Pan by *numsteps* (can be positive or negative).

## Axis.zoom {doc}
Zoom in/out on axis; if *direction* is >0 zoom in, else zoom out.

## Axis.axis_date {doc}

        Sets up axis ticks and labels treating data along this axis as dates.

        Parameters
        ----------
        tz : tzinfo or str or None
            The timezone used to create date labels.
        

## Axis.axis_date#if:isinstance(tz, str) {lead}
By providing a sample datetime instance with the desired timezone,
the registered converter can be selected, and the "units" attribute,
which is the timezone, can be set.

## Axis.get_tick_space {doc}
Return the estimated number of ticks that can fit on the axis.

## Axis.get_tick_space#raise:NotImplementedError {lead}
Must be overridden in the subclass

## Axis._get_ticks_position {doc}

        Helper for `XAxis.get_ticks_position` and `YAxis.get_ticks_position`.

        Check the visibility of tick1line, label1, tick2line, and label2 on
        the first major and the first minor ticks, and return

        - 1 if only tick1line and label1 are visible (which corresponds to
          "bottom" for the x-axis and "left" for the y-axis);
        - 2 if only tick2line and label2 are visible (which corresponds to
          "top" for the x-axis and "right" for the y-axis);
        - "default" if only tick1line, tick2line and label1 are visible;
        - "unknown" otherwise.
        

## Axis.get_label_position {doc}

        Return the label position (top or bottom)
        

## Axis.set_label_position {doc}

        Set the label position (top or bottom)

        Parameters
        ----------
        position : {'top', 'bottom'}
        

## _make_getset_interval {doc}

    Helper to generate ``get_{data,view}_interval`` and
    ``set_{data,view}_interval`` implementations.
    

## _make_getset_interval.getter#return {lead}
docstring inherited.

## _make_getset_interval.setter#if:ignore {lead}
docstring inherited.

## XAxis.contains {doc}
Test whether the mouse event occurred in the x axis.
        

## XAxis._get_label#assign:label {lead}
x in axes coords, y in display coords (to be updated at draw
time by _update_label_positions)

## XAxis._get_offset_text#assign:offsetText {lead}
x in axes coords, y in display coords (to be updated at draw time)

## XAxis.set_label_position {doc}

        Set the label position (top or bottom)

        Parameters
        ----------
        position : {'top', 'bottom'}
        

## XAxis._get_tick_boxes_siblings {doc}

        Get the bounding boxes for this `.axis` and its siblings
        as set by `.Figure.align_xlabels` or  `.Figure.align_ylablels`.

        By default it just gets bboxes for self.
        

## XAxis._get_tick_boxes_siblings#assign:grp {lead}
get the Grouper that keeps track of x-label groups for this figure

## XAxis._get_tick_boxes_siblings#for:nn, axx in enumerate(grp.get_siblings(self.axes)) {lead}
if we want to align labels from other axes:

## XAxis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine
        

## XAxis._update_label_position#assign:bboxes, bboxes2 {lead}
get bounding boxes for this axis and any siblings
that have been set by `fig.align_xlabels()`

## XAxis._update_label_position#if:self.label_position == 'bottom'/try/except:KeyError/assign:spinebbox {lead}
use axes if spine doesn't exist

## XAxis._update_label_position#if:self.label_position == 'bottom'/else/try/except:KeyError/assign:spinebbox {lead}
use axes if spine doesn't exist

## XAxis._update_offset_text_position {doc}

        Update the offset_text position based on the sequence of bounding
        boxes of all the ticklabels
        

## XAxis.get_text_heights {doc}

        Returns the amount of space one should reserve for text
        above and below the axes.  Returns a tuple (above, below)
        

## XAxis.get_text_heights#assign:padPixels {lead}
MGDTODO: Need a better way to get the pad

## XAxis.set_ticks_position {doc}

        Set the ticks position (top, bottom, both, default or none)
        both sets the ticks to appear on both positions, but does not
        change the tick labels.  'default' resets the tick positions to
        the default: ticks on both positions, labels at bottom.  'none'
        can be used if you don't want any ticks. 'none' and 'both'
        affect only the ticks, not the labels.

        Parameters
        ----------
        position : {'top', 'bottom', 'both', 'default', 'none'}
        

## XAxis.tick_top {doc}

        Move ticks and ticklabels (if present) to the top of the axes.
        

## XAxis.tick_top#call:self.set_tick_params {lead}
If labels were turned off before this was called, leave them off.

## XAxis.tick_bottom {doc}

        Move ticks and ticklabels (if present) to the bottom of the axes.
        

## XAxis.tick_bottom#call:self.set_tick_params {lead}
If labels were turned off before this was called, leave them off.

## XAxis.get_ticks_position {doc}

        Return the ticks position ("top", "bottom", "default", or "unknown").
        

## XAxis.set_default_intervals#assign:xmin, xmax {lead}
docstring inherited

## XAxis.get_tick_space#assign:size {lead}
There is a heuristic here that the aspect ratio of tick text
is no more than 3:1

## YAxis.contains {doc}
Test whether the mouse event occurred in the y axis.

        Returns *True* | *False*
        

## YAxis._get_label#assign:label {lead}
x in display coords (updated by _update_label_position)
y in axes coords

## YAxis._get_label#assign:label/arg:fontproperties {lead}
todo: get the label position

## YAxis._get_offset_text#assign:offsetText {lead}
x in display coords, y in axes coords (to be updated at draw time)

## YAxis.set_label_position {doc}

        Set the label position (left or right)

        Parameters
        ----------
        position : {'left', 'right'}
        

## YAxis._get_tick_boxes_siblings {doc}

        Get the bounding boxes for this `.axis` and its siblings
        as set by `.Figure.align_xlabels` or  `.Figure.align_ylablels`.

        By default it just gets bboxes for self.
        

## YAxis._get_tick_boxes_siblings#assign:grp {lead}
get the Grouper that keeps track of y-label groups for this figure

## YAxis._get_tick_boxes_siblings#for:axx in grp.get_siblings(self.axes) {lead}
if we want to align labels from other axes:

## YAxis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine
        

## YAxis._update_label_position#assign:bboxes, bboxes2 {lead}
get bounding boxes for this axis and any siblings
that have been set by `fig.align_ylabels()`

## YAxis._update_label_position#if:self.label_position == 'left'/try/except:KeyError/assign:spinebbox {lead}
use axes if spine doesn't exist

## YAxis._update_label_position#if:self.label_position == 'left'/else/try/except:KeyError/assign:spinebbox {lead}
use axes if spine doesn't exist

## YAxis._update_offset_text_position {doc}

        Update the offset_text position based on the sequence of bounding
        boxes of all the ticklabels
        

## YAxis.set_offset_position {doc}

        Parameters
        ----------
        position : {'left', 'right'}
        

## YAxis.get_text_widths#assign:padPixels {lead}
MGDTODO: Need a better way to get the pad

## YAxis.set_ticks_position {doc}

        Set the ticks position (left, right, both, default or none)
        'both' sets the ticks to appear on both positions, but does not
        change the tick labels.  'default' resets the tick positions to
        the default: ticks on both positions, labels at left.  'none'
        can be used if you don't want any ticks. 'none' and 'both'
        affect only the ticks, not the labels.

        Parameters
        ----------
        position : {'left', 'right', 'both', 'default', 'none'}
        

## YAxis.tick_right {doc}

        Move ticks and ticklabels (if present) to the right of the axes.
        

## YAxis.tick_right#call:self.set_tick_params {lead}
if labels were turned off before this was called
leave them off

## YAxis.tick_left {doc}

        Move ticks and ticklabels (if present) to the left of the axes.
        

## YAxis.tick_left#call:self.set_tick_params {lead}
if labels were turned off before this was called
leave them off

## YAxis.get_ticks_position {doc}

        Return the ticks position ("left", "right", "default", or "unknown").
        

## YAxis.set_default_intervals#assign:ymin, ymax {lead}
docstring inherited

## YAxis.get_tick_space#assign:size {lead}
Having a spacing of at least 2 just looks good.
