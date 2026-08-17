---
style: numpy
---

## _process_plot_format {doc}

    Convert a MATLAB style color/line style format string to a (*linestyle*,
    *marker*, *color*) tuple.

    Example format strings include:

    * 'ko': black circles
    * '.b': blue dots
    * 'r--': red dashed lines
    * 'C2--': the third color in the color cycle, dashed lines

    See Also
    --------
    matplotlib.Line2D.lineStyles, matplotlib.colors.cnames
        All possible styles and color format strings.
    

## _process_plot_format#try {lead}
Is fmt just a colorspec?

## _process_plot_format#try/try {lead}
We need to differentiate grayscale '1.0' from tri_down marker '1'

## _process_plot_format#try/try/except:ValueError/return/item:linestyle {trail}
Yes

## _process_plot_format#try/try/else/if:fmt != fmtint/return {lead}
user definitely doesn't want tri_down marker

## _process_plot_format#try/try/else/if:fmt != fmtint/return/item:linestyle {trail}
Yes

## _process_plot_format#try/try/else/if:fmt != fmtint/else/assign:color {lead}
ignore converted color

## _process_plot_format#try/except:ValueError/pass {trail}
No, not just a color.

## _process_plot_format#while:i < len(fmt)/if:fmt[i:i+2] in mlines.lineStyles {trail}
First, the two-char styles.

## _process_plot_var_args {doc}

    Process variable length arguments to the plot command, so that
    plot commands like the following are supported::

      plot(t, s)
      plot(t1, s1, t2, s2)
      plot(t1, s1, 'ko', t2, s2)
      plot(t1, s1, 'ko', t2, s2, 'r--', t3, e3)

    an arbitrary number of *x*, *y*, *fmt* are allowed
    

## _process_plot_var_args.__getstate__#return {lead}
note: it is not possible to pickle a generator (and thus a cycler).

## _process_plot_var_args.set_prop_cycle#if:not (args or kwargs) or (len(args) == 1 and args[0] is None) {lead}
Can't do `args == (None,)` as that crashes cycler.

## _process_plot_var_args._prop_keys {lead}
This should make a copy

## _process_plot_var_args.__call__#if:self.axes.xaxis is not None and self.axes.yaxis is not None {lead}
Process units.

## _process_plot_var_args.__call__#assign:data {lead}
Process the 'data' kwarg.

## _process_plot_var_args.__call__#if:data is not None/if:len(args) == 1/elif:len(args) == 2 {trail}
Can be x, y or y, c.

## _process_plot_var_args.__call__#if:data is not None/if:len(args) == 1/elif:len(args) == 2/try {lead}
Figure out what the second argument is.
1) If the second argument cannot be a format shorthand, the
   second argument is the label_namer.
2) Otherwise (it could have been a format shorthand),
   a) if we did perform a substitution, emit a warning, and
      use it as label_namer.
   b) otherwise, it is indeed a format shorthand; use the
      first argument as label_namer.

## _process_plot_var_args.__call__#if:data is not None/if:len(args) == 1/elif:len(args) == 2/try/except:ValueError {trail}
case 1)

## _process_plot_var_args.__call__#if:data is not None/if:len(args) == 1/elif:len(args) == 2/try/else/if:replaced[1] is not args[1] {trail}
case 2a)

## _process_plot_var_args.__call__#if:data is not None/if:len(args) == 1/elif:len(args) == 2/try/else/if:replaced[1] is not args[1]/else {trail}
case 2b)

## _process_plot_var_args.__call__#while:args {lead}
Repeatedly grab (x, y) or (x, y, format) from the front of args and
massage them into arguments to plot() or fill().

## _process_plot_var_args.get_next_color {doc}
Return the next color in the cycle.

## _process_plot_var_args._xy_from_xy#if:self.axes.xaxis is not None and self.axes.yaxis is not None/if:self.command != 'plot'/if:bx {lead}
the Line2D class can handle unitized data, with
support for post hoc unit changes etc.  Other mpl
artists, e.g., Polygon which _process_plot_var_args
also serves on calls to fill, cannot.  So this is a
hack to say: if you are not "plot", which is
creating Line2D, then convert the data now to
floats.  If you are plot, pass the raw data through
to Line2D which will handle the conversion.  So
polygons will not support post hoc conversions of
the unit type since they are not storing the orig
data.  Hopefully we can rationalize this at a later
date - JDH

## _process_plot_var_args._xy_from_xy#assign:x {lead}
like asanyarray, but converts scalar to array, and doesn't change
existing compatible sequences

## _process_plot_var_args._getdefaults {doc}

        If some keys in the property cycle (excluding those in the set
        *ignore*) are absent or set to None in the dict *kw*, return a copy
        of the next entry in the property cycle, excluding keys in *ignore*.
        Otherwise, don't advance the property cycle, and return an empty dict.
        

## _process_plot_var_args._getdefaults#if:any(kw.get(k, None) is None for k in prop_keys)/assign:default_dict {lead}
Need to copy this dictionary or else the next time around
in the cycle, the dictionary could be missing entries.

## _process_plot_var_args._setdefaults {doc}

        Add to the dict *kw* the entries in the dict *default* that are absent
        or set to None in *kw*.
        

## _process_plot_var_args._makeline#assign:kw {trail}
Don't modify the original kw.

## _process_plot_var_args._makefill#assign:kw {trail}
Don't modify the original kw.

## _process_plot_var_args._makefill#assign:ignores {lead}
Ignore 'marker'-related properties as they aren't Polygon
properties, but they are Line2D properties, and so they are
likely to appear in the default cycler construction.
This is done here to the defaults dictionary as opposed to the
other two dictionaries because we do want to capture when a
*user* explicitly specifies a marker which should be an error.
We also want to prevent advancing the cycler if there are no
defaults needed after ignoring the given properties.

## _process_plot_var_args._makefill#for:k, v in kwargs.items() {lead}
Also ignore anything provided by *kwargs*.

## _process_plot_var_args._makefill#assign:default_dict {lead}
Only using the first dictionary to use as basis
for getting defaults for back-compat reasons.
Doing it with both seems to mess things up in
various places (probably due to logic bugs elsewhere).

## _process_plot_var_args._makefill#assign:facecolor {lead}
Looks like we don't want "color" to be interpreted to
mean both facecolor and edgecolor for some reason.
So the "kw" dictionary is thrown out, and only its
'color' value is kept and translated as a 'facecolor'.
This design should probably be revisited as it increases
complexity.

## _process_plot_var_args._makefill#call:default_dict.pop {lead}
Throw out 'color' as it is now handled as a facecolor

## _process_plot_var_args._makefill#call:self._setdefaults~2 {lead}
To get other properties set from the cycler
modify the kwargs dictionary.

## _process_plot_var_args._plot_args#if:any(v is None for v in tup) {lead}
Don't allow any None value; These will be up-converted
to one element array of None which causes problems
downstream.

## _AxesBase.__init__#param:facecolor {trail}
defaults to rc axes.facecolor

## _AxesBase.__init__#param:sharex {trail}
use Axes instance's xaxis info

## _AxesBase.__init__#param:sharey {trail}
use Axes instance's yaxis info

## _AxesBase.__init__ {doc}

        Build an axes in a figure.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
            The axes is build in the `.Figure` *fig*.

        rect : [left, bottom, width, height]
            The axes is build in the rectangle *rect*. *rect* is in
            `.Figure` coordinates.

        sharex, sharey : `~.axes.Axes`, optional
            The x or y `~.matplotlib.axis` is shared with the x or
            y axis in the input `~.axes.Axes`.

        frameon : bool, optional
            True means that the axes frame is visible.

        **kwargs
            Other optional keyword arguments:
            %(Axes)s

        Returns
        -------
        axes : `~.axes.Axes`
            The new `~.axes.Axes` object.
        

## _AxesBase.__init__#call:self._init_axis {lead}
this call may differ for non-sep axes, e.g., polar

## _AxesBase._connected {trail}
a dict from events to (id, func)

## _AxesBase.fmt_xdata {lead}
funcs used to format x and y - fall back on major formatters

## _AxesBase.__getstate__#assign:state {lead}
The renderer should be re-created by the figure, and then cached at
that point.

## _AxesBase.__getstate__#for:grouper_name in [ '_shared_x_axes', '_shared_y_axes', '_twinned_axes'] {lead}
Prune the sharing & twinning info to only contain the current group.

## _AxesBase.__setstate__#for:grouper_name in [ '_shared_x_axes', '_shared_y_axes', '_twinned_axes'] {lead}
Merge the grouping info back into the global groupers.

