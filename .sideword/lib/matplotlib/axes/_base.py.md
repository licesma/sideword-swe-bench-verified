---
style: numpy
---

## _axis_method_wrapper {doc}

    Helper to generate Axes methods wrapping Axis methods.

    After ::

        get_foo = _axis_method_wrapper("xaxis", "get_bar")

    (in the body of a class) ``get_foo`` is a method that forwards it arguments
    to the ``get_bar`` method of the ``xaxis`` attribute, and gets its
    signature and docstring from ``Axis.get_bar``.

    The docstring of ``get_foo`` is built by replacing "this Axis" by "the
    {attr_name}" (i.e., "the xaxis", "the yaxis") in the wrapped method's
    dedented docstring; additional replacements can be given in *doc_sub*.
    

## _axis_method_wrapper.__init__#assign:doc {lead}
Immediately put the docstring in ``self.__doc__`` so that docstring
manipulations within the class body work as expected.

## _axis_method_wrapper.__init__#if:doc/for:k, v in doc_sub.items()/if:k not in doc {trail}
Delay raising error until we know qualname.

## _axis_method_wrapper.__set_name__#assign:get_method {lead}
This is called at the end of the class body as
``self.__set_name__(cls, name_under_which_self_is_assigned)``; we
rely on that to give the wrapper the correct __name__/__qualname__.

## _axis_method_wrapper.__set_name__#assign:wrapper.__signature__ {lead}
Manually copy the signature instead of using functools.wraps because
displaying the Axis method source when asking for the Axes method
source would be confusing.

## _TransformedBoundsLocator {doc}

    Axes locator for `.Axes.inset_axes` and similarly positioned Axes.

    The locator is a callable object used in `.Axes.set_aspect` to compute the
    Axes location depending on the renderer.
    

## _TransformedBoundsLocator.__init__ {doc}

        *bounds* (a ``[l, b, w, h]`` rectangle) and *transform* together
        specify the position of the inset Axes.
        

## _TransformedBoundsLocator.__call__#return {lead}
Subtracting transSubfigure will typically rely on inverted(),
freezing the transform; thus, this needs to be delayed until draw
time as transSubfigure may otherwise change after this is evaluated.

## _process_plot_format {doc}

    Convert a MATLAB style color/line style format string to a (*linestyle*,
    *marker*, *color*) tuple.

    Example format strings include:

    * 'ko': black circles
    * '.b': blue dots
    * 'r--': red dashed lines
    * 'C2--': the third color in the color cycle, dashed lines

    The format is absolute in the sense that if a linestyle or marker is not
    defined in *fmt*, there is no line or marker. This is expressed by
    returning 'None' for the respective quantity.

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

    Process variable length arguments to `~.Axes.plot`, to support ::

      plot(t, s)
      plot(t1, s1, t2, s2)
      plot(t1, s1, 'ko', t2, s2)
      plot(t1, s1, 'ko', t2, s2, 'r--', t3, e3)

    an arbitrary number of *x*, *y*, *fmt* are allowed
    

## _process_plot_var_args.__getstate__#return {lead}
note: it is not possible to pickle a generator (and thus a cycler).

## _process_plot_var_args._prop_keys {trail}
This should make a copy

## _process_plot_var_args.__call__#if:data is None {trail}
Process dict views

## _process_plot_var_args.__call__#if:data is None/else {trail}
Process the 'data' kwarg.

## _process_plot_var_args.__call__#if:data is None/else/if:len(args) == 1/elif:len(args) == 2 {trail}
Can be x, y or y, c.

## _process_plot_var_args.__call__#if:data is None/else/if:len(args) == 1/elif:len(args) == 2/try {lead}
Figure out what the second argument is.
1) If the second argument cannot be a format shorthand, the
   second argument is the label_namer.
2) Otherwise (it could have been a format shorthand),
   a) if we did perform a substitution, emit a warning, and
      use it as label_namer.
   b) otherwise, it is indeed a format shorthand; use the
      first argument as label_namer.

## _process_plot_var_args.__call__#if:data is None/else/if:len(args) == 1/elif:len(args) == 2/try/except:ValueError {trail}
case 1)

## _process_plot_var_args.__call__#if:data is None/else/if:len(args) == 1/elif:len(args) == 2/try/else/if:replaced[1] is not args[1] {trail}
case 2a)

## _process_plot_var_args.__call__#if:data is None/else/if:len(args) == 1/elif:len(args) == 2/try/else/if:replaced[1] is not args[1]/else {trail}
case 2b)

## _process_plot_var_args.__call__#while:args {lead}
Repeatedly grab (x, y) or (x, y, format) from the front of args and
massage them into arguments to plot() or fill().

## _process_plot_var_args.get_next_color {doc}
Return the next color in the cycle.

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

## _process_plot_var_args._makefill#assign:x {lead}
Polygon doesn't directly support unitized inputs.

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

## _process_plot_var_args._plot_args {doc}

        Process the arguments of ``plot([x], y, [fmt], **kwargs)`` calls.

        This processes a single set of ([x], y, [fmt]) parameters; i.e. for
        ``plot(x, y, x2, y2)`` it will be called twice. Once for (x, y) and
        once for (x2, y2).

        x and y may be 2D and thus can still represent multiple datasets.

        For multiple datasets, if the keyword argument *label* is a list, this
        will unpack the list and assign the individual labels to the datasets.

        Parameters
        ----------
        tup : tuple
            A tuple of the positional parameters. This can be one of

            - (y,)
            - (x, y)
            - (y, fmt)
            - (x, y, fmt)

        kwargs : dict
            The keyword arguments passed to ``plot()``.

        return_kwargs : bool
            Whether to also return the effective keyword arguments after label
            unpacking as well.

        ambiguous_fmt_datakey : bool
            Whether the format string in *tup* could also have been a
            misspelled data key.

        Returns
        -------
        result
            If *return_kwargs* is false, a list of Artists representing the
            dataset(s).
            If *return_kwargs* is true, a list of (Artist, effective_kwargs)
            representing the dataset(s). See *return_kwargs*.
            The Artist is either `.Line2D` (if called from ``plot()``) or
            `.Polygon` otherwise.
        

## _process_plot_var_args._plot_args#if:len(tup) > 1 and isinstance(tup[-1], str)/assign:*xy, fmt {lead}
xy is tup with fmt stripped (could still be (y,) only)

## _process_plot_var_args._plot_args#if:any(v is None for v in tup) {lead}
Don't allow any None value; these would be up-converted to one
element array of None which causes problems downstream.

## _process_plot_var_args._plot_args#for:prop_name, val in zip(('linestyle', 'marker', 'color'), (linestyle, marker, color))/if:val is not None/if:fmt.lower() != 'none' and prop_name in kwargs and val != 'None' {lead}
check for conflicts between fmt and kwargs

## _process_plot_var_args._plot_args#for:prop_name, val in zip(('linestyle', 'marker', 'color'), (linestyle, marker, color))/if:val is not None/if:fmt.lower() != 'none' and prop_name in kwargs and val != 'None'/call:_api.warn_external {lead}
Technically ``plot(x, y, 'o', ls='--')`` is a conflict
because 'o' implicitly unsets the linestyle
(linestyle='None').
We'll gracefully not warn in this case because an
explicit set via kwargs can be seen as intention to
override an implicit unset.
Note: We don't val.lower() != 'none' because val is not
necessarily a string (can be a tuple for colors). This
is safe, because *val* comes from _process_plot_format()
which only returns 'None'.

## _AxesBase._axis_names {lead}
axis names are the prefixes for the attributes that contain the
respective axis; e.g. 'x' <-> self.xaxis, containing an XAxis.
Note that PolarAxes uses these attributes as well, so that we have
'x' <-> self.xaxis, containing a ThetaAxis. In particular we do not
have 'theta' in _axis_names.
In practice, this is ('x', 'y') for all 2D Axes and ('x', 'y', 'z')
for Axes3D.

## _AxesBase._axis_map {doc}
A mapping of axis names, e.g. 'x', to `Axis` instances.

## _AxesBase.__init__#param:facecolor {trail}
defaults to rc axes.facecolor

## _AxesBase.__init__#param:sharex {trail}
use Axes instance's xaxis info

## _AxesBase.__init__#param:sharey {trail}
use Axes instance's yaxis info

