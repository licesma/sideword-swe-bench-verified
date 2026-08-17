---
style: numpy
---

## <module> {doc}

Classes for the ticks and x- and y-axis.


## _line_inspector {lead}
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
defaults to axes.grid depending on axes.grid.which

## Tick.__init__#param:kwargs {trail}
Other Line2D kwargs applied to gridlines.

## Tick.__init__ {doc}

        bbox is the Bound2D bounding box in display coords of the Axes
        loc is the tick location in data coords
        size is the tick size in points
        

## Tick.__init__#if:labelcolor == 'inherit'/assign:labelcolor {lead}
inherit from tick color

## Tick.__init__#if:grid_alpha is None and not mcolors._has_alpha_channel(grid_color)/assign:grid_alpha {lead}
alpha precedence: kwarg > color alpha > rcParams['grid.alpha']
Note: only resolve to rcParams if the color does not have alpha
otherwise `grid(color=(1, 1, 1, 0.5))` would work like
  grid(color=(1, 1, 1, 0.5), alpha=rcParams['grid.alpha'])
so the that the rcParams default would override color alpha.

## Tick._apply_tickdir {doc}
Set tick direction.  Valid values are 'out', 'in', 'inout'.

## Tick._apply_tickdir#if:tickdir is None {lead}
This method is responsible for updating `_pad`, and, in subclasses,
for setting the tick{1,2}line markers as well.  From the user
perspective this should always be called though _apply_params, which
further updates ticklabel positions using the new pads.

## Tick.get_tick_padding {doc}
Get the length of the tick outside of the Axes.

## Tick.set_clip_path#call:super().set_clip_path {lead}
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
Get the value of the tick label pad in points.

## Tick._get_text1 {doc}
Get the default Text 1 instance.

## Tick._get_text2 {doc}
Get the default Text 2 instance.

## Tick._get_tick1line {doc}
Get the default `.Line2D` instance for tick1.

## Tick._get_tick2line {doc}
Get the default `.Line2D` instance for tick2.

## Tick._get_gridline {doc}
Get the default grid `.Line2D` instance for this tick.

## Tick.get_loc {doc}
Return the tick location (data coords) as a scalar.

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
        

## Tick.set_url {doc}

        Set the url of label1 and label2.

        Parameters
        ----------
        url : str
        

## Tick.get_view_interval {doc}

        Return the view limits ``(min, max)`` of the axis the tick belongs to.
        

## Tick._apply_params#if:any(k in kwargs for k in ['size', 'width', 'pad', 'tickdir'])/assign:self._width {lead}
Width could be handled outside this block, but it is
convenient to leave it here.

## Tick._apply_params#if:any(k in kwargs for k in ['size', 'width', 'pad', 'tickdir'])/call:self._apply_tickdir {lead}
_apply_tickdir uses _size and _base_pad to make _pad, and also
sets the ticklines markers.

## Tick._apply_params#if:any(k in kwargs for k in ['size', 'width', 'pad', 'tickdir'])/assign:trans~1 {lead}
_get_text1_transform uses _pad from _apply_tickdir.

## Tick.update_position {doc}
Set the location of tick in data coords with scalar *loc*.

## XTick {doc}

    Contains all the Artists needed to make an x tick - the tick line,
    the label text and the grid line
    

## XTick.__init__#assign:ax {lead}
x in data coords, y in axes coords

## XTick.__init__#assign:trans, va, ha~1 {lead}
the y loc is 3 points below the min of y axis

## XTick._apply_tickdir#call:super()._apply_tickdir {lead}
docstring inherited

## XTick.update_position {doc}
Set the location of tick in data coords with scalar *loc*.

## XTick.get_view_interval#return {lead}
docstring inherited

## YTick {doc}

    Contains all the Artists needed to make a Y tick - the tick line,
    the label text and the grid line
    

## YTick.__init__#assign:ax {lead}
x in axes coords, y in data coords

## YTick.__init__#assign:trans, va, ha~1 {lead}
the y loc is 3 points below the min of y axis

## YTick._apply_tickdir#call:super()._apply_tickdir {lead}
docstring inherited

## YTick.update_position {doc}
Set the location of tick in data coords with scalar *loc*.

## YTick.get_view_interval#return {lead}
docstring inherited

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
    