## _AxesBase.get_window_extent {doc}

        Return the axes bounding box in display space; *args* and *kwargs*
        are empty.

        This bounding box does not include the spines, ticks, ticklables,
        or other labels.  For a bounding box including these elements use
        `~matplotlib.axes.Axes.get_tightbbox`.

        See Also
        --------
        matplotlib.axes.Axes.get_tightbbox
        matplotlib.axis.Axis.get_tightbbox
        matplotlib.spines.get_window_extent

        

## _AxesBase._init_axis {doc}
move this out of __init__ because non-separable axes don't use it

## _AxesBase.set_figure {doc}

        Set the `.Figure` for this `.Axes`.

        Parameters
        ----------
        fig : `.Figure`
        

## _AxesBase.dataLim {lead}
these will be updated later as data is added

## _AxesBase._set_lim_and_transforms {doc}

        Set the *_xaxis_transform*, *_yaxis_transform*, *transScale*,
        *transData*, *transLimits* and *transAxes* transformations.

        .. note::

            This method is primarily used by rectilinear projections of the
            `~matplotlib.axes.Axes` class, and is meant to be overridden by
            new kinds of projection axes that need different transformations
            and limits. (See `~matplotlib.projections.polar.PolarAxes` for an
            example.)
        

## _AxesBase._set_lim_and_transforms#assign:self.transScale {lead}
Transforms the x and y axis separately by a scale factor.
It is assumed that this part will have non-linear components
(e.g., for a log scale).

## _AxesBase.transLimits {lead}
An affine transformation on the data, generally to limit the
range of the axes

## _AxesBase.transData {lead}
The parentheses are important for efficiency here -- they
group the last two (which are usually affines) separately
from the first (which, with log-scaling can be non-affine).

## _AxesBase.get_xaxis_transform {doc}

        Get the transformation used for drawing x-axis labels, ticks
        and gridlines.  The x-direction is in data coordinates and the
        y-direction is in axis coordinates.

        .. note::

            This transformation is primarily used by the
            `~matplotlib.axis.Axis` class, and is meant to be
            overridden by new kinds of projections that may need to
            place axis elements in different locations.
        

## _AxesBase.get_xaxis_transform#if:which == 'grid'/elif:which == 'tick1'/return {lead}
for cartesian projection, this is bottom spine

## _AxesBase.get_xaxis_transform#if:which == 'grid'/elif:which == 'tick2'/return {lead}
for cartesian projection, this is top spine

## _AxesBase.get_xaxis_text1_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing x-axis labels, which will add
            *pad_points* of padding (in points) between the axes and the label.
            The x-direction is in data coordinates and the y-direction is in
            axis corrdinates
        valign : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
            The text vertical alignment.
        halign : {'center', 'left', 'right'}
            The text horizontal alignment.

        Notes
        -----
        This transformation is primarily used by the `~matplotlib.axis.Axis`
        class, and is meant to be overridden by new kinds of projections that
        may need to place axis elements in different locations.
        

## _AxesBase.get_xaxis_text2_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing secondary x-axis labels, which will
            add *pad_points* of padding (in points) between the axes and the
            label.  The x-direction is in data coordinates and the y-direction
            is in axis corrdinates
        valign : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
            The text vertical alignment.
        halign : {'center', 'left', 'right'}
            The text horizontal alignment.

        Notes
        -----
        This transformation is primarily used by the `~matplotlib.axis.Axis`
        class, and is meant to be overridden by new kinds of projections that
        may need to place axis elements in different locations.
        

## _AxesBase.get_yaxis_transform {doc}

        Get the transformation used for drawing y-axis labels, ticks
        and gridlines.  The x-direction is in axis coordinates and the
        y-direction is in data coordinates.

        .. note::

            This transformation is primarily used by the
            `~matplotlib.axis.Axis` class, and is meant to be
            overridden by new kinds of projections that may need to
            place axis elements in different locations.
        

## _AxesBase.get_yaxis_transform#if:which == 'grid'/elif:which == 'tick1'/return {lead}
for cartesian projection, this is bottom spine

## _AxesBase.get_yaxis_transform#if:which == 'grid'/elif:which == 'tick2'/return {lead}
for cartesian projection, this is top spine

## _AxesBase.get_yaxis_text1_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing y-axis labels, which will add
            *pad_points* of padding (in points) between the axes and the label.
            The x-direction is in axis coordinates and the y-direction is in
            data corrdinates
        valign : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
            The text vertical alignment.
        halign : {'center', 'left', 'right'}
            The text horizontal alignment.

        Notes
        -----
        This transformation is primarily used by the `~matplotlib.axis.Axis`
        class, and is meant to be overridden by new kinds of projections that
        may need to place axis elements in different locations.
        

## _AxesBase.get_yaxis_text2_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing secondart y-axis labels, which will
            add *pad_points* of padding (in points) between the axes and the
            label.  The x-direction is in axis coordinates and the y-direction
            is in data corrdinates
        valign : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
            The text vertical alignment.
        halign : {'center', 'left', 'right'}
            The text horizontal alignment.

        Notes
        -----
        This transformation is primarily used by the `~matplotlib.axis.Axis`
        class, and is meant to be overridden by new kinds of projections that
        may need to place axis elements in different locations.
        

## _AxesBase._update_transScale#for:line in getattr(self, "lines", []) {trail}
Not set during init.

## _AxesBase.get_position {doc}

        Get a copy of the axes rectangle as a `.Bbox`.

        Parameters
        ----------
        original : bool
            If ``True``, return the original position. Otherwise return the
            active position. For an explanation of the positions see
            `.set_position`.

        Returns
        -------
        pos : `.Bbox`

        

## _AxesBase.set_position {doc}

        Set the axes position.

        Axes have two position attributes. The 'original' position is the
        position allocated for the Axes. The 'active' position is the
        position the Axes is actually drawn at. These positions are usually
        the same unless a fixed aspect is set to the Axes. See `.set_aspect`
        for details.

        Parameters
        ----------
        pos : [left, bottom, width, height] or `~matplotlib.transforms.Bbox`
            The new position of the in `.Figure` coordinates.

        which : {'both', 'active', 'original'}, optional
            Determines which position variables to change.

        

## _AxesBase.set_position#assign:self._layoutbox {lead}
because this is being called externally to the library we
zero the constrained layout parts.

## _AxesBase._set_position {doc}

        private version of set_position.  Call this internally
        to get the same functionality of `get_position`, but not
        to take the axis out of the constrained_layout
        hierarchy.
        

## _AxesBase.reset_position {doc}

        Reset the active position to the original position.

        This resets the a possible position change due to aspect constraints.
        For an explanation of the positions see `.set_position`.
        

## _AxesBase.set_axes_locator {doc}

        Set the axes locator.

        Parameters
        ----------
        locator : Callable[[Axes, Renderer], Bbox]
        

## _AxesBase.get_axes_locator {doc}

        Return the axes_locator.
        

## _AxesBase._set_artist_props {doc}
set the boilerplate props for artists added to axes

## _AxesBase._gen_axes_patch {doc}

        Returns
        -------
        Patch
            The patch used to draw the background of the axes.  It is also used
            as the clipping path for any data elements on the axes.

            In the standard axes, this is a rectangle, but in other projections
            it may not be.

        Notes
        -----
        Intended to be overridden by new projection types.
        

## _AxesBase._gen_axes_spines {doc}

        Returns
        -------
        dict
            Mapping of spine names to `Line2D` or `Patch` instances that are
            used to draw axes spines.

            In the standard axes, spines are single line segments, but in other
            projections they may not be.

        Notes
        -----
        Intended to be overridden by new projection types.
        

## _AxesBase.cla {doc}
Clear the current axes.

## _AxesBase.cla#param:self {post}
Note: this is called by Axes.__init__()

## _AxesBase.cla#if:hasattr(self, 'patch') {lead}
stash the current visibility state

## _AxesBase.cla#if:self._sharex is not None/assign:self.xaxis.major {lead}
major and minor are axis.Ticker class instances with
locator and formatter attributes

## _AxesBase.cla#if:rcParams['xtick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## _AxesBase.cla#call:self._update_transScale {trail}
needed?

## _AxesBase._current_image {trail}
strictly for pyplot via _sci, _gci

## _AxesBase.collections {trail}
collection.Collection instances

## _AxesBase.cla#call:self.grid~1/arg:False {trail}
Disable grid on init to use rcParameter

## _AxesBase.cla#call:self._set_title_offset_trans {lead}
refactor this out so it can be called in ax.set_title if
pad argument used...

## _AxesBase._autotitlepos {lead}
determine if the title position has been set manually:

## _AxesBase.patch {lead}
The patch draws the background of the axes.  We want this to be below
the other artists.  We use the frame to draw the edges so we are
setting the edgecolor to None.

## _AxesBase.clear {doc}
Clear the axes.

## _AxesBase.get_facecolor {doc}
Get the facecolor of the Axes.

## _AxesBase.set_facecolor {doc}

        Set the facecolor of the Axes.

        Parameters
        ----------
        color : color
        

## _AxesBase._set_title_offset_trans {doc}

        Set the offset for the title either from rcParams['axes.titlepad']
        or from set_title kwarg ``pad``.
        

## _AxesBase.set_prop_cycle#if:len(args) == 1 and args[0] is None {lead}
Can't do `args == (None,)` as that crashes cycler.

## _AxesBase.set_aspect {doc}

        Set the aspect of the axis scaling, i.e. the ratio of y-unit to x-unit.

        Parameters
        ----------
        aspect : {'auto', 'equal'} or num
            Possible values:

            ========   ================================================
            value      description
            ========   ================================================
            'auto'     automatic; fill the position rectangle with data
            'equal'    same scaling from data to plot units for x and y
             num       a circle will be stretched such that the height
                       is num times the width. aspect=1 is the same as
                       aspect='equal'.
            ========   ================================================

        adjustable : None or {'box', 'datalim'}, optional
            If not ``None``, this defines which parameter will be adjusted to
            meet the required aspect. See `.set_adjustable` for further
            details.

        anchor : None or str or 2-tuple of float, optional
            If not ``None``, this defines where the Axes will be drawn if there
            is extra space due to aspect constraints. The most common way to
            to specify the anchor are abbreviations of cardinal directions:

            =====   =====================
            value   description
            =====   =====================
            'C'     centered
            'SW'    lower left corner
            'S'     middle of bottom edge
            'SE'    lower right corner
            etc.
            =====   =====================

            See `.set_anchor` for further details.

        share : bool, optional
            If ``True``, apply the settings to all shared Axes.
            Default is ``False``.

        See Also
        --------
        matplotlib.axes.Axes.set_adjustable
            defining the parameter to adjust in order to meet the required
            aspect.
        matplotlib.axes.Axes.set_anchor
            defining the position in case of extra space.
        

## _AxesBase.set_aspect#if:not (cbook._str_equal(aspect, 'equal') or cbook._str_equal(aspect, 'auto'))/assign:aspect/arg:aspect {trail}
raise ValueError if necessary

## _AxesBase.set_aspect#call:self.set_adjustable/arg:adjustable {trail}
Handle sharing.

## _AxesBase.set_adjustable {doc}

        Define which parameter the Axes will change to achieve a given aspect.

        Parameters
        ----------
        adjustable : {'box', 'datalim'}
            If 'box', change the physical dimensions of the Axes.
            If 'datalim', change the ``x`` or ``y`` data limits.

        share : bool, optional
            If ``True``, apply the settings to all shared Axes.
            Default is ``False``.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.

        Notes
        -----
        Shared Axes (of which twinned Axes are a special case)
        impose restrictions on how aspect ratios can be imposed.
        For twinned Axes, use 'datalim'.  For Axes that share both
        x and y, use 'box'.  Otherwise, either 'datalim' or 'box'
        may be used.  These limitations are partly a requirement
        to avoid over-specification, and partly a result of the
        particular implementation we are currently using, in
        which the adjustments for aspect ratios are done sequentially
        and independently on each Axes as it is drawn.
        

## _AxesBase.get_anchor {doc}

        Get the anchor location.

        See Also
        --------
        matplotlib.axes.Axes.set_anchor
            for a description of the anchor.
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.
        

## _AxesBase.set_anchor {doc}

        Define the anchor location.

        The actual drawing area (active position) of the Axes may be smaller
        than the Bbox (original position) when a fixed aspect is required. The
        anchor defines where the drawing area will be located within the
        available space.

        Parameters
        ----------
        anchor : 2-tuple of floats or {'C', 'SW', 'S', 'SE', ...}
            The anchor position may be either:

            - a sequence (*cx*, *cy*). *cx* and *cy* may range from 0
              to 1, where 0 is left or bottom and 1 is right or top.

            - a string using cardinal directions as abbreviation:

              - 'C' for centered
              - 'S' (south) for bottom-center
              - 'SW' (south west) for bottom-left
              - etc.

              Here is an overview of the possible positions:

              +------+------+------+
              | 'NW' | 'N'  | 'NE' |
              +------+------+------+
              | 'W'  | 'C'  | 'E'  |
              +------+------+------+
              | 'SW' | 'S'  | 'SE' |
              +------+------+------+

        share : bool, optional
            If ``True``, apply the settings to all shared Axes.
            Default is ``False``.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.
        

## _AxesBase.get_data_ratio {doc}

        Return the aspect ratio of the raw data.

        Notes
        -----
        This method is intended to be overridden by new projection types.
        

## _AxesBase.get_data_ratio_log {doc}

        Return the aspect ratio of the raw data in log scale.

        Notes
        -----
        Will be used when both axis are in log scale.
        

## _AxesBase.apply_aspect {doc}

        Adjust the Axes for a specified data aspect ratio.

        Depending on `.get_adjustable` this will modify either the Axes box
        (position) or the view limits. In the former case, `.get_anchor`
        will affect the position.

        Notes
        -----
        This is called automatically when each Axes is drawn.  You may need
        to call it yourself if you need to update the Axes position and/or
        view limits before the Figure is drawn.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            for a description of aspect ratio handling.
        matplotlib.axes.Axes.set_adjustable
            defining the parameter to adjust in order to meet the required
            aspect.
        matplotlib.axes.Axes.set_anchor
            defining the position in case of extra space.
        

## _AxesBase.apply_aspect#if:self.name != 'polar'/if:xscale == "linear" and yscale == "linear"/else {trail}
some custom projections have their own scales.

## _AxesBase.apply_aspect#call:self._set_position {lead}
reset active to original in case it had been changed
by prior use of 'box'

## _AxesBase.apply_aspect#if:abs(y_expander) < 0.005 {lead}
If y_expander > 0, the dy/dx viewLim ratio needs to increase

## _AxesBase.apply_aspect#assign:xm {lead}
Setting these targets to, e.g., 0.05*xr does not seem to
help.

## _AxesBase.apply_aspect#if:shared_x and shared_y {lead}
Not sure whether we need this check:

## _AxesBase.apply_aspect#if:shared_y {lead}
If y is shared, then we are only allowed to change x, etc.

## _AxesBase.apply_aspect#if:shared_y/else/assign:adjust_y {trail}
(Ymarg > xmarg)

## _AxesBase.axis {doc}

        Convenience method to get or set some axis properties.

        Call signatures::

          xmin, xmax, ymin, ymax = axis()
          xmin, xmax, ymin, ymax = axis([xmin, xmax, ymin, ymax])
          xmin, xmax, ymin, ymax = axis(option)
          xmin, xmax, ymin, ymax = axis(**kwargs)

        Parameters
        ----------
        xmin, xmax, ymin, ymax : float, optional
            The axis limits to be set. Either none or all of the limits must
            be given. This can also be achieved using ::

                ax.set(xlim=(xmin, xmax), ylim=(ymin, ymax))

        option : bool or str
            If a bool, turns axis lines and labels on or off. If a string,
            possible values are:

            ======== ==========================================================
            Value    Description
            ======== ==========================================================
            'on'     Turn on axis lines and labels. Same as ``True``.
            'off'    Turn off axis lines and labels. Same as ``False``.
            'equal'  Set equal scaling (i.e., make circles circular) by
                     changing axis limits.
            'scaled' Set equal scaling (i.e., make circles circular) by
                     changing dimensions of the plot box.
            'tight'  Set limits just large enough to show all data.
            'auto'   Automatic scaling (fill plot box with data).
            'normal' Same as 'auto'; deprecated.
            'image'  'scaled' with axis limits equal to data limits.
            'square' Square plot; similar to 'scaled', but initially forcing
                     ``xmax-xmin = ymax-ymin``.
            ======== ==========================================================

        emit : bool, optional, default *True*
            Whether observers are notified of the axis limit change.
            This option is passed on to `~.Axes.set_xlim` and
            `~.Axes.set_ylim`.

        Returns
        -------
        xmin, xmax, ymin, ymax : float
            The axis limits.

        See also
        --------
        matplotlib.axes.Axes.set_xlim
        matplotlib.axes.Axes.set_ylim
        