## _AxesBase.__init__ {doc}

        Build an Axes in a figure.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
            The Axes is built in the `.Figure` *fig*.

        *args
            ``*args`` can be a single ``(left, bottom, width, height)``
            rectangle or a single `.Bbox`.  This specifies the rectangle (in
            figure coordinates) where the Axes is positioned.

            ``*args`` can also consist of three numbers or a single three-digit
            number; in the latter case, the digits are considered as
            independent numbers.  The numbers are interpreted as ``(nrows,
            ncols, index)``: ``(nrows, ncols)`` specifies the size of an array
            of subplots, and ``index`` is the 1-based index of the subplot
            being created.  Finally, ``*args`` can also directly be a
            `.SubplotSpec` instance.

        sharex, sharey : `~.axes.Axes`, optional
            The x- or y-`~.matplotlib.axis` is shared with the x- or y-axis in
            the input `~.axes.Axes`.

        frameon : bool, default: True
            Whether the Axes frame is visible.

        box_aspect : float, optional
            Set a fixed aspect for the Axes box, i.e. the ratio of height to
            width. See `~.axes.Axes.set_box_aspect` for details.

        **kwargs
            Other optional keyword arguments:

            %(Axes:kwdoc)s

        Returns
        -------
        `~.axes.Axes`
            The new `~.axes.Axes` object.
        

## _AxesBase.__init__#if:subplotspec {lead}
The subplotspec needs to be set after the figure (so that
figure-level subplotpars are taken into account), but the figure
needs to be set after self._position is initialized.

## _AxesBase._axes_locator {trail}
Optionally set via update(kwargs).

## _AxesBase._colorbars {lead}
placeholder for any colorbars added that use this Axes.
(see colorbar.py):

## _AxesBase.__init__#call:self._init_axis {lead}
this call may differ for non-sep axes, e.g., polar

## _AxesBase.fmt_xdata {lead}
funcs used to format x and y - fall back on major formatters

## _AxesBase.__getstate__#assign:state["_shared_axes"] {lead}
Prune the sharing & twinning info to only contain the current group.

## _AxesBase.__setstate__#assign:shared_axes {lead}
Merge the grouping info back into the global groupers.

## _AxesBase.get_subplotspec {doc}
Return the `.SubplotSpec` associated with the subplot, or None.

## _AxesBase.set_subplotspec {doc}
Set the `.SubplotSpec`. associated with the subplot.

## _AxesBase.get_gridspec {doc}
Return the `.GridSpec` associated with the subplot, or None.

## _AxesBase.get_window_extent {doc}

        Return the Axes bounding box in display space; *args* and *kwargs*
        are empty.

        This bounding box does not include the spines, ticks, ticklabels,
        or other labels.  For a bounding box including these elements use
        `~matplotlib.axes.Axes.get_tightbbox`.

        See Also
        --------
        matplotlib.axes.Axes.get_tightbbox
        matplotlib.axis.Axis.get_tightbbox
        matplotlib.spines.Spine.get_window_extent
        

## _AxesBase.xaxis {lead}
This is moved out of __init__ because non-separable axes don't use it

## _AxesBase.set_figure#call:super().set_figure {lead}
docstring inherited

## _AxesBase.dataLim {lead}
these will be updated later as data is added

## _AxesBase._unstale_viewLim#assign:need_scale {lead}
We should arrange to store this information once per share-group
instead of on every axis.

## _AxesBase._request_autoscale_view {doc}

        Mark a single axis, or all of them, as stale wrt. autoscaling.

        No computation is performed until the next autoscaling; thus, separate
        calls to control individual axises incur negligible performance cost.

        Parameters
        ----------
        axis : str, default: "all"
            Either an element of ``self._axis_names``, or "all".
        tight : bool or None, default: None
        

## _AxesBase._set_lim_and_transforms {doc}

        Set the *_xaxis_transform*, *_yaxis_transform*, *transScale*,
        *transData*, *transLimits* and *transAxes* transformations.

        .. note::

            This method is primarily used by rectilinear projections of the
            `~matplotlib.axes.Axes` class, and is meant to be overridden by
            new kinds of projection Axes that need different transformations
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

        Parameters
        ----------
        which : {'grid', 'tick1', 'tick2'}
        

## _AxesBase.get_xaxis_transform#if:which == 'grid'/elif:which == 'tick1'/return {lead}
for cartesian projection, this is bottom spine

## _AxesBase.get_xaxis_transform#if:which == 'grid'/elif:which == 'tick2'/return {lead}
for cartesian projection, this is top spine

## _AxesBase.get_xaxis_text1_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing x-axis labels, which will add
            *pad_points* of padding (in points) between the axis and the label.
            The x-direction is in data coordinates and the y-direction is in
            axis coordinates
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
            add *pad_points* of padding (in points) between the axis and the
            label.  The x-direction is in data coordinates and the y-direction
            is in axis coordinates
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

        Parameters
        ----------
        which : {'grid', 'tick1', 'tick2'}
        

## _AxesBase.get_yaxis_transform#if:which == 'grid'/elif:which == 'tick1'/return {lead}
for cartesian projection, this is bottom spine

## _AxesBase.get_yaxis_transform#if:which == 'grid'/elif:which == 'tick2'/return {lead}
for cartesian projection, this is top spine

## _AxesBase.get_yaxis_text1_transform {doc}

        Returns
        -------
        transform : Transform
            The transform used for drawing y-axis labels, which will add
            *pad_points* of padding (in points) between the axis and the label.
            The x-direction is in axis coordinates and the y-direction is in
            data coordinates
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
            add *pad_points* of padding (in points) between the axis and the
            label.  The x-direction is in axis coordinates and the y-direction
            is in data coordinates
        valign : {'center', 'top', 'bottom', 'baseline', 'center_baseline'}
            The text vertical alignment.
        halign : {'center', 'left', 'right'}
            The text horizontal alignment.

        Notes
        -----
        This transformation is primarily used by the `~matplotlib.axis.Axis`
        class, and is meant to be overridden by new kinds of projections that
        may need to place axis elements in different locations.
        

## _AxesBase.get_position {doc}

        Return the position of the Axes within the figure as a `.Bbox`.

        Parameters
        ----------
        original : bool
            If ``True``, return the original position. Otherwise, return the
            active position. For an explanation of the positions see
            `.set_position`.

        Returns
        -------
        `.Bbox`

        

## _AxesBase.set_position {doc}

        Set the Axes position.

        Axes have two position attributes. The 'original' position is the
        position allocated for the Axes. The 'active' position is the
        position the Axes is actually drawn at. These positions are usually
        the same unless a fixed aspect is set to the Axes. See
        `.Axes.set_aspect` for details.

        Parameters
        ----------
        pos : [left, bottom, width, height] or `~matplotlib.transforms.Bbox`
            The new position of the Axes in `.Figure` coordinates.

        which : {'both', 'active', 'original'}, default: 'both'
            Determines which position variables to change.

        See Also
        --------
        matplotlib.transforms.Bbox.from_bounds
        matplotlib.transforms.Bbox.from_extents
        

## _AxesBase.set_position#call:self.set_in_layout {lead}
because this is being called externally to the library we
don't let it be in the layout.

## _AxesBase._set_position {doc}

        Private version of set_position.

        Call this internally to get the same functionality of `set_position`,
        but not to take the axis out of the constrained_layout hierarchy.
        

## _AxesBase.reset_position {doc}

        Reset the active position to the original position.

        This undoes changes to the active position (as defined in
        `.set_position`) which may have been performed to satisfy fixed-aspect
        constraints.
        

## _AxesBase.set_axes_locator {doc}

        Set the Axes locator.

        Parameters
        ----------
        locator : Callable[[Axes, Renderer], Bbox]
        

## _AxesBase.get_axes_locator {doc}

        Return the axes_locator.
        

## _AxesBase._set_artist_props {doc}
Set the boilerplate props for artists added to Axes.

## _AxesBase._gen_axes_patch {doc}

        Returns
        -------
        Patch
            The patch used to draw the background of the Axes.  It is also used
            as the clipping path for any data elements on the Axes.

            In the standard Axes, this is a rectangle, but in other projections
            it may not be.

        Notes
        -----
        Intended to be overridden by new projection types.
        

## _AxesBase._gen_axes_spines {doc}

        Returns
        -------
        dict
            Mapping of spine names to `.Line2D` or `.Patch` instances that are
            used to draw Axes spines.

            In the standard Axes, spines are single line segments, but in other
            projections they may not be.

        Notes
        -----
        Intended to be overridden by new projection types.
        