## Axis._tick_class {lead}
The class used in _get_tick() to create tick instances. Must either be
overwritten in subclasses, or subclasses must reimplement _get_tick().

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

        By default, the x coordinate of the y label and the y coordinate of the
        x label are determined by the tick label bounding boxes, but this can
        lead to poor alignment of multiple labels if there are multiple axes.

        You can also specify the coordinate system of the label with the
        transform.  If None, the default coordinate system will be the axes
        coordinate system: (0, 0) is bottom left, (0.5, 0.5) is center, etc.
        

## Axis.get_scale {doc}
Return this Axis' scale (as a str).

## Axis._set_axes_scale {lead}
This method is directly wrapped by Axes.set_{x,y}scale.

## Axis._set_axes_scale {doc}

        Set this Axis' scale.

        Parameters
        ----------
        value : {"linear", "log", "symlog", "logit", ...} or `.ScaleBase`
            The axis scale type to apply.

        **kwargs
            Different keyword arguments are accepted, depending on the scale.
            See the respective class keyword arguments:

            - `matplotlib.scale.LinearScale`
            - `matplotlib.scale.LogScale`
            - `matplotlib.scale.SymmetricalLogScale`
            - `matplotlib.scale.LogitScale`
            - `matplotlib.scale.FuncScale`

        Notes
        -----
        By default, Matplotlib supports the above-mentioned scales.
        Additionally, custom scales may be registered using
        `matplotlib.scale.register_scale`. These scales can then also
        be used here.
        

## Axis._set_axes_scale#assign:name, {trail}
The axis name.

## Axis._set_axes_scale#if:old_default_lims != new_default_lims/call:self.axes.autoscale_view {lead}
Force autoscaling now, to take advantage of the scale locator's
nonsingular() before it possibly gets swapped out by the user.

## Axis._get_autoscale_on {doc}
Return whether this Axis is autoscaled.

## Axis._set_autoscale_on {doc}

        Set whether this Axis is autoscaled when drawing or by
        `.Axes.autoscale_view`.

        Parameters
        ----------
        b : bool
        

## Axis.clear {doc}

        Clear the axis.

        This resets axis properties to their default values:

        - the label
        - the scale
        - locators, formatters and ticks
        - major and minor grid
        - units
        - registered callbacks
        

## Axis.clear#assign:self.callbacks {lead}
Clear the callback registry for this axis, or it may "leak"

## Axis.clear#assign:self._major_tick_kw['gridOn'] {lead}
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

        See Also
        --------
        .Axis.get_tick_params
            View the current style settings for ticks, ticklabels, and
            gridlines.
        

## Axis.set_tick_params#if:reset {lead}
the kwargs are stored in self._major/minor_tick_kw so that any
future new ticks will automatically get them

## Axis.set_tick_params#if:reset/else/if:'label1On' in kwtrans or 'label2On' in kwtrans {lead}
labelOn and labelcolor also apply to the offset text.

## Axis._translate_tick_params {doc}

        Translate the kwargs supported by `.Axis.set_tick_params` to kwargs
        supported by `.Tick._apply_params`.

        In particular, this maps axis specific names like 'top', 'left'
        to the generic tick1, tick2 logic of the axis. Additionally, there
        are some other name translations.

        Returns a new dict of translated kwargs.

        Note: Use reverse=True to translate from those supported by
        `.Tick._apply_params` back to those supported by
        `.Axis.set_tick_params`.
        

## Axis._translate_tick_params#assign:allowed_keys {lead}
The following lists may be moved to a more accessible location.

## Axis._translate_tick_params#assign:keymap/key:length {lead}
tick_params key -> axis key

## Axis._translate_tick_params#for:key in kw_ {lead}
Maybe move the checking up to the caller of this method.

## Axis.get_view_interval {doc}
Return the ``(min, max)`` view limits of this axis.

## Axis.set_view_interval {doc}

        Set the axis view limits.  This method is for internal use; Matplotlib
        users should typically use e.g. `~.Axes.set_xlim` or `~.Axes.set_ylim`.

        If *ignore* is False (the default), this method will never reduce the
        preexisting view limits, only expand them if *vmin* or *vmax* are not
        within them.  Moreover, the order of *vmin* and *vmax* does not matter;
        the orientation of the axis will not change.

        If *ignore* is True, the view limits will be set exactly to ``(vmin,
        vmax)`` in that order.
        