## _AxesBase.axis#if:len(args) == 1 and isinstance(args[0], str)/if:s == 'on'/elif:s in ('equal', 'tight', 'scaled', 'normal', 'auto', 'image', 'square')/if:s == 'equal' {lead}
self.apply_aspect()

## _AxesBase.axis#if:len(args) == 1 and isinstance(args[0], str)/if:s == 'on'/elif:s in ('equal', 'tight', 'scaled', 'normal', 'auto', 'image', 'square')/if:s == 'equal'/elif:s == 'scaled'/call:self.set_autoscale_on/arg:False {trail}
Req. by Mark Bakker

## _AxesBase.axis#try/except:IndexError/assign:auto~1 {trail}
turn off autoscaling, unless...

## _AxesBase.axis#try/except:IndexError/if:xmin is None and xmax is None/assign:auto {trail}
leave autoscaling state alone

## _AxesBase.axis#try/except:IndexError/assign:auto~2 {trail}
turn off autoscaling, unless...

## _AxesBase.axis#try/except:IndexError/if:ymin is None and ymax is None/assign:auto {trail}
leave autoscaling state alone

## _AxesBase.get_legend {doc}
Return the `Legend` instance, or None if no legend is defined.

## _AxesBase.get_images {doc}
return a list of Axes images contained by the Axes

## _AxesBase.get_lines {doc}
Return a list of lines contained by the Axes

## _AxesBase.get_xaxis {doc}
Return the XAxis instance.

## _AxesBase.get_xgridlines {doc}
Get the x grid lines as a list of `Line2D` instances.

## _AxesBase.get_xticklines {doc}
Get the x tick lines as a list of `Line2D` instances.

## _AxesBase.get_yaxis {doc}
Return the YAxis instance.

## _AxesBase.get_ygridlines {doc}
Get the y grid lines as a list of `Line2D` instances.

## _AxesBase.get_yticklines {doc}
Get the y tick lines as a list of `Line2D` instances.

## _AxesBase._sci {lead}
Adding and tracking artists

## _AxesBase._sci {doc}
Set the current image.

        This image will be the target of colormap functions like
        `~.pyplot.viridis`, and other functions such as `~.pyplot.clim`.  The
        current image is an attribute of the current axes.
        

## _AxesBase._gci {doc}

        Helper for :func:`~matplotlib.pyplot.gci`;
        do not use elsewhere.
        

## _AxesBase.has_data {doc}

        Return *True* if any artists have been added to axes.

        This should not be used to determine whether the *dataLim*
        need to be updated, and may not actually be useful for
        anything.
        

## _AxesBase.add_artist {doc}

        Add an `~.Artist` to the axes, and return the artist.

        Use `add_artist` only for artists for which there is no dedicated
        "add" method; and if necessary, use a method such as `update_datalim`
        to manually update the dataLim if the artist is to be included in
        autoscaling.

        If no ``transform`` has been specified when creating the artist (e.g.
        ``artist.get_transform() == None``) then the transform is set to
        ``ax.transData``.
        

## _AxesBase.add_child_axes {doc}

        Add an `~.AxesBase` to the axes' children; return the child axes.

        This is the lowlevel version.  See `.axes.Axes.inset_axes`.
        

## _AxesBase.add_child_axes#assign:ax._axes {lead}
normally axes have themselves as the axes, but these need to have
their parent...
Need to bypass the getter...

## _AxesBase.add_collection {doc}

        Add a `~.Collection` to the axes' collections; return the collection.
        

## _AxesBase.add_image {doc}

        Add an `~.AxesImage` to the axes' images; return the image.
        

## _AxesBase.add_line {doc}

        Add a `~.Line2D` to the axes' lines; return the line.
        

## _AxesBase._add_text {doc}

        Add a `~.Text` to the axes' texts; return the text.
        

## _AxesBase._update_line_limits {doc}

        Figures out the data limit of the given line, updating self.dataLim.
        

## _AxesBase._update_line_limits#if:line_trans == self.transData/elif:any(line_trans.contains_branch_seperately(self.transData))/assign:trans_to_data {lead}
identify the transform to go from line's coordinates
to data coordinates

## _AxesBase._update_line_limits#if:line_trans == self.transData/elif:any(line_trans.contains_branch_seperately(self.transData))/if:self.transData.is_affine {lead}
if transData is affine we can use the cached non-affine component
of line's path. (since the non-affine part of line_trans is
entirely encapsulated in trans_to_data).

## _AxesBase._update_line_limits#if:line_trans == self.transData/else/assign:data_path {lead}
for backwards compatibility we update the dataLim with the
coordinate range of the given path, even though the coordinate
systems are completely different. This may occur in situations
such as when ax.transAxes is passed through for absolute
positioning.

## _AxesBase.add_patch {doc}

        Add a `~.Patch` to the axes' patches; return the patch.
        

## _AxesBase._update_patch_limits {doc}
update the data limits for patch *p*

## _AxesBase._update_patch_limits#param:self {post}
hist can add zero height Rectangles, which is useful to keep
the bins, counts and patches lined up, but it throws off log
scaling.  We'll ignore rects with zero height or width in
the auto-scaling

## _AxesBase._update_patch_limits#if:isinstance(patch, mpatches.Rectangle) and ((not patch.get_width()) and (not patch.get_height())) {lead}
cannot check for '==0' since unitized data may not compare to zero
issue #2150 - we update the limits if patch has non zero width
or height.

## _AxesBase.add_table {doc}

        Add a `~.Table` to the axes' tables; return the table.
        

## _AxesBase.add_container {doc}

        Add a `~.Container` to the axes' containers; return the container.
        

## _AxesBase._on_units_changed {doc}

        Callback for processing changes to axis units.

        Currently forces updates of data limits and view limits.
        

## _AxesBase.relim {doc}

        Recompute the data limits based on current artists.

        At present, `~.Collection` instances are not supported.

        Parameters
        ----------
        visible_only : bool
            Whether to exclude invisible artists.  Defaults to False.
        

## _AxesBase.relim#call:self.dataLim.ignore {lead}
Collections are deliberately not supported (yet); see
the TODO note in artists.py.

## _AxesBase.update_datalim {doc}

        Extend the `~.Axes.dataLim` BBox to include the given points.

        If no data is set currently, the BBox will ignore its limits and set
        the bound to be the bounds of the xydata (*xys*). Otherwise, it will
        compute the bounds of the union of its current data and the data in
        *xys*.

        Parameters
        ----------
        xys : 2D array-like
            The points to include in the data limits BBox. This can be either
            a list of (x, y) tuples or a Nx2 array.

        updatex, updatey : bool, optional, default *True*
            Whether to update the x/y limits.
        

## _AxesBase.update_datalim_bounds {doc}

        Extend the `~.Axes.datalim` BBox to include the given
        `~matplotlib.transforms.Bbox`.

        Parameters
        ----------
        bounds : `~matplotlib.transforms.Bbox`
        

## _AxesBase._process_unit_info {doc}
Look for unit *kwargs* and update the axis instances as necessary

## _AxesBase._process_unit_info._process_single_axis#if:axis is None {lead}
Return if there's no axis set

## _AxesBase._process_unit_info._process_single_axis#if:data is not None/if:not axis.have_units() {lead}
We only need to update if there is nothing set yet.

## _AxesBase._process_unit_info._process_single_axis#if:kwargs is not None {lead}
Check for units in the kwargs, and if present update axis

## _AxesBase._process_unit_info._process_single_axis#if:kwargs is not None/if:units != axis.units/if:data is not None {lead}
If the units being set imply a different converter,
we need to update.

## _AxesBase.in_axes {doc}

        Return *True* if the given *mouseevent* (in display coords)
        is in the Axes
        

## _AxesBase.get_autoscale_on {doc}

        Get whether autoscaling is applied for both axes on plot commands
        

## _AxesBase.get_autoscalex_on {doc}

        Get whether autoscaling for the x-axis is applied on plot commands
        

## _AxesBase.get_autoscaley_on {doc}

        Get whether autoscaling for the y-axis is applied on plot commands
        

## _AxesBase.set_autoscale_on {doc}

        Set whether autoscaling is applied on plot commands

        Parameters
        ----------
        b : bool
        

## _AxesBase.set_autoscalex_on {doc}

        Set whether autoscaling for the x-axis is applied on plot commands

        Parameters
        ----------
        b : bool
        

## _AxesBase.set_autoscaley_on {doc}

        Set whether autoscaling for the y-axis is applied on plot commands

        Parameters
        ----------
        b : bool
        