## _AxesBase.sharex {doc}

        Share the x-axis with *other*.

        This is equivalent to passing ``sharex=other`` when constructing the
        Axes, and cannot be used if the x-axis is already being shared with
        another Axes.
        

## _AxesBase.sharex#assign:self.xaxis.major {trail}
Ticker instances holding

## _AxesBase.sharex#assign:self.xaxis.minor {trail}
locator and formatter.

## _AxesBase.sharey {doc}

        Share the y-axis with *other*.

        This is equivalent to passing ``sharey=other`` when constructing the
        Axes, and cannot be used if the y-axis is already being shared with
        another Axes.
        

## _AxesBase.sharey#assign:self.yaxis.major {trail}
Ticker instances holding

## _AxesBase.sharey#assign:self.yaxis.minor {trail}
locator and formatter.

## _AxesBase.__clear {doc}
Clear the Axes.

## _AxesBase.__clear#param:self {post}
The actual implementation of clear() as long as clear() has to be
an adapter delegating to the correct implementation.
The implementation can move back into clear() when the
deprecation on cla() subclassing expires.

## _AxesBase.__clear#if:hasattr(self, 'patch') {lead}
stash the current visibility state

## _AxesBase.__clear#for:axis in self._axis_map.values()/call:axis.clear {trail}
Also resets the scale to linear.

## _AxesBase.__clear#if:mpl.rcParams['xtick.minor.visible'] {lead}
update the minor locator for x and y axis based on rcParams

## _AxesBase._current_image {trail}
strictly for pyplot via _sci, _gci

## _AxesBase._projection_init {trail}
strictly for pyplot.subplot

## _AxesBase.__clear#call:self.grid~1/arg:False {trail}
Disable grid on init to use rcParameter

## _AxesBase.__clear#call:self._set_title_offset_trans {lead}
refactor this out so it can be called in ax.set_title if
pad argument used...

## _AxesBase.patch {lead}
The patch draws the background of the Axes.  We want this to be below
the other artists.  We use the frame to draw the edges so we are
setting the edgecolor to None.

## _AxesBase.__clear#for:name, axis in self._axis_map.items() {lead}
This comes last, as the call to _set_lim may trigger an autoscale (in
case of shared axes), requiring children to be already set up.

## _AxesBase.clear {doc}
Clear the Axes.

## _AxesBase.clear#if:self._subclass_uses_cla {lead}
Act as an alias, or as the superclass implementation depending on the
subclass implementation.

## _AxesBase.cla {doc}
Clear the Axes.

## _AxesBase.cla#if:self._subclass_uses_cla {lead}
Act as an alias, or as the superclass implementation depending on the
subclass implementation.

## _AxesBase.ArtistList {doc}

        A sublist of Axes children based on their type.

        The type-specific children sublists were made immutable in Matplotlib
        3.7.  In the future these artist lists may be replaced by tuples. Use
        as if this is a tuple already.
        

## _AxesBase.ArtistList.__init__ {doc}

            Parameters
            ----------
            axes : `~matplotlib.axes.Axes`
                The Axes from which this sublist will pull the children
                Artists.
            prop_name : str
                The property name used to access this sublist from the Axes;
                used to generate deprecation warnings.
            valid_types : list of type, optional
                A list of types that determine which children will be returned
                by this sublist. If specified, then the Artists in the sublist
                must be instances of any of these types. If unspecified, then
                any type of Artist is valid (unless limited by
                *invalid_types*.)
            invalid_types : tuple, optional
                A list of types that determine which children will *not* be
                returned by this sublist. If specified, then Artists in the
                sublist will never be an instance of these types. Otherwise, no
                types will be excluded.
            

## _AxesBase.get_facecolor {doc}
Get the facecolor of the Axes.

## _AxesBase.set_facecolor {doc}

        Set the facecolor of the Axes.

        Parameters
        ----------
        color : color
        

## _AxesBase._set_title_offset_trans {doc}

        Set the offset for the title either from :rc:`axes.titlepad`
        or from set_title kwarg ``pad``.
        

## _AxesBase.set_prop_cycle#if:len(args) == 1 and args[0] is None {lead}
Can't do `args == (None,)` as that crashes cycler.

## _AxesBase.get_aspect {doc}

        Return the aspect ratio of the axes scaling.

        This is either "auto" or a float giving the ratio of y/x-scale.
        

## _AxesBase.set_aspect {doc}

        Set the aspect ratio of the axes scaling, i.e. y/x-scale.

        Parameters
        ----------
        aspect : {'auto', 'equal'} or float
            Possible values:

            - 'auto': fill the position rectangle with data.
            - 'equal': same as ``aspect=1``, i.e. same scaling for x and y.
            - *float*: The displayed size of 1 unit in y-data coordinates will
              be *aspect* times the displayed size of 1 unit in x-data
              coordinates; e.g. for ``aspect=2`` a square in data coordinates
              will be rendered with a height of twice its width.

        adjustable : None or {'box', 'datalim'}, optional
            If not ``None``, this defines which parameter will be adjusted to
            meet the required aspect. See `.set_adjustable` for further
            details.

        anchor : None or str or (float, float), optional
            If not ``None``, this defines where the Axes will be drawn if there
            is extra space due to aspect constraints. The most common way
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

            See `~.Axes.set_anchor` for further details.

        share : bool, default: False
            If ``True``, apply the settings to all shared Axes.

        See Also
        --------
        matplotlib.axes.Axes.set_adjustable
            Set how the Axes adjusts to achieve the required aspect ratio.
        matplotlib.axes.Axes.set_anchor
            Set the position in case of extra space.
        

## _AxesBase.set_aspect#if:not cbook._str_equal(aspect, 'auto')/assign:aspect/arg:aspect {trail}
raise ValueError if necessary

## _AxesBase.set_aspect#call:self.set_adjustable/arg:adjustable {trail}
Handle sharing.

## _AxesBase.get_adjustable {doc}

        Return whether the Axes will adjust its physical dimension ('box') or
        its data limits ('datalim') to achieve the desired aspect ratio.

        See Also
        --------
        matplotlib.axes.Axes.set_adjustable
            Set how the Axes adjusts to achieve the required aspect ratio.
        matplotlib.axes.Axes.set_aspect
            For a description of aspect handling.
        

## _AxesBase.set_adjustable {doc}

        Set how the Axes adjusts to achieve the required aspect ratio.

        Parameters
        ----------
        adjustable : {'box', 'datalim'}
            If 'box', change the physical dimensions of the Axes.
            If 'datalim', change the ``x`` or ``y`` data limits.

        share : bool, default: False
            If ``True``, apply the settings to all shared Axes.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            For a description of aspect handling.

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
        

## _AxesBase.set_adjustable#if:adjustable == "datalim" and any(getattr(ax.get_data_ratio, "__func__", None) != _AxesBase.get_data_ratio for ax in axs)/raise:ValueError {lead}
Limits adjustment by apply_aspect assumes that the axes' aspect
ratio can be computed from the data limits and scales.

## _AxesBase.get_box_aspect {doc}

        Return the Axes box aspect, i.e. the ratio of height to width.

        The box aspect is ``None`` (i.e. chosen depending on the available
        figure space) unless explicitly specified.

        See Also
        --------
        matplotlib.axes.Axes.set_box_aspect
            for a description of box aspect.
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.
        

## _AxesBase.set_box_aspect {doc}

        Set the Axes box aspect, i.e. the ratio of height to width.

        This defines the aspect of the Axes in figure space and is not to be
        confused with the data aspect (see `~.Axes.set_aspect`).

        Parameters
        ----------
        aspect : float or None
            Changes the physical dimensions of the Axes, such that the ratio
            of the Axes height to the Axes width in physical units is equal to
            *aspect*. Defining a box aspect will change the *adjustable*
            property to 'datalim' (see `~.Axes.set_adjustable`).

            *None* will disable a fixed box aspect so that height and width
            of the Axes are chosen independently.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.
        