## Axis.get_data_interval {doc}
Return the ``(min, max)`` data limits of this axis.

## Axis.set_data_interval {doc}

        Set the axis data limits.  This method is for internal use.

        If *ignore* is False (the default), this method will never reduce the
        preexisting data limits, only expand them if *vmin* or *vmax* are not
        within them.  Moreover, the order of *vmin* and *vmax* does not matter;
        the orientation of the axis will not change.

        If *ignore* is True, the data limits will be set exactly to ``(vmin,
        vmax)`` in that order.
        

## Axis.get_inverted {doc}

        Return whether this Axis is oriented in the "inverse" direction.

        The "normal" direction is increasing to the right for the x-axis and to
        the top for the y-axis; the "inverse" direction is increasing to the
        left for the x-axis and to the bottom for the y-axis.
        

## Axis.set_inverted {doc}

        Set whether this Axis is oriented in the "inverse" direction.

        The "normal" direction is increasing to the right for the x-axis and to
        the top for the y-axis; the "inverse" direction is increasing to the
        left for the x-axis and to the bottom for the y-axis.
        

## Axis.set_inverted#call:self._set_lim {lead}
cast to bool to avoid bad interaction between python 3.8 and np.bool_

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
and use it if it's available (else just use 0..1)

## Axis._set_lim {doc}

        Set view limits.

        This method is a helper for the Axes ``set_xlim``, ``set_ylim``, and
        ``set_zlim`` methods.

        Parameters
        ----------
        v0, v1 : float
            The view limits.  (Passing *v0* as a (low, high) pair is not
            supported; normalization must occur in the Axes setters.)
        emit : bool, default: True
            Whether to notify observers of limit change.
        auto : bool or None, default: False
            Whether to turn on autoscaling of the x-axis. True turns on, False
            turns off, None leaves unchanged.
        

## Axis._set_lim#assign:name, {trail}
The axis name.

## Axis._set_lim#if:v0 is None or v1 is None/assign:old0, old1 {lead}
Axes init calls set_xlim(0, 1) before get_xlim() can be called,
so only grab the limits if we really need them.

## Axis._set_lim#if:self.get_scale() == 'log' and (v0 <= 0 or v1 <= 0)/assign:old0, old1 {lead}
Axes init calls set_xlim(0, 1) before get_xlim() can be called,
so only grab the limits if we really need them.

## Axis._set_lim#assign:reverse/arg:v0 > v1 {trail}
explicit cast needed for python3.8+np.bool_.

## Axis._set_lim#for:ax in self.axes._shared_axes[name].get_siblings(self.axes) {lead}
Mark viewlims as no longer stale without triggering an autoscale.

## Axis._set_lim#if:emit/for:other in self.axes._shared_axes[name].get_siblings(self.axes) {lead}
Call all of the other axes that are shared with this one

## Axis.get_ticklabel_extents {doc}
Get the extents of the tick labels on either side of the axes.

## Axis._update_ticks {doc}

        Update ticks (position and labels) using the current data interval of
        the axes.  Return the list of ticks that will be drawn.
        

## Axis._update_ticks#for:tick in ticks/try/except:AssertionError/pass {lead}
transforms.transform doesn't allow masked values but
some scales might make them, so we need this try/except.

## Axis._get_ticklabel_bboxes {doc}
Return lists of bboxes for ticks' label1's and label2's.

## Axis.get_tightbbox {doc}

        Return a bounding box that encloses the axis. It only accounts
        tick labels, axis label, and offsetText.

        If *for_layout_only* is True, then the width of the label (if this
        is an x-axis) or the height of the label (if this is a y-axis) is
        collapsed to near zero.  This allows tight/constrained_layout to ignore
        too-long labels when doing their layout.
        

## Axis.get_tightbbox#assign:tlb1, tlb2 {lead}
go back to just this axis's tick labels

## Axis.get_tightbbox#if:self.label.get_visible() {lead}
take care of label

## Axis.get_tightbbox#if:self.label.get_visible()/if:for_layout_only {lead}
for constrained/tight_layout, we want to ignore the label's
width/height because the adjustments they make can't be improved.
this code collapses the relevant direction

## Axis.draw#param:self {post}
docstring inherited