## _AxesBase.use_sticky_edges~1 {doc}

        When autoscaling, whether to obey all `Artist.sticky_edges`.

        Default is ``True``.

        Setting this to ``False`` ensures that the specified margins
        will be applied, even if the plot includes an image, for
        example, which would otherwise force a view limit to coincide
        with its data limit.

        The changing this property does not change the plot until
        `autoscale` or `autoscale_view` is called.
        

## _AxesBase.use_sticky_edges~2#assign:self._use_sticky_edges/arg:b {post}
No effect until next autoscaling, which will mark the axes as stale.

## _AxesBase.set_xmargin {doc}

        Set padding of X data limits prior to autoscaling.

        *m* times the data interval will be added to each
        end of that interval before it is used in autoscaling.
        For example, if your data is in the range [0, 2], a factor of
        ``m = 0.1`` will result in a range [-0.2, 2.2].

        Negative values -0.5 < m < 0 will result in clipping of the data range.
        I.e. for a data range [0, 2], a factor of ``m = -0.1`` will result in
        a range [0.2, 1.8].

        Parameters
        ----------
        m : float greater than -0.5
        

## _AxesBase.set_ymargin {doc}

        Set padding of Y data limits prior to autoscaling.

        *m* times the data interval will be added to each
        end of that interval before it is used in autoscaling.
        For example, if your data is in the range [0, 2], a factor of
        ``m = 0.1`` will result in a range [-0.2, 2.2].

        Negative values -0.5 < m < 0 will result in clipping of the data range.
        I.e. for a data range [0, 2], a factor of ``m = -0.1`` will result in
        a range [0.2, 1.8].

        Parameters
        ----------
        m : float greater than -0.5
        

## _AxesBase.margins {doc}

        Set or retrieve autoscaling margins.

        The padding added to each limit of the axes is the *margin*
        times the data interval. All input parameters must be floats
        within the range [0, 1]. Passing both positional and keyword
        arguments is invalid and will raise a TypeError. If no
        arguments (positional or otherwise) are provided, the current
        margins will remain in place and simply be returned.

        Specifying any margin changes only the autoscaling; for example,
        if *xmargin* is not None, then *xmargin* times the X data
        interval will be added to each end of that interval before
        it is used in autoscaling.

        Parameters
        ----------
        *margins : float, optional
            If a single positional argument is provided, it specifies
            both margins of the x-axis and y-axis limits. If two
            positional arguments are provided, they will be interpreted
            as *xmargin*, *ymargin*. If setting the margin on a single
            axis is desired, use the keyword arguments described below.

        x, y : float, optional
            Specific margin values for the x-axis and y-axis,
            respectively. These cannot be used with positional
            arguments, but can be used individually to alter on e.g.,
            only the y-axis.

        tight : bool or None, default is True
            The *tight* parameter is passed to :meth:`autoscale_view`,
            which is executed after a margin is changed; the default
            here is *True*, on the assumption that when margins are
            specified, no additional padding to match tick marks is
            usually desired.  Set *tight* to *None* will preserve
            the previous setting.

        Returns
        -------
        xmargin, ymargin : float

        Notes
        -----
        If a previously used Axes method such as :meth:`pcolor` has set
        :attr:`use_sticky_edges` to `True`, only the limits not set by
        the "sticky artists" will be modified. To force all of the
        margins to be set, set :attr:`use_sticky_edges` to `False`
        before calling :meth:`margins`.
        

## _AxesBase.set_rasterization_zorder {doc}

        Parameters
        ----------
        z : float or None
            zorder below which artists are rasterized.  ``None`` means that
            artists do not get rasterized based on zorder.
        

## _AxesBase.get_rasterization_zorder {doc}
Return the zorder value below which artists will be rasterized.

## _AxesBase.autoscale {doc}

        Autoscale the axis view to the data (toggle).

        Convenience method for simple axis view autoscaling.
        It turns autoscaling on or off, and then,
        if autoscaling for either axis is on, it performs
        the autoscaling on the specified axis or axes.

        Parameters
        ----------
        enable : bool or None, optional
            True (default) turns autoscaling on, False turns it off.
            None leaves the autoscaling state unchanged.

        axis : {'both', 'x', 'y'}, optional
            which axis to operate on; default is 'both'

        tight : bool or None, optional
            If True, set view limits to data limits;
            if False, let the locator and margins expand the view limits;
            if None, use tight scaling if the only artist is an image,
            otherwise treat *tight* as False.
            The *tight* setting is retained for future autoscaling
            until it is explicitly changed.

        

## _AxesBase.autoscale_view {doc}

        Autoscale the view limits using the data limits.

        You can selectively autoscale only a single axis, e.g., the xaxis by
        setting *scaley* to *False*.  The autoscaling preserves any
        axis direction reversal that has already been done.

        If *tight* is *False*, the axis major locator will be used
        to expand the view limits if rcParams['axes.autolimit_mode']
        is 'round_numbers'.  Note that any margins that are in effect
        will be applied first, regardless of whether *tight* is
        *True* or *False*.  Specifying *tight* as *True* or *False*
        saves the setting as a private attribute of the Axes; specifying
        it as *None* (the default) applies the previously saved value.

        The data limits are not updated automatically when artist data are
        changed after the artist has been added to an Axes instance.  In that
        case, use :meth:`matplotlib.axes.Axes.relim` prior to calling
        autoscale_view.
        

## _AxesBase.autoscale_view#if:self.use_sticky_edges and ( (self._xmargin and scalex and self._autoscaleXon) or (self._ymargin and scaley and self._autoscaleYon))/else {trail}
Small optimization.

## _AxesBase.autoscale_view.handle_single_axis#if:not (scale and autoscaleon)/return {trail}
nothing to do...

## _AxesBase.autoscale_view.handle_single_axis#assign:finite_dl {lead}
ignore non-finite data limits if good limits exist

## _AxesBase.autoscale_view.handle_single_axis#if:len(finite_dl)/assign:x_finite {lead}
if finite limits exist for atleast one axis (and the
other is infinite), restore the finite limits

## _AxesBase.autoscale_view.handle_single_axis#assign:vl {lead}
fall back on the viewlimits if this is not finite:

## _AxesBase.autoscale_view.handle_single_axis#assign:minpos {lead}
Add the margin in figure space and then transform back, to handle
non-linear scales.

## _AxesBase.autoscale_view.handle_single_axis#assign:do_lower_margin {lead}
We cannot use exact equality due to floating point issues e.g.
with streamplot.

## _AxesBase.autoscale_view.handle_single_axis#if:np.isfinite(x1t) and np.isfinite(x0t)/else/assign:delta {lead}
If at least one bound isn't finite, set margin to zero

## _AxesBase.autoscale_view.handle_single_axis#call:set_bound/arg:x0 {post}
End of definition of internal function 'handle_single_axis'.

## _AxesBase._update_title_position {doc}

        Update the title position based on the bounding box enclosing
        all the ticklabels and x-axis spine and xlabel...
        

## _AxesBase._update_title_position#for:title in titles~1/call:title.set_position {lead}
need to start again in case of window resizing

## _AxesBase._update_title_position#for:title in titles~1/assign:axs {lead}
need to check all our twins too...

## _AxesBase._update_title_position#for:title in titles~1/for:ax in self.child_axes {lead}
and all the children

## _AxesBase._update_title_position#for:title in titles~1/for:ax in axs/try/except:AttributeError/assign:y {lead}
this happens for an empty bb

## _AxesBase._update_title_position#for:title in titles~1/if:title.get_window_extent(renderer).ymin < top/if:title.get_window_extent(renderer).ymin < top {lead}
empirically, this doesn't always get the min to top,
so we need to adjust again.

## _AxesBase._update_title_position#for:title in titles~2/assign:x, y0 {lead}
now line up all the titles at the highest baseline.

## _AxesBase.draw#decorator:martist.allow_rasterization {lead}
Drawing

## _AxesBase.draw {doc}
Draw everything (plot lines, axes, labels)

## _AxesBase.draw#assign:self._stale {lead}
prevent triggering call backs during the draw process

## _AxesBase.draw#assign:locator {lead}
loop over self and child axes...

## _AxesBase.draw#if:not (self.axison and self._frameon) {lead}
the frame draws the edges around the axes patch -- we
decouple these so the patch can be in the background and the
frame in the foreground. Do this before drawing the axis
objects so that the spine has the opportunity to update them.

## _AxesBase.draw#assign:rasterization_zorder {lead}
rasterize artists with negative zorder
if the minimum zorder is negative, start rasterization

## _AxesBase.draw#if:self.axison and self._frameon {lead}
the patch draws the background rectangle -- the frame below
will draw the edges