## _AxesBase.set_box_aspect#if:aspect is not None/for:ax in axs {lead}
when box_aspect is set to other than ´None`,
adjustable must be "datalim"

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
        anchor : (float, float) or {'C', 'SW', 'S', 'SE', 'E', 'NE', ...}
            Either an (*x*, *y*) pair of relative coordinates (0 is left or
            bottom, 1 is right or top), 'C' (center), or a cardinal direction
            ('SW', southwest, is bottom left, etc.).  str inputs are shorthands
            for (*x*, *y*) coordinates, as shown in the following diagram::

               ┌─────────────────┬─────────────────┬─────────────────┐
               │ 'NW' (0.0, 1.0) │ 'N' (0.5, 1.0)  │ 'NE' (1.0, 1.0) │
               ├─────────────────┼─────────────────┼─────────────────┤
               │ 'W'  (0.0, 0.5) │ 'C' (0.5, 0.5)  │ 'E'  (1.0, 0.5) │
               ├─────────────────┼─────────────────┼─────────────────┤
               │ 'SW' (0.0, 0.0) │ 'S' (0.5, 0.0)  │ 'SE' (1.0, 0.0) │
               └─────────────────┴─────────────────┴─────────────────┘

        share : bool, default: False
            If ``True``, apply the settings to all shared Axes.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            for a description of aspect handling.
        

## _AxesBase.get_data_ratio {doc}

        Return the aspect ratio of the scaled data.

        Notes
        -----
        This method is intended to be overridden by new projection types.
        

## _AxesBase.apply_aspect {doc}

        Adjust the Axes for a specified data aspect ratio.

        Depending on `.get_adjustable` this will modify either the
        Axes box (position) or the view limits. In the former case,
        `~matplotlib.axes.Axes.get_anchor` will affect the position.

        Parameters
        ----------
        position : None or .Bbox
            If not ``None``, this defines the position of the
            Axes within the figure as a Bbox. See `~.Axes.get_position`
            for further details.

        Notes
        -----
        This is called automatically when each Axes is drawn.  You may need
        to call it yourself if you need to update the Axes position and/or
        view limits before the Figure is drawn.

        See Also
        --------
        matplotlib.axes.Axes.set_aspect
            For a description of aspect ratio handling.
        matplotlib.axes.Axes.set_adjustable
            Set how the Axes adjusts to achieve the required aspect ratio.
        matplotlib.axes.Axes.set_anchor
            Set the position in case of extra space.
        

## _AxesBase.apply_aspect#assign:fig_aspect {lead}
this is the physical aspect of the panel (or figure):

## _AxesBase.apply_aspect#if:self._box_aspect is not None {lead}
The following is only seen if self._adjustable == 'datalim'

## _AxesBase.apply_aspect#if:self._box_aspect is None {lead}
reset active to original in case it had been changed by prior use
of 'box'

## _AxesBase.apply_aspect#if:abs(y_expander) < 0.005 {lead}
If y_expander > 0, the dy/dx viewLim ratio needs to increase

## _AxesBase.apply_aspect#assign:xm {lead}
Setting these targets to, e.g., 0.05*xr does not seem to help.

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
            The axis limits to be set.  This can also be achieved using ::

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
                     changing axis limits. This is the same as
                     ``ax.set_aspect('equal', adjustable='datalim')``.
                     Explicit data limits may not be respected in this case.
            'scaled' Set equal scaling (i.e., make circles circular) by
                     changing dimensions of the plot box. This is the same as
                     ``ax.set_aspect('equal', adjustable='box', anchor='C')``.
                     Additionally, further autoscaling will be disabled.
            'tight'  Set limits just large enough to show all data, then
                     disable further autoscaling.
            'auto'   Automatic scaling (fill plot box with data).
            'image'  'scaled' with axis limits equal to data limits.
            'square' Square plot; similar to 'scaled', but initially forcing
                     ``xmax-xmin == ymax-ymin``.
            ======== ==========================================================

        emit : bool, default: True
            Whether observers are notified of the axis limit change.
            This option is passed on to `~.Axes.set_xlim` and
            `~.Axes.set_ylim`.

        Returns
        -------
        xmin, xmax, ymin, ymax : float
            The axis limits.

        See Also
        --------
        matplotlib.axes.Axes.set_xlim
        matplotlib.axes.Axes.set_ylim
        

## _AxesBase.axis#if:isinstance(arg, (str, bool))/if:arg == 'on'/elif:arg in [ 'equal', 'tight', 'scaled', 'auto', 'image', 'square']/if:arg == 'equal'/elif:arg == 'scaled'/call:self.set_autoscale_on/arg:False {trail}
Req. by Mark Bakker

## _AxesBase.axis#if:isinstance(arg, (str, bool))/else/assign:xauto {lead}
Keep autoscale state as is.

## _AxesBase.axis#if:isinstance(arg, (str, bool))/else/assign:xauto {trail}
Turn off autoscale.

## _AxesBase.get_legend {doc}
Return the `.Legend` instance, or None if no legend is defined.

## _AxesBase.get_images {doc}
Return a list of `.AxesImage`\s contained by the Axes.

## _AxesBase.get_lines {doc}
Return a list of lines contained by the Axes.

## _AxesBase.get_xaxis {doc}

        [*Discouraged*] Return the XAxis instance.

        .. admonition:: Discouraged

            The use of this function is discouraged. You should instead
            directly access the attribute ``ax.xaxis``.
        

## _AxesBase.get_yaxis {doc}

        [*Discouraged*] Return the YAxis instance.

        .. admonition:: Discouraged

            The use of this function is discouraged. You should instead
            directly access the attribute ``ax.yaxis``.
        

## _AxesBase._sci {lead}
Adding and tracking artists

## _AxesBase._sci {doc}

        Set the current image.

        This image will be the target of colormap functions like
        ``pyplot.viridis``, and other functions such as `~.pyplot.clim`.  The
        current image is an attribute of the current Axes.
        

## _AxesBase._gci {doc}
Helper for `~matplotlib.pyplot.gci`; do not use elsewhere.

## _AxesBase.has_data {doc}

        Return whether any artists have been added to the Axes.

        This should not be used to determine whether the *dataLim*
        need to be updated, and may not actually be useful for
        anything.
        

## _AxesBase.add_artist {doc}

        Add an `.Artist` to the Axes; return the artist.

        Use `add_artist` only for artists for which there is no dedicated
        "add" method; and if necessary, use a method such as `update_datalim`
        to manually update the dataLim if the artist is to be included in
        autoscaling.

        If no ``transform`` has been specified when creating the artist (e.g.
        ``artist.get_transform() == None``) then the transform is set to
        ``ax.transData``.
        

## _AxesBase.add_child_axes {doc}

        Add an `.AxesBase` to the Axes' children; return the child Axes.

        This is the lowlevel version.  See `.axes.Axes.inset_axes`.
        

## _AxesBase.add_child_axes#assign:ax._axes {lead}
normally Axes have themselves as the Axes, but these need to have
their parent...
Need to bypass the getter...

## _AxesBase.add_collection {doc}

        Add a `.Collection` to the Axes; return the collection.
        

## _AxesBase.add_collection#if:autolim/call:self._unstale_viewLim {lead}
Make sure viewLim is not stale (mostly to match
pre-lazy-autoscale behavior, which is not really better).

## _AxesBase.add_collection#if:autolim/if:not np.isinf(datalim.minpos).all()/assign:points {lead}
By definition, if minpos (minimum positive value) is set
(i.e., non-inf), then min(points) <= minpos <= max(points),
and minpos would be superfluous. However, we add minpos to
the call so that self.dataLim will update its own minpos.
This ensures that log scales see the correct minimum.

## _AxesBase.add_image {doc}

        Add an `.AxesImage` to the Axes; return the image.
        

## _AxesBase.add_line {doc}

        Add a `.Line2D` to the Axes; return the line.
        

## _AxesBase._add_text {doc}

        Add a `.Text` to the Axes; return the text.
        

## _AxesBase._update_line_limits {doc}

        Figures out the data limit of the given line, updating self.dataLim.
        

## _AxesBase._update_line_limits#if:line_trf == self.transData/elif:any(line_trf.contains_branch_seperately(self.transData))/assign:trf_to_data {lead}
Compute the transform from line coordinates to data coordinates.

## _AxesBase._update_line_limits#if:line_trf == self.transData/elif:any(line_trf.contains_branch_seperately(self.transData))/if:self.transData.is_affine {lead}
If transData is affine we can use the cached non-affine component
of line's path (since the non-affine part of line_trf is
entirely encapsulated in trf_to_data).

## _AxesBase._update_line_limits#if:line_trf == self.transData/else/assign:data_path {lead}
For backwards compatibility we update the dataLim with the
coordinate range of the given path, even though the coordinate
systems are completely different. This may occur in situations
such as when ax.transAxes is passed through for absolute
positioning.

## _AxesBase._update_line_limits#if:self.name != "rectilinear"/if:updatex and line_trf == self.get_yaxis_transform() {lead}
This block is mostly intended to handle axvline in polar plots,
for which updatey would otherwise be True.

## _AxesBase.add_patch {doc}

        Add a `.Patch` to the Axes; return the patch.
        

## _AxesBase._update_patch_limits {doc}
Update the data limits for the given patch.

## _AxesBase._update_patch_limits#param:self {post}
hist can add zero height Rectangles, which is useful to keep
the bins, counts and patches lined up, but it throws off log
scaling.  We'll ignore rects with zero height or width in
the auto-scaling

## _AxesBase._update_patch_limits#if:isinstance(patch, mpatches.Rectangle) and ((not patch.get_width()) and (not patch.get_height())) {lead}
cannot check for '==0' since unitized data may not compare to zero
issue #2150 - we update the limits if patch has non zero width
or height.

## _AxesBase._update_patch_limits#assign:vertices {lead}
Get all vertices on the path
Loop through each segment to get extrema for Bezier curve sections

## _AxesBase._update_patch_limits#for:curve, code in p.iter_bezier(simplify=False)/assign:_, dzeros {lead}
Get distance along the curve of any extrema

## _AxesBase._update_patch_limits#for:curve, code in p.iter_bezier(simplify=False)/call:vertices.append {lead}
Calculate vertices of start, end and any extrema in between

## _AxesBase._update_patch_limits#if:self.name != "rectilinear"/if:updatex and patch_trf == self.get_yaxis_transform() {lead}
As in _update_line_limits, but for axvspan.

## _AxesBase.add_table {doc}

        Add a `.Table` to the Axes; return the table.
        

## _AxesBase.add_container {doc}

        Add a `.Container` to the Axes' containers; return the container.
        

## _AxesBase._unit_change_handler {doc}

        Process axis units changes: requests updates to data and view limits.
        

## _AxesBase._unit_change_handler#if:event is None {trail}
Allow connecting `self._unit_change_handler(name)`

## _AxesBase.relim {doc}

        Recompute the data limits based on current artists.

        At present, `.Collection` instances are not supported.

        Parameters
        ----------
        visible_only : bool, default: False
            Whether to exclude invisible artists.
        

## _AxesBase.relim#call:self.dataLim.ignore {lead}
Collections are deliberately not supported (yet); see
the TODO note in artists.py.

## _AxesBase.update_datalim {doc}

        Extend the `~.Axes.dataLim` Bbox to include the given points.

        If no data is set currently, the Bbox will ignore its limits and set
        the bound to be the bounds of the xydata (*xys*). Otherwise, it will
        compute the bounds of the union of its current data and the data in
        *xys*.

        Parameters
        ----------
        xys : 2D array-like
            The points to include in the data limits Bbox. This can be either
            a list of (x, y) tuples or a Nx2 array.

        updatex, updatey : bool, default: True
            Whether to update the x/y limits.
        

## _AxesBase._process_unit_info {doc}

        Set axis units based on *datasets* and *kwargs*, and optionally apply
        unit conversions to *datasets*.

        Parameters
        ----------
        datasets : list
            List of (axis_name, dataset) pairs (where the axis name is defined
            as in `._axis_map`).  Individual datasets can also be None
            (which gets passed through).
        kwargs : dict
            Other parameters from which unit info (i.e., the *xunits*,
            *yunits*, *zunits* (for 3D Axes), *runits* and *thetaunits* (for
            polar) entries) is popped, if present.  Note that this dict is
            mutated in-place!
        convert : bool, default: True
            Whether to return the original datasets or the converted ones.

        Returns
        -------
        list
            Either the original datasets if *convert* is False, or the
            converted ones if *convert* is True (the default).
        

## _AxesBase._process_unit_info#assign:datasets {lead}
The API makes datasets a list of pairs rather than an axis_name to
dataset mapping because it is sometimes necessary to process multiple
datasets for a single axis, and concatenating them may be tricky
(e.g. if some are scalars, etc.).

## _AxesBase._process_unit_info#for:axis_name, data in datasets/if:axis is not None and data is not None and not axis._have_units_and_converter() {lead}
Update from data if axis is already set but no unit is set yet.

## _AxesBase._process_unit_info#for:axis_name, axis in axis_map.items()/if:axis is None {lead}
Return if no axis is set.

## _AxesBase._process_unit_info#for:axis_name, axis in axis_map.items()/assign:units {lead}
Check for units in the kwargs, and if present update axis.

## _AxesBase._process_unit_info#for:axis_name, axis in axis_map.items()/if:self.name == "polar"/assign:polar_units {lead}
Special case: polar supports "thetaunits"/"runits".

## _AxesBase._process_unit_info#for:axis_name, axis in axis_map.items()/if:units != axis.units and units is not None/for:dataset_axis_name, data in datasets {lead}
If the units being set imply a different converter,
we need to update again.

## _AxesBase.in_axes {doc}

        Return whether the given event (in display coords) is in the Axes.
        

## _AxesBase.get_autoscale_on {doc}
Return True if each axis is autoscaled, False otherwise.

## _AxesBase.set_autoscale_on {doc}

        Set whether autoscaling is applied to each axis on the next draw or
        call to `.Axes.autoscale_view`.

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
No effect until next autoscaling, which will mark the Axes as stale.

## _AxesBase.set_xmargin {doc}

        Set padding of X data limits prior to autoscaling.

        *m* times the data interval will be added to each end of that interval
        before it is used in autoscaling.  If *m* is negative, this will clip
        the data range instead of expanding it.

        For example, if your data is in the range [0, 2], a margin of 0.1 will
        result in a range [-0.2, 2.2]; a margin of -0.1 will result in a range
        of [0.2, 1.8].

        Parameters
        ----------
        m : float greater than -0.5
        

## _AxesBase.set_ymargin {doc}

        Set padding of Y data limits prior to autoscaling.

        *m* times the data interval will be added to each end of that interval
        before it is used in autoscaling.  If *m* is negative, this will clip
        the data range instead of expanding it.

        For example, if your data is in the range [0, 2], a margin of 0.1 will
        result in a range [-0.2, 2.2]; a margin of -0.1 will result in a range
        of [0.2, 1.8].

        Parameters
        ----------
        m : float greater than -0.5
        

## _AxesBase.margins {doc}

        Set or retrieve autoscaling margins.

        The padding added to each limit of the Axes is the *margin*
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

        tight : bool or None, default: True
            The *tight* parameter is passed to `~.axes.Axes.autoscale_view`,
            which is executed after a margin is changed; the default
            here is *True*, on the assumption that when margins are
            specified, no additional padding to match tick marks is
            usually desired.  Setting *tight* to *None* preserves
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

        Set the zorder threshold for rasterization for vector graphics output.

        All artists with a zorder below the given value will be rasterized if
        they support rasterization.

        This setting is ignored for pixel-based output.

        See also :doc:`/gallery/misc/rasterization_demo`.

        Parameters
        ----------
        z : float or None
            The zorder below which artists are rasterized.
            If ``None`` rasterization based on zorder is deactivated.
        

## _AxesBase.get_rasterization_zorder {doc}
Return the zorder value below which artists will be rasterized.

## _AxesBase.autoscale {doc}

        Autoscale the axis view to the data (toggle).

        Convenience method for simple axis view autoscaling.
        It turns autoscaling on or off, and then,
        if autoscaling for either axis is on, it performs
        the autoscaling on the specified axis or Axes.

        Parameters
        ----------
        enable : bool or None, default: True
            True turns autoscaling on, False turns it off.
            None leaves the autoscaling state unchanged.
        axis : {'both', 'x', 'y'}, default: 'both'
            The axis on which to operate.  (For 3D Axes, *axis* can also be set
            to 'z', and 'both' refers to all three axes.)
        tight : bool or None, default: None
            If True, first set the margins to zero.  Then, this argument is
            forwarded to `~.axes.Axes.autoscale_view` (regardless of
            its value); see the description of its behavior there.
        

## _AxesBase.autoscale_view {doc}

        Autoscale the view limits using the data limits.

        Parameters
        ----------
        tight : bool or None
            If *True*, only expand the axis limits using the margins.  Note
            that unlike for `autoscale`, ``tight=True`` does *not* set the
            margins to zero.

            If *False* and :rc:`axes.autolimit_mode` is 'round_numbers', then
            after expansion by the margins, further expand the axis limits
            using the axis major locator.

            If None (the default), reuse the value set in the previous call to
            `autoscale_view` (the initial value is False, but the default style
            sets :rc:`axes.autolimit_mode` to 'data', in which case this
            behaves like True).

        scalex : bool, default: True
            Whether to autoscale the x-axis.

        scaley : bool, default: True
            Whether to autoscale the y-axis.

        Notes
        -----
        The autoscaling preserves any preexisting axis direction reversal.

        The data limits are not updated automatically when artist data are
        changed after the artist has been added to an Axes instance.  In that
        case, use :meth:`matplotlib.axes.Axes.relim` prior to calling
        autoscale_view.

        If the views of the Axes are fixed, e.g. via `set_xlim`, they will
        not be changed by autoscale_view().
        See :meth:`matplotlib.axes.Axes.autoscale` for an alternative.
        

## _AxesBase.autoscale_view.handle_single_axis#if:not (scale and axis._get_autoscale_on())/return {trail}
nothing to do...

## _AxesBase.autoscale_view.handle_single_axis#assign:values {lead}
Base autoscaling on finite data limits when there is at least one
finite data limit among all the shared_axes and intervals.

## _AxesBase.autoscale_view.handle_single_axis#if:values/elif:getattr(self._viewLim, f"mutated{name}")()/return {lead}
No data, but explicit viewLims already set:
in mutatedx or mutatedy.

## _AxesBase.autoscale_view.handle_single_axis#assign:locator {lead}
If x0 and x1 are nonfinite, get default limits from the locator.

## _AxesBase.autoscale_view.handle_single_axis#assign:minimum_minpos {lead}
Find the minimum minpos for use in the margin calculation.

## _AxesBase.autoscale_view.handle_single_axis#assign:tol {lead}
Prevent margin addition from crossing a sticky value.  A small
tolerance must be added due to floating point issues with
streamplot; it is defined relative to x0, x1, x1-x0 but has
no absolute term (e.g. "+1e-8") to avoid issues when working with
datasets where all values are tiny (less than 1e-8).

## _AxesBase.autoscale_view.handle_single_axis#assign:i0 {lead}
Index of largest element < x0 + tol, if any.

## _AxesBase.autoscale_view.handle_single_axis#assign:i1 {lead}
Index of smallest element > x1 - tol, if any.

## _AxesBase.autoscale_view.handle_single_axis#assign:transform {lead}
Add the margin in figure space and then transform back, to handle
non-linear scales.

## _AxesBase.autoscale_view.handle_single_axis#if:not np.isfinite(delta)/assign:delta {trail}
If a bound isn't finite, set margin to zero.

## _AxesBase.autoscale_view.handle_single_axis#if:x0bound is not None {lead}
Apply sticky bounds.

## _AxesBase.autoscale_view.handle_single_axis#call:set_bound/arg:x0 {post}
End of definition of internal function 'handle_single_axis'.

## _AxesBase._update_title_position {doc}

        Update the title position based on the bounding box enclosing
        all the ticklabels and x-axis spine and xlabel...
        

## _AxesBase._update_title_position#assign:axs {lead}
Need to check all our twins too, and all the children as well.

## _AxesBase._update_title_position#for:ax in self.child_axes {trail}
Child positions must be updated first.

## _AxesBase._update_title_position#for:title in titles~1/call:title.set_position {lead}
need to start again in case of window resizing

## _AxesBase._update_title_position#for:title in titles~1/for:ax in axs/if:bb is None/if:'outline' in ax.spines/assign:bb {lead}
Special case for colorbars:

## _AxesBase._update_title_position#for:title in titles~1/for:ax in axs/if:title.get_text()/call:ax.yaxis.get_tightbbox/arg:renderer {trail}
update offsetText

## _AxesBase._update_title_position#for:title in titles~1/if:top < 0/call:_log.debug {lead}
the top of Axes is not even on the figure, so don't try and
automatically place it.

## _AxesBase._update_title_position#for:title in titles~1/if:title.get_window_extent(renderer).ymin < top/if:title.get_window_extent(renderer).ymin < top {lead}
empirically, this doesn't always get the min to top,
so we need to adjust again.

## _AxesBase._update_title_position#for:title in titles~2/assign:x, _ {lead}
now line up all the titles at the highest baseline.

## _AxesBase.draw#decorator:martist.allow_rasterization {lead}
Drawing

## _AxesBase.draw#if:renderer is None {lead}
docstring inherited

## _AxesBase.draw#assign:self._stale {lead}
prevent triggering call backs during the draw process

## _AxesBase.draw#assign:locator {lead}
loop over self and child Axes...

## _AxesBase.draw#if:not (self.axison and self._frameon) {lead}
the frame draws the edges around the Axes patch -- we
decouple these so the patch can be in the background and the
frame in the foreground. Do this before drawing the axis
objects so that the spine has the opportunity to update them.

## _AxesBase.draw#assign:rasterization_zorder {lead}
rasterize artists with negative zorder
if the minimum zorder is negative, start rasterization

## _AxesBase.draw_artist {doc}

        Efficiently redraw a single artist.
        

## _AxesBase.redraw_in_frame {doc}

        Efficiently redraw Axes data, but not axis ticks, labels, etc.
        

## _AxesBase.get_frame_on {lead}
Axes rectangle characteristics

## _AxesBase.get_frame_on {doc}
Get whether the Axes rectangle patch is drawn.

## _AxesBase.set_frame_on {doc}

        Set whether the Axes rectangle patch is drawn.

        Parameters
        ----------
        b : bool
        

## _AxesBase.get_axisbelow {doc}

        Get whether axis ticks and gridlines are above or below most artists.

        Returns
        -------
        bool or 'line'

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
        

## _AxesBase.set_axisbelow#assign:self._axisbelow {lead}
Check that b is True, False or 'line'

## _AxesBase.grid {doc}

        Configure the grid lines.

        Parameters
        ----------
        visible : bool or None, optional
            Whether to show the grid lines.  If any *kwargs* are supplied, it
            is assumed you want the grid on and *visible* will be set to True.

            If *visible* is *None* and there are no *kwargs*, this toggles the
            visibility of the lines.

        which : {'major', 'minor', 'both'}, optional
            The grid lines to apply the changes on.

        axis : {'both', 'x', 'y'}, optional
            The axis to apply the changes on.

        **kwargs : `.Line2D` properties
            Define the line properties of the grid, e.g.::

                grid(color='r', linestyle='-', linewidth=2)

            Valid keyword arguments are:

            %(Line2D:kwdoc)s

        Notes
        -----
        The axis is drawn as a unit, so the effective zorder for drawing the
        grid is determined by the zorder of each axis, not by the zorder of the
        `.Line2D` objects comprising the grid.  Therefore, to set grid zorder,
        use `.set_axisbelow` or, for more control, call the
        `~.Artist.set_zorder` method of each axis.
        

## _AxesBase.ticklabel_format {doc}

        Configure the `.ScalarFormatter` used by default for linear Axes.

        If a parameter is not set, the corresponding property of the formatter
        is left unchanged.

        Parameters
        ----------
        axis : {'x', 'y', 'both'}, default: 'both'
            The axis to configure.  Only major ticks are affected.

        style : {'sci', 'scientific', 'plain'}
            Whether to use scientific notation.
            The formatter default is to use scientific notation.

        scilimits : pair of ints (m, n)
            Scientific notation is used only for numbers outside the range
            10\ :sup:`m` to 10\ :sup:`n` (and only if the formatter is
            configured to use scientific notation at all).  Use (0, 0) to
            include all numbers.  Use (m, m) where m != 0 to fix the order of
            magnitude to 10\ :sup:`m`.
            The formatter default is :rc:`axes.formatter.limits`.

        useOffset : bool or float
            If True, the offset is calculated as needed.
            If False, no offset is used.
            If a numeric value, it sets the offset.
            The formatter default is :rc:`axes.formatter.useoffset`.

        useLocale : bool
            Whether to format the number using the current locale or using the
            C (English) locale.  This affects e.g. the decimal separator.  The
            formatter default is :rc:`axes.formatter.use_locale`.

        useMathText : bool
            Render the offset and scientific notation in mathtext.
            The formatter default is :rc:`axes.formatter.use_mathtext`.

        Raises
        ------
        AttributeError
            If the current formatter is not a `.ScalarFormatter`.
        

## _AxesBase.ticklabel_format#if:scilimits is not None/try/expr:m + n + 1 {trail}
check that both are numbers

## _AxesBase.locator_params {doc}

        Control behavior of major tick locators.

        Because the locator is involved in autoscaling, `~.Axes.autoscale_view`
        is called automatically after the parameters are changed.

        Parameters
        ----------
        axis : {'both', 'x', 'y'}, default: 'both'
            The axis on which to operate.  (For 3D Axes, *axis* can also be
            set to 'z', and 'both' refers to all three axes.)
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
            used by default for linear.

        Examples
        --------
        When plotting small subplots, one might want to reduce the maximum
        number of ticks and use tight bounds, for example::

            ax.locator_params(tight=True, nbins=4)

        

## _AxesBase.tick_params {doc}

        Change the appearance of ticks, tick labels, and gridlines.

        Tick properties that are not explicitly set using the keyword
        arguments remain unchanged unless *reset* is True. For the current
        style settings, see `.Axis.get_tick_params`.

        Parameters
        ----------
        axis : {'x', 'y', 'both'}, default: 'both'
            The axis to which the parameters are applied.
        which : {'major', 'minor', 'both'}, default: 'major'
            The group of ticks to which the parameters are applied.
        reset : bool, default: False
            Whether to reset the ticks to defaults before updating them.

        Other Parameters
        ----------------
        direction : {'in', 'out', 'inout'}
            Puts ticks inside the Axes, outside the Axes, or both.
        length : float
            Tick length in points.
        width : float
            Tick width in points.
        color : color
            Tick color.
        pad : float
            Distance in points between tick and label.
        labelsize : float or str
            Tick label font size in points or as a string (e.g., 'large').
        labelcolor : color
            Tick label color.
        colors : color
            Tick color and label color.
        zorder : float
            Tick and label zorder.
        bottom, top, left, right : bool
            Whether to draw the respective ticks.
        labelbottom, labeltop, labelleft, labelright : bool
            Whether to draw the respective tick labels.
        labelrotation : float
            Tick label rotation
        grid_color : color
            Gridline color.
        grid_alpha : float
            Transparency of gridlines: 0 (transparent) to 1 (opaque).
        grid_linewidth : float
            Width of gridlines in points.
        grid_linestyle : str
            Any valid `.Line2D` line style spec.

        Examples
        --------
        ::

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
        

## _AxesBase.get_xlabel {lead}
data limits, ticks, tick labels, and formatting

## _AxesBase.get_xlabel {doc}

        Get the xlabel text string.
        

## _AxesBase.set_xlabel {doc}

        Set the label for the x-axis.

        Parameters
        ----------
        xlabel : str
            The label text.

        labelpad : float, default: :rc:`axes.labelpad`
            Spacing in points from the Axes bounding box including ticks
            and tick labels.  If None, the previous value is left as is.

        loc : {'left', 'center', 'right'}, default: :rc:`xaxis.labellocation`
            The label position. This is a high-level alternative for passing
            parameters *x* and *horizontalalignment*.

        Other Parameters
        ----------------
        **kwargs : `.Text` properties
            `.Text` properties control the appearance of the label.

        See Also
        --------
        text : Documents the properties supported by `.Text`.
        

## _AxesBase.invert_xaxis {doc}

        Invert the x-axis.

        See Also
        --------
        xaxis_inverted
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

        This method will honor axis inversion regardless of parameter order.
        It will not change the autoscaling setting (`.get_autoscalex_on()`).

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
        .Axes.set_xlim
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
        

## _AxesBase.get_ylabel {doc}

        Get the ylabel text string.
        

## _AxesBase.set_ylabel {doc}

        Set the label for the y-axis.

        Parameters
        ----------
        ylabel : str
            The label text.

        labelpad : float, default: :rc:`axes.labelpad`
            Spacing in points from the Axes bounding box including ticks
            and tick labels.  If None, the previous value is left as is.

        loc : {'bottom', 'center', 'top'}, default: :rc:`yaxis.labellocation`
            The label position. This is a high-level alternative for passing
            parameters *y* and *horizontalalignment*.

        Other Parameters
        ----------------
        **kwargs : `.Text` properties
            `.Text` properties control the appearance of the label.

        See Also
        --------
        text : Documents the properties supported by `.Text`.
        

## _AxesBase.invert_yaxis {doc}

        Invert the y-axis.

        See Also
        --------
        yaxis_inverted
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

        This method will honor axis inversion regardless of parameter order.
        It will not change the autoscaling setting (`.get_autoscaley_on()`).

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
        .Axes.set_ylim
        set_ybound, get_ybound
        invert_yaxis, yaxis_inverted

        Notes
        -----
        The y-axis may be inverted, in which case the *bottom* value
        will be greater than the *top* value.
        

## _AxesBase.format_xdata {doc}

        Return *x* formatted as an x-value.

        This function will use the `.fmt_xdata` attribute if it is not None,
        else will fall back on the xaxis major formatter.
        

## _AxesBase.format_ydata {doc}

        Return *y* formatted as a y-value.

        This function will use the `.fmt_ydata` attribute if it is not None,
        else will fall back on the yaxis major formatter.
        

## _AxesBase.format_coord {doc}
Return a format string formatting the *x*, *y* coordinates.

## _AxesBase.minorticks_on {doc}

        Display minor ticks on the Axes.

        Displaying minor ticks may reduce performance; you may turn them off
        using `minorticks_off()` if drawing speed is a problem.
        

## _AxesBase.minorticks_off {doc}
Remove minor ticks from the Axes.

## _AxesBase.can_zoom {lead}
Interactive manipulation

## _AxesBase.can_zoom {doc}

        Return whether this Axes supports the zoom box button functionality.
        

## _AxesBase.can_pan {doc}

        Return whether this Axes supports any pan/zoom button functionality.
        

## _AxesBase.get_navigate {doc}

        Get whether the Axes responds to navigation commands.
        

## _AxesBase.set_navigate {doc}

        Set whether the Axes responds to navigation toolbar commands.

        Parameters
        ----------
        b : bool
        

## _AxesBase.get_navigate_mode {doc}

        Get the navigation toolbar button status: 'PAN', 'ZOOM', or None.
        

## _AxesBase.set_navigate_mode {doc}

        Set the navigation toolbar button status.

        .. warning::
            This is not a user-API function.

        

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
        

## _AxesBase._prepare_view_from_bbox {doc}

        Helper function to prepare the new bounds from a bbox.

        This helper function returns the new x and y bounds from the zoom
        bbox. This a convenience method to abstract the bbox logic
        out of the base setter.
        

## _AxesBase._prepare_view_from_bbox#if:len(bbox) == 3/assign:xp, yp, scl {trail}
Zooming code

## _AxesBase._prepare_view_from_bbox#if:len(bbox) == 3/if:scl == 0 {trail}
Should not happen

## _AxesBase._prepare_view_from_bbox#if:len(bbox) == 3/assign:(xmin, ymin), (xmax, ymax) {lead}
get the limits of the axes

## _AxesBase._prepare_view_from_bbox#if:len(bbox) == 3/assign:xwidth {lead}
set the range

## _AxesBase._prepare_view_from_bbox#if:len(bbox) == 3/elif:len(bbox) != 4/call:_api.warn_external {lead}
should be len 3 or 4 but nothing else

## _AxesBase._prepare_view_from_bbox#assign:xmin0, xmax0 {lead}
Original limits.

## _AxesBase._prepare_view_from_bbox#assign:startx, starty, stopx, stopy {lead}
The zoom box in screen coords.

## _AxesBase._prepare_view_from_bbox#assign:(startx, starty), (stopx, stopy) {lead}
Convert to data coords.

## _AxesBase._prepare_view_from_bbox#assign:xmin, xmax {lead}
Clip to axes limits.

## _AxesBase._prepare_view_from_bbox#if:twinx or mode == "y" {lead}
Don't double-zoom twinned axes or if zooming only the other axis.

## _AxesBase._prepare_view_from_bbox#if:direction == "in"/elif:direction == "out"/assign:sxmin0, sxmax0, sxmin, sxmax/arg:[xmin0, xmax0, xmin, xmax]/item:xmin0 {trail}
To screen space.

## _AxesBase._prepare_view_from_bbox#if:direction == "in"/elif:direction == "out"/assign:factor~1 {trail}
Unzoom factor.

## _AxesBase._prepare_view_from_bbox#if:direction == "in"/elif:direction == "out"/assign:sxmin1 {lead}
Move original bounds away by
(factor) x (distance between unzoom box and Axes bbox).

## _AxesBase._prepare_view_from_bbox#if:direction == "in"/elif:direction == "out"/assign:new_xbound {lead}
And back to data space.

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
              (xp, yp) is the center of zooming and scl the scale factor to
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
        

## _AxesBase.start_pan {doc}

        Called when a pan operation has started.

        Parameters
        ----------
        x, y : float
            The mouse coordinates in display coords.
        button : `.MouseButton`
            The pressed mouse button.

        Notes
        -----
        This is intended to be overridden by new projection types.
        

## _AxesBase.end_pan {doc}

        Called when a pan operation completes (when the mouse button is up.)

        Notes
        -----
        This is intended to be overridden by new projection types.
        

## _AxesBase._get_pan_points {doc}

        Helper function to return the new points after a pan.

        This helper function returns the points on the axis after a pan has
        occurred. This is a convenience method to abstract the pan logic
        out of the base setter.
        

## _AxesBase._get_pan_points#assign:points[~valid] {lead}
Just ignore invalid limits (typically, underflow in log-scale).

## _AxesBase.drag_pan {doc}

        Called when the mouse moves during a pan operation.

        Parameters
        ----------
        button : `.MouseButton`
            The pressed mouse button.
        key : str or None
            The pressed key, if any.
        x, y : float
            The mouse coordinates in display coords.

        Notes
        -----
        This is intended to be overridden by new projection types.
        

## _AxesBase.get_children#return {lead}
docstring inherited.

## _AxesBase.contains#assign:inside, info {lead}
docstring inherited.

## _AxesBase.contains_point {doc}

        Return whether *point* (pair of pixel coordinates) is inside the Axes
        patch.
        

## _AxesBase.get_default_bbox_extra_artists {doc}

        Return a default list of artists that are used for the bounding box
        calculation.

        Artists are excluded either by not being visible or
        ``artist.set_in_layout(False)``.
        

## _AxesBase.get_default_bbox_extra_artists#for:axis in self._axis_map.values()/call:artists.remove {lead}
axis tight bboxes are calculated separately inside
Axes.get_tightbbox() using for_layout_only=True

## _AxesBase.get_default_bbox_extra_artists#if:not (self.axison and self._frameon)/for:spine in self.spines.values() {lead}
don't do bbox on spines if frame not on.

## _AxesBase.get_default_bbox_extra_artists#assign:noclip {lead}
always include types that do not internally implement clipping
to Axes. may have clip_on set to True and clip_box equivalent
to ax.bbox but then ignore these properties during draws.

## _AxesBase.get_tightbbox {doc}

        Return the tight bounding box of the Axes, including axis and their
        decorators (xlabel, title, etc).

        Artists that have ``artist.set_in_layout(False)`` are not included
        in the bbox.

        Parameters
        ----------
        renderer : `.RendererBase` subclass
            renderer that will be used to draw the figures (i.e.
            ``fig.canvas.get_renderer()``)

        bbox_extra_artists : list of `.Artist` or ``None``
            List of artists to include in the tight bounding box.  If
            ``None`` (default), then all artist children of the Axes are
            included in the tight bounding box.

        call_axes_locator : bool, default: True
            If *call_axes_locator* is ``False``, it does not call the
            ``_axes_locator`` attribute, which is necessary to get the correct
            bounding box. ``call_axes_locator=False`` can be used if the
            caller is only interested in the relative size of the tightbbox
            compared to the Axes bbox.

        for_layout_only : default: False
            The bounding box will *not* include the x-extent of the title and
            the xlabel, or the y-extent of the ylabel.

        Returns
        -------
        `.BboxBase`
            Bounding box in figure pixel coordinates.

        See Also
        --------
        matplotlib.axes.Axes.get_window_extent
        matplotlib.axis.Axis.get_tightbbox
        matplotlib.spines.Spine.get_window_extent
        

## _AxesBase.get_tightbbox#for:title in [self.title, self._left_title, self._right_title]/if:title.get_visible()/if:for_layout_only and bt.width > 0/assign:bt.x0 {lead}
make the title bbox 1 pixel wide so its width
is not accounted for in bbox calculations in
tight/constrained_layout

## _AxesBase._make_twin_axes {doc}
Make a twinx Axes of self. This is used for twinx and twiny.

## _AxesBase._make_twin_axes#if:'sharex' in kwargs and 'sharey' in kwargs/if:kwargs["sharex"] is not self and kwargs["sharey"] is not self {lead}
The following line is added in v2.2 to avoid breaking Seaborn,
which currently uses this internal API.

## _AxesBase.twinx {doc}

        Create a twin Axes sharing the xaxis.

        Create a new Axes with an invisible x-axis and an independent
        y-axis positioned opposite to the original one (i.e. at right). The
        x-axis autoscale setting will be inherited from the original
        Axes.  To ensure that the tick marks of both y-axes align, see
        `~matplotlib.ticker.LinearLocator`.

        Returns
        -------
        Axes
            The newly created Axes instance

        Notes
        -----
        For those who are 'picking' artists while using twinx, pick
        events are only called for the artists in the top-most Axes.
        

## _AxesBase.twiny {doc}

        Create a twin Axes sharing the yaxis.

        Create a new Axes with an invisible y-axis and an independent
        x-axis positioned opposite to the original one (i.e. at top). The
        y-axis autoscale setting will be inherited from the original Axes.
        To ensure that the tick marks of both x-axes align, see
        `~matplotlib.ticker.LinearLocator`.

        Returns
        -------
        Axes
            The newly created Axes instance

        Notes
        -----
        For those who are 'picking' artists while using twiny, pick
        events are only called for the artists in the top-most Axes.
        

## _AxesBase.get_shared_x_axes {doc}
Return an immutable view on the shared x-axes Grouper.

## _AxesBase.get_shared_y_axes {doc}
Return an immutable view on the shared y-axes Grouper.

## _AxesBase.label_outer {doc}

        Only show "outer" labels and tick labels.

        x-labels are only kept for subplots on the last row (or first row, if
        labels are on the top side); y-labels only for subplots on the first
        column (or last column, if labels are on the right side).
        

## _AxesBase._label_outer_xaxis#if:check_patch and not isinstance(self.patch, mpl.patches.Rectangle) {lead}
see documentation in label_outer.

## _AxesBase._label_outer_xaxis#if:not ss.is_first_row() {trail}
Remove top label/ticklabels/offsettext.

## _AxesBase._label_outer_xaxis#if:not ss.is_last_row() {trail}
Remove bottom label/ticklabels/offsettext.

## _AxesBase._label_outer_yaxis#if:check_patch and not isinstance(self.patch, mpl.patches.Rectangle) {lead}
see documentation in label_outer.

## _AxesBase._label_outer_yaxis#if:not ss.is_first_col() {trail}
Remove left label/ticklabels/offsettext.

## _AxesBase._label_outer_yaxis#if:not ss.is_last_col() {trail}
Remove right label/ticklabels/offsettext.

## _draw_rasterized {doc}

    A helper function for rasterizing the list of artists.

    The bookkeeping to track if we are or are not in rasterizing mode
    with the mixed-mode backends is relatively complicated and is now
    handled in the matplotlib.artist.allow_rasterization decorator.

    This helper defines the absolute minimum methods and attributes on a
    shim class to be compatible with that decorator and then uses it to
    rasterize the list of artists.

    This is maybe too-clever, but allows us to re-use the same code that is
    used on normal artists to participate in the "are we rasterizing"
    accounting.

    Please do not use this outside of the "rasterize below a given zorder"
    functionality of Axes.

    Parameters
    ----------
    figure : matplotlib.figure.Figure
        The figure all of the artists belong to (not checked).  We need this
        because we can at the figure level suppress composition and insert each
        rasterized artist as its own image.

    artists : List[matplotlib.artist.Artist]
        The list of Artists to be rasterized.  These are assumed to all
        be in the same Figure.

    renderer : matplotlib.backendbases.RendererBase
        The currently active renderer

    Returns
    -------
    None

    