## Axis.draw#call:self._update_label_position {lead}
Scale up the axis label box to also find the neighbors, not just the
tick labels that actually overlap.  We need a *copy* of the axis
label box because we don't want to scale the actual bbox.

## Axis.get_gridlines {doc}
Return this Axis' grid lines as a list of `.Line2D`\s.

## Axis.get_label {doc}
Return the axis label as a Text instance.

## Axis.get_offset_text {doc}
Return the axis offsetText as a Text instance.

## Axis.get_pickradius {doc}
Return the depth of the axis used by the picker.

## Axis.get_majorticklabels {doc}
Return this Axis' major tick labels, as a list of `~.text.Text`.

## Axis.get_minorticklabels {doc}
Return this Axis' minor tick labels, as a list of `~.text.Text`.

## Axis.get_ticklabels {doc}

        Get this Axis' tick labels.

        Parameters
        ----------
        minor : bool
           Whether to return the minor or the major ticklabels.

        which : None, ('minor', 'major', 'both')
           Overrides *minor*.

           Selects which ticklabels to return

        Returns
        -------
        list of `~matplotlib.text.Text`
        

## Axis.get_majorticklines {doc}
Return this Axis' major tick lines as a list of `.Line2D`\s.

## Axis.get_minorticklines {doc}
Return this Axis' minor tick lines as a list of `.Line2D`\s.

## Axis.get_ticklines {doc}
Return this Axis' tick lines as a list of `.Line2D`\s.

## Axis.get_majorticklocs {doc}
Return this Axis' major tick locations in data coordinates.

## Axis.get_minorticklocs {doc}
Return this Axis' minor tick locations in data coordinates.

## Axis.get_minorticklocs#assign:minor_locs {lead}
Remove minor ticks duplicating major ticks.

## Axis.get_minorticklocs#if:self.remove_overlapping_locs/assign:tol {lead}
Use the transformed view limits as scale.  1e-5 is the default
rtol for np.isclose.

## Axis.get_ticklocs {doc}

        Return this Axis' tick locations in data coordinates.

        The locations are not clipped to the current axis limits and hence
        may contain locations that are not visible in the output.

        Parameters
        ----------
        minor : bool, default: False
            True to return the minor tick directions,
            False to return the major tick directions.

        Returns
        -------
        numpy array of tick locations
        

## Axis.get_ticks_direction {doc}

        Get the tick directions as a numpy array

        Parameters
        ----------
        minor : bool, default: False
            True to return the minor tick directions,
            False to return the major tick directions.

        Returns
        -------
        numpy array of tick directions
        

## Axis._get_tick {doc}
Return the default tick instance.

## Axis._get_tick_label_size {doc}

        Return the text size of tick labels for this Axis.

        This is a convenience function to avoid having to create a `Tick` in
        `.get_tick_space`, since it is expensive.
        

## Axis._copy_tick_props {doc}
Copy the properties from *src* tick to *dest* tick.

## Axis.get_label_text {doc}
Get the text of the label.

## Axis.get_major_locator {doc}
Get the locator of the major ticker.

## Axis.get_minor_locator {doc}
Get the locator of the minor ticker.

## Axis.get_major_formatter {doc}
Get the formatter of the major ticker.

## Axis.get_minor_formatter {doc}
Get the formatter of the minor ticker.

## Axis.get_major_ticks {doc}
Return the list of major `.Tick`\s.

## Axis.get_major_ticks#while:len(self.majorTicks) < numticks/assign:tick {lead}
Update the new tick label properties from the old.

## Axis.get_minor_ticks {doc}
Return the list of minor `.Tick`\s.

## Axis.get_minor_ticks#while:len(self.minorTicks) < numticks/assign:tick {lead}
Update the new tick label properties from the old.

## Axis.grid {doc}

        Configure the grid lines.

        Parameters
        ----------
        visible : bool or None
            Whether to show the grid lines.  If any *kwargs* are supplied, it
            is assumed you want the grid on and *visible* will be set to True.

            If *visible* is *None* and there are no *kwargs*, this toggles the
            visibility of the lines.

        which : {'major', 'minor', 'both'}
            The grid lines to apply the changes on.

        **kwargs : `.Line2D` properties
            Define the line properties of the grid, e.g.::

                grid(color='r', linestyle='-', linewidth=2)
        

## Axis.grid#if:kwargs/if:visible is None/elif:not visible {trail}
something false-like but not None