## _AxesBase.draw_artist {doc}

        This method can only be used after an initial draw which
        caches the renderer.  It is used to efficiently update Axes
        data (axis ticks, labels, etc are not updated)
        

## _AxesBase.redraw_in_frame {doc}

        This method can only be used after an initial draw which
        caches the renderer.  It is used to efficiently update Axes
        data (axis ticks, labels, etc are not updated)
        

## _AxesBase.get_frame_on {lead}
Axes rectangle characteristics

## _AxesBase.get_frame_on {doc}
Get whether the axes rectangle patch is drawn.

## _AxesBase.set_frame_on {doc}

        Set whether the axes rectangle patch is drawn.

        Parameters
        ----------
        b : bool
        

## _AxesBase.get_axisbelow {doc}

        Get whether axis ticks and gridlines are above or below most artists.

        Returns
        -------
        axisbelow : bool or 'line'

        See Also
        --------
        set_axisbelow
        

## _AxesBase.set_axisbelow {doc}

        Set whether axis ticks and gridlines are above or below most artists.

        This controls the zorder of the ticks and gridlines. For more
        information on the zorder see :doc:`/gallery/misc/zorder_demo`.

        Parameters
        ----------
        b : bool or 'line'
            Possible values:

            - *True* (zorder = 0.5): Ticks and gridlines are below all Artists.
            - 'line' (zorder = 1.5): Ticks and gridlines are above patches
              (e.g. rectangles, with default zorder = 1) but still below lines
              and markers (with their default zorder = 2).
            - *False* (zorder = 2.5): Ticks and gridlines are above patches
              and lines / markers.

        See Also
        --------
        get_axisbelow
        

## _AxesBase.grid {doc}

        Configure the grid lines.

        Parameters
        ----------
        b : bool or None, optional
            Whether to show the grid lines. If any *kwargs* are supplied,
            it is assumed you want the grid on and *b* will be set to True.

            If *b* is *None* and there are no *kwargs*, this toggles the
            visibility of the lines.

        which : {'major', 'minor', 'both'}, optional
            The grid lines to apply the changes on.

        axis : {'both', 'x', 'y'}, optional
            The axis to apply the changes on.

        **kwargs : `.Line2D` properties
            Define the line properties of the grid, e.g.::

                grid(color='r', linestyle='-', linewidth=2)

            Valid *kwargs* are

        %(_Line2D_docstr)s

        Notes
        -----
        The axis is drawn as a unit, so the effective zorder for drawing the
        grid is determined by the zorder of each axis, not by the zorder of the
        `.Line2D` objects comprising the grid.  Therefore, to set grid zorder,
        use `.set_axisbelow` or, for more control, call the
        `~matplotlib.axis.Axis.set_zorder` method of each axis.
        

## _AxesBase.ticklabel_format {doc}

        Change the `~matplotlib.ticker.ScalarFormatter` used by
        default for linear axes.

        Optional keyword arguments:

          ==============   =========================================
          Keyword          Description
          ==============   =========================================
          *axis*           [ 'x' | 'y' | 'both' ]
          *style*          [ 'sci' (or 'scientific') | 'plain' ]
                           plain turns off scientific notation
          *scilimits*      (m, n), pair of integers; if *style*
                           is 'sci', scientific notation will
                           be used for numbers outside the range
                           10\ :sup:`m` to 10\ :sup:`n`.
                           Use (0,0) to include all numbers.
                           Use (m,m) where m <> 0 to fix the order
                           of magnitude to 10\ :sup:`m`.
          *useOffset*      [ bool | offset ]; if True,
                           the offset will be calculated as needed;
                           if False, no offset will be used; if a
                           numeric offset is specified, it will be
                           used.
          *useLocale*      If True, format the number according to
                           the current locale.  This affects things
                           such as the character used for the
                           decimal separator.  If False, use
                           C-style (English) formatting.  The
                           default setting is controlled by the
                           axes.formatter.use_locale rcparam.
          *useMathText*    If True, render the offset and scientific
                           notation in mathtext
          ==============   =========================================

        Only the major ticks are affected.
        If the method is called when the `~matplotlib.ticker.ScalarFormatter`
        is not the `~matplotlib.ticker.Formatter` being used, an
        `AttributeError` will be raised.
        

## _AxesBase.ticklabel_format#if:scilimits is not None/try/expr:m + n + 1 {trail}
check that both are numbers

## _AxesBase.locator_params {doc}

        Control behavior of major tick locators.

        Because the locator is involved in autoscaling, `~.Axes.autoscale_view`
        is called automatically after the parameters are changed.

        Parameters
        ----------
        axis : {'both', 'x', 'y'}, optional
            The axis on which to operate.

        tight : bool or None, optional
            Parameter passed to `~.Axes.autoscale_view`.
            Default is None, for no change.

        Other Parameters
        ----------------
        **kwargs
            Remaining keyword arguments are passed to directly to the
            ``set_params()`` method of the locator. Supported keywords depend
            on the type of the locator. See for example
            `~.ticker.MaxNLocator.set_params` for the `.ticker.MaxNLocator`
            used by default for linear axes.

        Examples
        --------
        When plotting small subplots, one might want to reduce the maximum
        number of ticks and use tight bounds, for example::

            ax.locator_params(tight=True, nbins=4)

        

## _AxesBase.tick_params {doc}
Change the appearance of ticks, tick labels, and gridlines.

        Parameters
        ----------
        axis : {'x', 'y', 'both'}, optional
            Which axis to apply the parameters to.

        Other Parameters
        ----------------

        axis : {'x', 'y', 'both'}
            Axis on which to operate; default is 'both'.

        reset : bool
            If *True*, set all parameters to defaults
            before processing other keyword arguments.  Default is
            *False*.

        which : {'major', 'minor', 'both'}
            Default is 'major'; apply arguments to *which* ticks.

        direction : {'in', 'out', 'inout'}
            Puts ticks inside the axes, outside the axes, or both.

        length : float
            Tick length in points.

        width : float
            Tick width in points.

        color : color
            Tick color; accepts any mpl color spec.

        pad : float
            Distance in points between tick and label.

        labelsize : float or str
            Tick label font size in points or as a string (e.g., 'large').

        labelcolor : color
            Tick label color; mpl color spec.

        colors : color
            Changes the tick color and the label color to the same value:
            mpl color spec.

        zorder : float
            Tick and label zorder.

        bottom, top, left, right : bool
            Whether to draw the respective ticks.

        labelbottom, labeltop, labelleft, labelright : bool
            Whether to draw the respective tick labels.

        labelrotation : float
            Tick label rotation

        grid_color : color
            Changes the gridline color to the given mpl color spec.

        grid_alpha : float
            Transparency of gridlines: 0 (transparent) to 1 (opaque).

        grid_linewidth : float
            Width of gridlines in points.

        grid_linestyle : string
            Any valid `~matplotlib.lines.Line2D` line style spec.

        Examples
        --------

        Usage ::

            ax.tick_params(direction='out', length=6, width=2, colors='r',
                           grid_color='r', grid_alpha=0.5)

        This will make all major ticks be red, pointing out of the box,
        and with dimensions 6 points by 2 points.  Tick labels will
        also be red.  Gridlines will be red and translucent.

        

## _AxesBase.set_axis_off {doc}

        Turn the x- and y-axis off.

        This affects the axis lines, ticks, ticklabels, grid and axis labels.
        

## _AxesBase.set_axis_on {doc}

        Turn the x- and y-axis on.

        This affects the axis lines, ticks, ticklabels, grid and axis labels.
        

## _AxesBase.invert_xaxis {lead}
data limits, ticks, tick labels, and formatting

## _AxesBase.invert_xaxis {doc}

        Invert the x-axis.

        See Also
        --------
        xaxis_inverted
        get_xlim, set_xlim
        get_xbound, set_xbound
        

## _AxesBase.xaxis_inverted {doc}

        Return whether the x-axis is inverted.

        The axis is inverted if the left value is larger than the right value.

        See Also
        --------
        invert_xaxis
        get_xlim, set_xlim
        get_xbound, set_xbound
        

## _AxesBase.get_xbound {doc}

        Return the lower and upper x-axis bounds, in increasing order.

        See Also
        --------
        set_xbound
        get_xlim, set_xlim
        invert_xaxis, xaxis_inverted
        

## _AxesBase.set_xbound {doc}

        Set the lower and upper numerical bounds of the x-axis.

        This method will honor axes inversion regardless of parameter order.
        It will not change the autoscaling setting (``Axes._autoscaleXon``).

        Parameters
        ----------
        lower, upper : float or None
            The lower and upper bounds. If *None*, the respective axis bound
            is not modified.

        See Also
        --------
        get_xbound
        get_xlim, set_xlim
        invert_xaxis, xaxis_inverted
        