## Axis.update_units {doc}

        Introspect *data* for units converter and update the
        ``axis.converter`` instance if necessary. Return *True*
        if *data* is registered for unit conversion.
        

## Axis._update_axisinfo {doc}

        Check the axis converter for the stored units to see if the
        axis info needs to be updated.
        

## Axis.have_units {doc}

        Return `True` if units or a converter have been set.
        

## Axis._have_units_and_converter {doc}

        Return `True` if units and a converter have been set.
        

## Axis.convert_units#if:munits._is_natively_supported(x) {lead}
If x is natively supported by Matplotlib, doesn't need converting

## Axis.set_units {doc}

        Set the units for axis.

        Parameters
        ----------
        u : units tag

        Notes
        -----
        The units of any shared axis will also be updated.
        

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

        In addition to a `~matplotlib.ticker.Formatter` instance,
        this also accepts a ``str`` or function.

        For a ``str`` a `~matplotlib.ticker.StrMethodFormatter` is used.
        The field used for the value must be labeled ``'x'`` and the field used
        for the position must be labeled ``'pos'``.
        See the  `~matplotlib.ticker.StrMethodFormatter` documentation for
        more information.

        For a function, a `~matplotlib.ticker.FuncFormatter` is used.
        The function must take two inputs (a tick value ``x`` and a
        position ``pos``), and return a string containing the corresponding
        tick label.
        See the  `~matplotlib.ticker.FuncFormatter` documentation for
        more information.

        Parameters
        ----------
        formatter : `~matplotlib.ticker.Formatter`, ``str``, or function
        

## Axis.set_minor_formatter {doc}

        Set the formatter of the minor ticker.

        In addition to a `~matplotlib.ticker.Formatter` instance,
        this also accepts a ``str`` or function.
        See `.Axis.set_major_formatter` for more information.

        Parameters
        ----------
        formatter : `~matplotlib.ticker.Formatter`, ``str``, or function
        

## Axis._set_formatter#if:isinstance(formatter, str)/elif:callable(formatter) and not isinstance(formatter, mticker.TickHelper) {lead}
Don't allow any other TickHelper to avoid easy-to-make errors,
like using a Locator instead of a Formatter.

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
        pickradius : float
            The acceptance radius for containment tests.
            See also `.Axis.contains`.
        

## Axis._format_with_dict#decorator:staticmethod {lead}
Helper for set_ticklabels. Defining it here makes it picklable.

## Axis.set_ticklabels {doc}

        [*Discouraged*] Set this Axis' tick labels with list of string labels.

        .. admonition:: Discouraged

            The use of this method is discouraged, because of the dependency on
            tick positions. In most cases, you'll want to use
            ``Axes.set_[x/y/z]ticks(positions, labels)`` or ``Axis.set_ticks``
            instead.

            If you are using this method, you should always fix the tick
            positions before, e.g. by using `.Axis.set_ticks` or by explicitly
            setting a `~.ticker.FixedLocator`. Otherwise, ticks are free to
            move and the labels may end up in unexpected positions.

        Parameters
        ----------
        labels : sequence of str or of `.Text`\s
            Texts for labeling each tick location in the sequence set by
            `.Axis.set_ticks`; the number of labels must match the number of
            locations.

        minor : bool
            If True, set minor ticks instead of major ticks.

        fontdict : dict, optional
            A dictionary controlling the appearance of the ticklabels.
            The default *fontdict* is::

               {'fontsize': rcParams['axes.titlesize'],
                'fontweight': rcParams['axes.titleweight'],
                'verticalalignment': 'baseline',
                'horizontalalignment': loc}

        **kwargs
            Text properties.

        Returns
        -------
        list of `.Text`\s
            For each tick, includes ``tick.label1`` if it is visible, then
            ``tick.label2`` if it is visible, in that order.
        

## Axis.set_ticklabels#if:isinstance(locator, mticker.FixedLocator)/if:len(locator.locs) != len(labels) and len(labels) != 0 {lead}
Passing [] as a list of labels is often used as a way to
remove all tick labels, so only error for > 0 labels

## Axis.set_ticklabels#for:pos, (loc, tick) in enumerate(zip(locs, ticks))/call:tick.label1.set_text {lead}
deal with label1

## Axis.set_ticklabels#for:pos, (loc, tick) in enumerate(zip(locs, ticks))/call:tick.label2.set_text {lead}
deal with label2

## Axis.set_ticklabels#for:pos, (loc, tick) in enumerate(zip(locs, ticks))/if:tick.label1.get_visible() {lead}
only return visible tick labels

## Axis._set_tick_locations#param:self {post}
see docstring of set_ticks

## Axis._set_tick_locations#assign:ticks {lead}
XXX if the user changes units, the information will be lost here

## Axis._set_tick_locations#assign:locator/arg:ticks {trail}
validate ticks early.

## Axis._set_tick_locations#if:len(ticks)/for:axis in shared/call:axis.set_view_interval {lead}
set_view_interval maintains any preexisting inversion.

## Axis.set_ticks {doc}

        Set this Axis' tick locations and optionally labels.

        If necessary, the view limits of the Axis are expanded so that all
        given ticks are visible.

        Parameters
        ----------
        ticks : list of floats
            List of tick locations.  The axis `.Locator` is replaced by a
            `~.ticker.FixedLocator`.

            Some tick formatters will not label arbitrary tick positions;
            e.g. log formatters only label decade ticks by default. In
            such a case you can set a formatter explicitly on the axis
            using `.Axis.set_major_formatter` or provide formatted
            *labels* yourself.
        labels : list of str, optional
            List of tick labels. If not set, the labels are generated with
            the axis tick `.Formatter`.
        minor : bool, default: False
            If ``False``, set the major ticks; if ``True``, the minor ticks.
        **kwargs
            `.Text` properties for the labels. These take effect only if you
            pass *labels*. In other cases, please use `~.Axes.tick_params`.

        Notes
        -----
        The mandatory expansion of the view limits is an intentional design
        choice to prevent the surprise of a non-visible tick. If you need
        other limits, you should set the limits explicitly after setting the
        ticks.
        

## Axis._get_tick_boxes_siblings {doc}

        Get the bounding boxes for this `.axis` and its siblings
        as set by `.Figure.align_xlabels` or  `.Figure.align_ylabels`.

        By default, it just gets bboxes for *self*.
        

## Axis._get_tick_boxes_siblings#assign:axis_names {lead}
Get the Grouper keeping track of x or y label groups for this figure.

## Axis._get_tick_boxes_siblings#for:ax in grouper.get_siblings(self.axes) {lead}
If we want to align labels from other Axes:

## Axis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine.
        

## Axis._update_offset_text_position {doc}

        Update the offset text position based on the sequence of bounding
        boxes of all the ticklabels.
        

## Axis.axis_date {doc}

        Set up axis ticks and labels to treat data along this Axis as dates.

        Parameters
        ----------
        tz : str or `datetime.tzinfo`, default: :rc:`timezone`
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

## XAxis.axis_name {trail}
: Read-only name identifying the axis.

## XAxis._init {doc}

        Initialize the label and offsetText instance values and
        `label_position` / `offset_text_position`.
        

## XAxis._init#call:self.label.set {lead}
x in axes coords, y in display coords (to be updated at draw time by
_update_label_positions and _update_offset_text_position).

## XAxis.contains {doc}
Test whether the mouse event occurred in the x-axis.

## XAxis.set_label_position {doc}

        Set the label position (top or bottom)

        Parameters
        ----------
        position : {'top', 'bottom'}
        

## XAxis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine
        

## XAxis._update_label_position#assign:bboxes, bboxes2 {lead}
get bounding boxes for this axis and any siblings
that have been set by `fig.align_xlabels()`

## XAxis._update_label_position#if:self.label_position == 'bottom'/try/except:KeyError/assign:spinebbox {lead}
use Axes if spine doesn't exist

## XAxis._update_label_position#if:self.label_position == 'bottom'/else/try/except:KeyError/assign:spinebbox {lead}
use Axes if spine doesn't exist

## XAxis._update_offset_text_position {doc}

        Update the offset_text position based on the sequence of bounding
        boxes of all the ticklabels
        

## XAxis.get_text_heights {doc}

        Return how much space should be reserved for text above and below the
        Axes, as a pair of floats.
        

## XAxis.get_text_heights#assign:pad_pixels {lead}
MGDTODO: Need a better way to get the pad