## _AxesBase.get_xlim {doc}

        Return the x-axis view limits.

        Returns
        -------
        left, right : (float, float)
            The current x-axis limits in data coordinates.

        See Also
        --------
        set_xlim
        set_xbound, get_xbound
        invert_xaxis, xaxis_inverted

        Notes
        -----
        The x-axis may be inverted, in which case the *left* value will
        be greater than the *right* value.

        

## _AxesBase._validate_converted_limits {doc}

        Raise ValueError if converted limits are non-finite.

        Note that this function also accepts None as a limit argument.

        Returns
        -------
        The limit value after call to convert(), or None if limit is None.

        

## _AxesBase.set_xlim#if:emit/for:other in self._shared_x_axes.get_siblings(self) {lead}
Call all of the other x-axes that are shared with this one

## _AxesBase.get_xscale {doc}

        Return the x-axis scale as string.

        See Also
        --------
        set_xscale
        

## _AxesBase.set_xscale {doc}

        Set the x-axis scale.

        Parameters
        ----------
        value : {"linear", "log", "symlog", "logit", ...}
            The axis scale type to apply.

        **kwargs
            Different keyword arguments are accepted, depending on the scale.
            See the respective class keyword arguments:

            - `matplotlib.scale.LinearScale`
            - `matplotlib.scale.LogScale`
            - `matplotlib.scale.SymmetricalLogScale`
            - `matplotlib.scale.LogitScale`


        Notes
        -----
        By default, Matplotlib supports the above mentioned scales.
        Additionally, custom scales may be registered using
        `matplotlib.scale.register_scale`. These scales can then also
        be used here.
        

## _AxesBase.get_xticks {doc}
Return the x ticks as a list of locations

## _AxesBase.set_xticks {doc}

        Set the x ticks with list of *ticks*

        Parameters
        ----------
        ticks : list
            List of x-axis tick locations.

        minor : bool, optional
            If ``False`` sets major ticks, if ``True`` sets minor ticks.
            Default is ``False``.
        

## _AxesBase.get_xmajorticklabels {doc}

        Get the major x tick labels.

        Returns
        -------
        labels : list
            List of `~matplotlib.text.Text` instances
        

## _AxesBase.get_xminorticklabels {doc}

        Get the minor x tick labels.

        Returns
        -------
        labels : list
            List of `~matplotlib.text.Text` instances
        

## _AxesBase.get_xticklabels {doc}

        Get the x tick labels as a list of `~matplotlib.text.Text` instances.

        Parameters
        ----------
        minor : bool, optional
           If True return the minor ticklabels,
           else return the major ticklabels.

        which : None, ('minor', 'major', 'both')
           Overrides `minor`.

           Selects which ticklabels to return

        Returns
        -------
        ret : list
           List of `~matplotlib.text.Text` instances.
        

## _AxesBase.set_xticklabels {doc}

        Set the x-tick labels with list of string labels.

        Parameters
        ----------
        labels : List[str]
            List of string labels.

        fontdict : dict, optional
            A dictionary controlling the appearance of the ticklabels.
            The default `fontdict` is::

               {'fontsize': rcParams['axes.titlesize'],
                'fontweight': rcParams['axes.titleweight'],
                'verticalalignment': 'baseline',
                'horizontalalignment': loc}

        minor : bool, optional
            Whether to set the minor ticklabels rather than the major ones.

        Returns
        -------
        A list of `~.text.Text` instances.

        Other Parameters
        -----------------
        **kwargs : `~.text.Text` properties.
        

## _AxesBase.invert_yaxis {doc}

        Invert the y-axis.

        See Also
        --------
        yaxis_inverted
        get_ylim, set_ylim
        get_ybound, set_ybound
        

## _AxesBase.yaxis_inverted {doc}

        Return whether the y-axis is inverted.

        The axis is inverted if the bottom value is larger than the top value.

        See Also
        --------
        invert_yaxis
        get_ylim, set_ylim
        get_ybound, set_ybound
        

## _AxesBase.get_ybound {doc}

        Return the lower and upper y-axis bounds, in increasing order.

        See Also
        --------
        set_ybound
        get_ylim, set_ylim
        invert_yaxis, yaxis_inverted
        

## _AxesBase.set_ybound {doc}

        Set the lower and upper numerical bounds of the y-axis.

        This method will honor axes inversion regardless of parameter order.
        It will not change the autoscaling setting (``Axes._autoscaleYon``).

        Parameters
        ----------
        lower, upper : float or None
            The lower and upper bounds. If *None*, the respective axis bound
            is not modified.

        See Also
        --------
        get_ybound
        get_ylim, set_ylim
        invert_yaxis, yaxis_inverted
        

## _AxesBase.get_ylim {doc}

        Return the y-axis view limits.

        Returns
        -------
        bottom, top : (float, float)
            The current y-axis limits in data coordinates.

        See Also
        --------
        set_ylim
        set_ybound, get_ybound
        invert_yaxis, yaxis_inverted

        Notes
        -----
        The y-axis may be inverted, in which case the *bottom* value
        will be greater than the *top* value.

        

## _AxesBase.set_ylim#if:emit/for:other in self._shared_y_axes.get_siblings(self) {lead}
Call all of the other y-axes that are shared with this one

## _AxesBase.get_yscale {doc}

        Return the y-axis scale as string.

        See Also
        --------
        set_yscale
        

## _AxesBase.set_yscale {doc}

        Set the y-axis scale.

        Parameters
        ----------
        value : {"linear", "log", "symlog", "logit", ...}
            The axis scale type to apply.

        **kwargs
            Different keyword arguments are accepted, depending on the scale.
            See the respective class keyword arguments:

            - `matplotlib.scale.LinearScale`
            - `matplotlib.scale.LogScale`
            - `matplotlib.scale.SymmetricalLogScale`
            - `matplotlib.scale.LogitScale`


        Notes
        -----
        By default, Matplotlib supports the above mentioned scales.
        Additionally, custom scales may be registered using
        `matplotlib.scale.register_scale`. These scales can then also
        be used here.
        

## _AxesBase.get_yticks {doc}
Return the y ticks as a list of locations

## _AxesBase.set_yticks {doc}

        Set the y ticks with list of *ticks*

        Parameters
        ----------
        ticks : list
            List of y-axis tick locations

        minor : bool, optional
            If ``False`` sets major ticks, if ``True`` sets minor ticks.
            Default is ``False``.
        

## _AxesBase.get_ymajorticklabels {doc}

        Get the major y tick labels.

        Returns
        -------
        labels : list
            List of `~matplotlib.text.Text` instances
        

## _AxesBase.get_yminorticklabels {doc}

        Get the minor y tick labels.

        Returns
        -------
        labels : list
            List of `~matplotlib.text.Text` instances
        

## _AxesBase.get_yticklabels {doc}

        Get the y tick labels as a list of `~matplotlib.text.Text` instances.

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
        

## _AxesBase.set_yticklabels {doc}

        Set the y-tick labels with list of strings labels.

        Parameters
        ----------
        labels : List[str]
            list of string labels

        fontdict : dict, optional
            A dictionary controlling the appearance of the ticklabels.
            The default `fontdict` is::

               {'fontsize': rcParams['axes.titlesize'],
                'fontweight': rcParams['axes.titleweight'],
                'verticalalignment': 'baseline',
                'horizontalalignment': loc}

        minor : bool, optional
            Whether to set the minor ticklabels rather than the major ones.

        Returns
        -------
        A list of `~.text.Text` instances.

        Other Parameters
        ----------------
        **kwargs : `~.text.Text` properties.
        

## _AxesBase.xaxis_date {doc}

        Sets up x-axis ticks and labels that treat the x data as dates.

        Parameters
        ----------
        tz : string or `tzinfo` instance, optional
            Timezone.  Defaults to :rc:`timezone`.
        

## _AxesBase.xaxis_date#call:self.xaxis.axis_date {lead}
should be enough to inform the unit conversion interface
dates are coming in

## _AxesBase.yaxis_date {doc}

        Sets up y-axis ticks and labels that treat the y data as dates.

        Parameters
        ----------
        tz : string or `tzinfo` instance, optional
            Timezone.  Defaults to :rc:`timezone`.
        

## _AxesBase.format_xdata {doc}

        Return *x* formatted as an x-value.

        This function will use the `.fmt_xdata` attribute if it is not None,
        else will fall back on the xaxis major formatter.
        