## XAxis.set_ticks_position {doc}

        Set the ticks position.

        Parameters
        ----------
        position : {'top', 'bottom', 'both', 'default', 'none'}
            'both' sets the ticks to appear on both positions, but does not
            change the tick labels.  'default' resets the tick positions to
            the default: ticks on both positions, labels at bottom.  'none'
            can be used if you don't want any ticks. 'none' and 'both'
            affect only the ticks, not the labels.
        

## XAxis.tick_top {doc}

        Move ticks and ticklabels (if present) to the top of the Axes.
        

## XAxis.tick_top#call:self.set_tick_params {lead}
If labels were turned off before this was called, leave them off.

## XAxis.tick_bottom {doc}

        Move ticks and ticklabels (if present) to the bottom of the Axes.
        

## XAxis.tick_bottom#call:self.set_tick_params {lead}
If labels were turned off before this was called, leave them off.

## XAxis.get_ticks_position {doc}

        Return the ticks position ("top", "bottom", "default", or "unknown").
        

## XAxis.set_default_intervals#if:not self.axes.dataLim.mutatedx() and not self.axes.viewLim.mutatedx() {lead}
docstring inherited
only change view if dataLim has not changed and user has
not changed the view:

## XAxis.get_tick_space#assign:size {lead}
There is a heuristic here that the aspect ratio of tick text
is no more than 3:1

## YAxis.axis_name {trail}
: Read-only name identifying the axis.

## YAxis._init {doc}

        Initialize the label and offsetText instance values and
        `label_position` / `offset_text_position`.
        

## YAxis._init#call:self.label.set {lead}
x in display coords, y in axes coords (to be updated at draw time by
_update_label_positions and _update_offset_text_position).

## YAxis._init#call:self.offsetText.set {lead}
x in axes coords, y in display coords(!).

## YAxis.contains#assign:inside, info {lead}
docstring inherited

## YAxis.set_label_position {doc}

        Set the label position (left or right)

        Parameters
        ----------
        position : {'left', 'right'}
        

## YAxis._update_label_position {doc}

        Update the label position based on the bounding box enclosing
        all the ticklabels and axis spine
        

## YAxis._update_label_position#assign:bboxes, bboxes2 {lead}
get bounding boxes for this axis and any siblings
that have been set by `fig.align_ylabels()`

## YAxis._update_label_position#if:self.label_position == 'left'/try/except:KeyError/assign:spinebbox {lead}
use Axes if spine doesn't exist

## YAxis._update_label_position#if:self.label_position == 'left'/else/try/except:KeyError/assign:spinebbox {lead}
use Axes if spine doesn't exist

## YAxis._update_offset_text_position {doc}

        Update the offset_text position based on the sequence of bounding
        boxes of all the ticklabels
        

## YAxis._update_offset_text_position#if:'outline' in self.axes.spines/assign:bbox {lead}
Special case for colorbars:

## YAxis.set_offset_position {doc}

        Parameters
        ----------
        position : {'left', 'right'}
        

## YAxis.get_text_widths#assign:pad_pixels {lead}
MGDTODO: Need a better way to get the pad

## YAxis.set_ticks_position {doc}

        Set the ticks position.

        Parameters
        ----------
        position : {'left', 'right', 'both', 'default', 'none'}
            'both' sets the ticks to appear on both positions, but does not
            change the tick labels.  'default' resets the tick positions to
            the default: ticks on both positions, labels at left.  'none'
            can be used if you don't want any ticks. 'none' and 'both'
            affect only the ticks, not the labels.
        

## YAxis.tick_right {doc}

        Move ticks and ticklabels (if present) to the right of the Axes.
        

## YAxis.tick_right#call:self.set_tick_params {lead}
if labels were turned off before this was called
leave them off

## YAxis.tick_left {doc}

        Move ticks and ticklabels (if present) to the left of the Axes.
        

## YAxis.tick_left#call:self.set_tick_params {lead}
if labels were turned off before this was called
leave them off

## YAxis.get_ticks_position {doc}

        Return the ticks position ("left", "right", "default", or "unknown").
        

## YAxis.set_default_intervals#if:not self.axes.dataLim.mutatedy() and not self.axes.viewLim.mutatedy() {lead}
docstring inherited
only change view if dataLim has not changed and user has
not changed the view:

## YAxis.get_tick_space#assign:size {lead}
Having a spacing of at least 2 just looks good.