## _AxesBase.format_ydata {doc}

        Return *y* formatted as an y-value.

        This function will use the `.fmt_ydata` attribute if it is not None,
        else will fall back on the yaxis major formatter.
        

## _AxesBase.format_coord {doc}
Return a format string formatting the *x*, *y* coordinates.

## _AxesBase.minorticks_on {doc}

        Display minor ticks on the axes.

        Displaying minor ticks may reduce performance; you may turn them off
        using `minorticks_off()` if drawing speed is a problem.
        

## _AxesBase.minorticks_off {doc}
Remove minor ticks from the axes.

## _AxesBase.can_zoom {lead}
Interactive manipulation

## _AxesBase.can_zoom {doc}

        Return *True* if this axes supports the zoom box button functionality.
        

## _AxesBase.can_pan {doc}

        Return *True* if this axes supports any pan/zoom button functionality.
        

## _AxesBase.get_navigate {doc}

        Get whether the axes responds to navigation commands
        

## _AxesBase.set_navigate {doc}

        Set whether the axes responds to navigation toolbar commands

        Parameters
        ----------
        b : bool
        

## _AxesBase.get_navigate_mode {doc}

        Get the navigation toolbar button status: 'PAN', 'ZOOM', or None
        

## _AxesBase.set_navigate_mode {doc}

        Set the navigation toolbar button status;

        .. warning::
            this is not a user-API function.

        

## _AxesBase._get_view {doc}

        Save information required to reproduce the current view.

        Called before a view is changed, such as during a pan or zoom
        initiated by the user. You may return any information you deem
        necessary to describe the view.

        .. note::

            Intended to be overridden by new projection types, but if not, the
            default implementation saves the view limits. You *must* implement
            :meth:`_set_view` if you implement this method.
        

## _AxesBase._set_view {doc}

        Apply a previously saved view.

        Called when restoring a view, such as with the navigation buttons.

        .. note::

            Intended to be overridden by new projection types, but if not, the
            default implementation restores the view limits. You *must*
            implement :meth:`_get_view` if you implement this method.
        

## _AxesBase._set_view_from_bbox {doc}

        Update view from a selection bbox.

        .. note::

            Intended to be overridden by new projection types, but if not, the
            default implementation sets the view limits to the bbox directly.

        Parameters
        ----------

        bbox : 4-tuple or 3 tuple
            * If bbox is a 4 tuple, it is the selected bounding box limits,
                in *display* coordinates.
            * If bbox is a 3 tuple, it is an (xp, yp, scl) triple, where
                (xp,yp) is the center of zooming and scl the scale factor to
                zoom by.

        direction : str
            The direction to apply the bounding box.
                * `'in'` - The bounding box describes the view directly, i.e.,
                           it zooms in.
                * `'out'` - The bounding box describes the size to make the
                            existing view, i.e., it zooms out.

        mode : str or None
            The selection mode, whether to apply the bounding box in only the
            `'x'` direction, `'y'` direction or both (`None`).

        twinx : bool
            Whether this axis is twinned in the *x*-direction.

        twiny : bool
            Whether this axis is twinned in the *y*-direction.
        

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/assign:xp, yp, scl {lead}
Zooming code

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/if:scl == 0 {lead}
Should not happen

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/if:scl > 1 {lead}
direction = 'in'

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/assign:tranD2C {lead}
get the limits of the axes

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/assign:xwidth {lead}
set the range

## _AxesBase._set_view_from_bbox#if:len(bbox) == 3/elif:len(bbox) != 4/call:cbook._warn_external {lead}
should be len 3 or 4 but nothing else

## _AxesBase._set_view_from_bbox#assign:lastx, lasty, x, y {lead}
Just grab bounding box

## _AxesBase._set_view_from_bbox#assign:inverse {lead}
zoom to rect

## _AxesBase.start_pan {doc}

        Called when a pan operation has started.

        *x*, *y* are the mouse coordinates in display coords.
        button is the mouse button number:

        * 1: LEFT
        * 2: MIDDLE
        * 3: RIGHT

        .. note::

            Intended to be overridden by new projection types.

        

## _AxesBase.end_pan {doc}

        Called when a pan operation completes (when the mouse button
        is up.)

        .. note::

            Intended to be overridden by new projection types.

        

## _AxesBase.drag_pan {doc}

        Called when the mouse moves during a pan operation.

        *button* is the mouse button number:

        * 1: LEFT
        * 2: MIDDLE
        * 3: RIGHT

        *key* is a "shift" key

        *x*, *y* are the mouse coordinates in display coords.

        .. note::

            Intended to be overridden by new projection types.

        

## _AxesBase.drag_pan#assign:points[~valid] {lead}
Just ignore invalid limits (typically, underflow in log-scale).

## _AxesBase.get_children#return {lead}
docstring inherited.

## _AxesBase.contains#if:self._contains is not None {lead}
docstring inherited.

## _AxesBase.contains_point {doc}

        Return whether *point* (pair of pixel coordinates) is inside the axes
        patch.
        

## _AxesBase.get_default_bbox_extra_artists {doc}

        Return a default list of artists that are used for the bounding box
        calculation.

        Artists are excluded either by not being visible or
        ``artist.set_in_layout(False)``.
        

## _AxesBase.get_default_bbox_extra_artists#if:not (self.axison and self._frameon)/for:spine in self.spines.values() {lead}
don't do bbox on spines if frame not on.

## _AxesBase.get_tightbbox {doc}

        Return the tight bounding box of the axes, including axis and their
        decorators (xlabel, title, etc).

        Artists that have ``artist.set_in_layout(False)`` are not included
        in the bbox.

        Parameters
        ----------
        renderer : `.RendererBase` instance
            renderer that will be used to draw the figures (i.e.
            ``fig.canvas.get_renderer()``)

        bbox_extra_artists : list of `.Artist` or ``None``
            List of artists to include in the tight bounding box.  If
            ``None`` (default), then all artist children of the axes are
            included in the tight bounding box.

        call_axes_locator : boolean (default ``True``)
            If *call_axes_locator* is ``False``, it does not call the
            ``_axes_locator`` attribute, which is necessary to get the correct
            bounding box. ``call_axes_locator=False`` can be used if the
            caller is only interested in the relative size of the tightbbox
            compared to the axes bbox.

        Returns
        -------
        bbox : `.BboxBase`
            bounding box in figure pixel coordinates.

        See Also
        --------
        matplotlib.axis.Axes.get_window_extent
        matplotlib.axis.Axis.get_tightbbox
        matplotlib.spines.get_window_extent

        

## _AxesBase.get_tightbbox#for:a in bbox_artists/assign:clip_extent {lead}
Extra check here to quickly see if clipping is on and
contained in the axes.  If it is, don't get the tightbbox for
this artist because this can be expensive:

## _AxesBase.get_tightbbox#for:a in bbox_artists/if:clip_extent is not None/if:np.all(clip_extent.extents == axbbox.extents)/continue {lead}
clip extent is inside the axes bbox so don't check
this artist

## _AxesBase._make_twin_axes {doc}

        Make a twinx axes of self. This is used for twinx and twiny.
        

## _AxesBase._make_twin_axes#if:'sharex' in kwargs and 'sharey' in kwargs {lead}
Typically, SubplotBase._make_twin_axes is called instead of this.
There is also an override in axes_grid1/axes_divider.py.

## _AxesBase.twinx {doc}

        Create a twin Axes sharing the xaxis

        Create a new Axes instance with an invisible x-axis and an independent
        y-axis positioned opposite to the original one (i.e. at right). The
        x-axis autoscale setting will be inherited from the original Axes.
        To ensure that the tick marks of both y-axes align, see
        `~matplotlib.ticker.LinearLocator`

        Returns
        -------
        ax_twin : Axes
            The newly created Axes instance

        Notes
        -----
        For those who are 'picking' artists while using twinx, pick
        events are only called for the artists in the top-most axes.
        

## _AxesBase.twiny {doc}

        Create a twin Axes sharing the yaxis

        Create a new Axes instance with an invisible y-axis and an independent
        x-axis positioned opposite to the original one (i.e. at top). The
        y-axis autoscale setting will be inherited from the original Axes.
        To ensure that the tick marks of both x-axes align, see
        `~matplotlib.ticker.LinearLocator`

        Returns
        -------
        ax_twin : Axes
            The newly created Axes instance

        Notes
        -----
        For those who are 'picking' artists while using twiny, pick
        events are only called for the artists in the top-most axes.
        

## _AxesBase.get_shared_x_axes {doc}
Return a reference to the shared axes Grouper object for x axes.

## _AxesBase.get_shared_y_axes {doc}
Return a reference to the shared axes Grouper object for y axes.
