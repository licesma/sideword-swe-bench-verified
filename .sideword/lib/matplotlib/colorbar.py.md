---
style: numpy
---

## <module> {doc}

Colorbars are a visualization of the mapping from scalar values to colors.
In Matplotlib they are drawn into a dedicated `~.axes.Axes`.

.. note::
   Colorbars are typically created through `.Figure.colorbar` or its pyplot
   wrapper `.pyplot.colorbar`, which internally use `.Colorbar` together with
   `.make_axes_gridspec` (for `.GridSpec`-positioned axes) or `.make_axes` (for
   non-`.GridSpec`-positioned axes).

   End-users most likely won't need to directly use this module's API.


## _set_ticks_on_axis_warn#call:_api.warn_external {lead}
a top level function which gets put in at the axes'
set_xticks and set_yticks by Colorbar.__init__.

## _ColorbarSpine.get_window_extent#return {lead}
This Spine has no Axis associated with it, and doesn't need to adjust
its location, so we can directly get the window extent from the
super-super-class.

## _ColorbarAxesLocator {doc}

    Shrink the axes if there are triangular or rectangular extends.
    

## _ColorbarAxesLocator.__call__#if:hasattr(ax, '_colorbar_info') {lead}
we need to reset the aspect ratio of the axes to account
of the extends...

## _ColorbarAxesLocator.__call__#if:self._cbar.orientation == 'vertical' {lead}
now shrink and/or offset to take into account the
extend tri/rectangles.

## _ColorbarAxesLocator.get_subplotspec#return {lead}
make tight_layout happy..

## Colorbar {doc}

    Draw a colorbar in an existing axes.

    Typically, colorbars are created using `.Figure.colorbar` or
    `.pyplot.colorbar` and associated with `.ScalarMappable`\s (such as an
    `.AxesImage` generated via `~.axes.Axes.imshow`).

    In order to draw a colorbar not associated with other elements in the
    figure, e.g. when showing a colormap by itself, one can create an empty
    `.ScalarMappable`, or directly pass *cmap* and *norm* instead of *mappable*
    to `Colorbar`.

    Useful public methods are :meth:`set_label` and :meth:`add_lines`.

    Attributes
    ----------
    ax : `~matplotlib.axes.Axes`
        The `~.axes.Axes` instance in which the colorbar is drawn.
    lines : list
        A list of `.LineCollection` (empty if no lines were drawn).
    dividers : `.LineCollection`
        A LineCollection (empty if *drawedges* is ``False``).

    Parameters
    ----------
    ax : `~matplotlib.axes.Axes`
        The `~.axes.Axes` instance in which the colorbar is drawn.

    mappable : `.ScalarMappable`
        The mappable whose colormap and norm will be used.

        To show the under- and over- value colors, the mappable's norm should
        be specified as ::

            norm = colors.Normalize(clip=False)

        To show the colors versus index instead of on a 0-1 scale, use::

            norm=colors.NoNorm()

    cmap : `~matplotlib.colors.Colormap`, default: :rc:`image.cmap`
        The colormap to use.  This parameter is ignored, unless *mappable* is
        None.

    norm : `~matplotlib.colors.Normalize`
        The normalization to use.  This parameter is ignored, unless *mappable*
        is None.

    alpha : float
        The colorbar transparency between 0 (transparent) and 1 (opaque).

    orientation : None or {'vertical', 'horizontal'}
        If None, use the value determined by *location*. If both
        *orientation* and *location* are None then defaults to 'vertical'.

    ticklocation : {'auto', 'left', 'right', 'top', 'bottom'}
        The location of the colorbar ticks. The *ticklocation* must match
        *orientation*. For example, a horizontal colorbar can only have ticks
        at the top or the bottom. If 'auto', the ticks will be the same as
        *location*, so a colorbar to the left will have ticks to the left. If
        *location* is None, the ticks will be at the bottom for a horizontal
        colorbar and at the right for a vertical.

    drawedges : bool
        Whether to draw lines at color boundaries.

    filled : bool

    %(_colormap_kw_doc)s

    location : None or {'left', 'right', 'top', 'bottom'}
        Set the *orientation* and *ticklocation* of the colorbar using a
        single argument. Colorbars on the left and right are vertical,
        colorbars at the top and bottom are horizontal. The *ticklocation* is
        the same as *location*, so if *location* is 'top', the ticks are on
        the top. *orientation* and/or *ticklocation* can be provided as well
        and overrides the value set by *location*, but there will be an error
        for incompatible combinations.

        .. versionadded:: 3.7
    

## Colorbar.n_rasterize {trail}
rasterize solids if number of colors >= n_rasterize

## Colorbar.__init__#param:spacing {trail}
uniform or proportional

## Colorbar.__init__#if:mappable.get_array() is not None {lead}
Ensure the given mappable's norm has appropriate vmin and vmax
set even if mappable.draw has not yet been called.

## Colorbar.__init__#call:self.set_alpha {lead}
Call set_alpha to handle array-like alphas properly

## Colorbar.__init__#if:isinstance(format, str)/try {lead}
Check format between FormatStrFormatter and StrMethodFormatter

## Colorbar.__init__#if:isinstance(format, str)/else/assign:self._formatter {trail}
Assume it is a Formatter or None

## Colorbar.__init__#assign:self.ax._colorbar {lead}
Link the Axes and Colorbar for interactive use

## Colorbar.__init__#if:isinstance(self.norm, (colors.BoundaryNorm, colors.NoNorm)) or isinstance(self.mappable, contour.ContourSet) {lead}
Don't navigate on any of these types of mappables

## Colorbar._interactive_funcs {lead}
These are the functions that set up interactivity on this colorbar

## Colorbar.__init__#assign:self.ax.cla {lead}
Set the cla function to the cbar's method to override it

## Colorbar._extend_cid1 {lead}
Callbacks for the extend calculations to handle inverting the axis

## Colorbar.locator~1 {doc}
Major tick `.Locator` for the colorbar.

## Colorbar.minorlocator~1 {doc}
Minor tick `.Locator` for the colorbar.

## Colorbar.formatter~1 {doc}
Major tick label `.Formatter` for the colorbar.

## Colorbar.minorformatter~1 {doc}
Minor tick `.Formatter` for the colorbar.

## Colorbar._cbar_cla {doc}
Function to clear the interactive colorbar state.

## Colorbar._cbar_cla#del:self.ax.cla {lead}
We now restore the old cla() back and can call it directly

## Colorbar.update_normal {doc}

        Update solid patches, lines, etc.

        This is meant to be called when the norm of the image or contour plot
        to which this colorbar belongs changes.

        If the norm on the mappable is different than before, this resets the
        locator and formatter for the axis, so if these have been customized,
        they will need to be customized again.  However, if the norm only
        changes values of *vmin*, *vmax* or *cmap* then the old formatter
        and locator will be preserved.
        

## Colorbar.draw_all {doc}

        Calculate any free parameters based on the current cmap and norm,
        and do all the drawing.
        

## Colorbar._draw_all {doc}

        Calculate any free parameters based on the current cmap and norm,
        and do all the drawing.
        

## Colorbar._draw_all#call:self._process_values {lead}
Set self._boundaries and self._values, including extensions.
self._boundaries are the edges of each square of color, and
self._values are the value to map into the norm to get the
color:

## Colorbar._draw_all#assign:self.vmin, self.vmax {lead}
Set self.vmin and self.vmax to first and last boundary, excluding
extensions:

## Colorbar._draw_all#assign:X, Y {lead}
Compute the X/Y mesh.

## Colorbar._draw_all#call:self._do_extends {lead}
draw the extend triangles, and shrink the inner axes to accommodate.
also adds the outline path to self.outline spine:

## Colorbar._draw_all#if:self._long_axis().get_inverted()/assign:lower, upper {lead}
If the axis is inverted, we need to swap the vmin/vmax

## Colorbar._draw_all#call:self.update_ticks {lead}
set up the tick locators and formatters.  A bit complicated because
boundary norms + uniform spacing requires a manual locator.

## Colorbar._add_solids {doc}
Draw the colors; optionally add separators.

## Colorbar._add_solids#if:self.solids is not None {lead}
Cleanup previously set artists.

## Colorbar._add_solids#assign:mappable {lead}
Add new artist(s), based on mappable type.  Use individual patches if
hatching is needed, pcolormesh otherwise.

## Colorbar._update_dividers#if:self.orientation == 'vertical'~1 {lead}
Place all *internal* dividers.

## Colorbar._update_dividers#if:self._extend_lower() {lead}
And then add outer dividers if extensions are on.

## Colorbar._add_solids_patches#assign:hatches {trail}
Have enough hatches.

## Colorbar._add_solids_patches#if:self._extend_lower()/assign:hatches {lead}
remove first hatch that goes into the extend patch

## Colorbar._do_extends {doc}

        Add the extend tri/rectangles on the outside of the axes.

        ax is unused, but required due to the callbacks on xlim/ylim changed
        

## Colorbar._do_extends#for:patch in self._extend_patches {lead}
Clean up any previous extend patches

## Colorbar._do_extends#assign:_, extendlen {lead}
extend lengths are fraction of the *inner* part of colorbar,
not the total colorbar:

## Colorbar._do_extends#if:not self.extendrect {lead}
xyout is the outline of the colorbar including the extend patches:

## Colorbar._do_extends#if:not self.extendrect/assign:xyout {lead}
triangle:

## Colorbar._do_extends#if:not self.extendrect/else/assign:xyout {lead}
rectangle:

## Colorbar._do_extends#call:self.outline.set_xy {lead}
xyout is the path for the spine:

## Colorbar._do_extends#assign:mappable {lead}
Make extend triangles or rectangles filled patches.  These are
defined in the outer parent axes' coordinates:

## Colorbar._do_extends#if:self._extend_lower()/if:not self.extendrect/assign:xy {lead}
triangle

## Colorbar._do_extends#if:self._extend_lower()/if:not self.extendrect/else/assign:xy {lead}
rectangle

## Colorbar._do_extends#if:self._extend_lower()/assign:val {lead}
add the patch

## Colorbar._do_extends#if:self._extend_lower()/assign:patch/arg:zorder {lead}
Place it right behind the standard patches, which is
needed if we updated the extends

## Colorbar._do_extends#if:self._extend_lower()/assign:hatches {lead}
remove first hatch that goes into the extend patch

## Colorbar._do_extends#if:self._extend_upper()/if:not self.extendrect/assign:xy {lead}
triangle

## Colorbar._do_extends#if:self._extend_upper()/if:not self.extendrect/else/assign:xy {lead}
rectangle

## Colorbar._do_extends#if:self._extend_upper()/assign:val {lead}
add the patch

## Colorbar._do_extends#if:self._extend_upper()/assign:patch/arg:zorder {lead}
Place it right behind the standard patches, which is
needed if we updated the extends

## Colorbar.add_lines {doc}

        Draw lines on the colorbar.

        The lines are appended to the list :attr:`lines`.

        Parameters
        ----------
        levels : array-like
            The positions of the lines.
        colors : color or list of colors
            Either a single color applying to all lines or one color value for
            each line.
        linewidths : float or array-like
            Either a single linewidth applying to all lines or one linewidth
            for each line.
        erase : bool, default: True
            Whether to remove any previously added lines.

        Notes
        -----
        Alternatively, this method can also be called with the signature
        ``colorbar.add_lines(contour_set, erase=True)``, in which case
        *levels*, *colors*, and *linewidths* are taken from *contour_set*.
        

## Colorbar.add_lines#if:"CS" in params/return {lead}
TODO: Make colorbar lines auto-follow changes in contour lines.

## Colorbar.add_lines#assign:fac {lead}
make a clip path that is just a linewidth bigger than the axes...

## Colorbar.add_lines#assign:xy~2 {lead}
do in inches:

## Colorbar.add_lines#assign:xy~3 {lead}
back to axes units...

## Colorbar.update_ticks {doc}

        Set up the ticks and ticklabels. This should not be needed by users.
        

## Colorbar.update_ticks#call:self._get_ticker_locator_formatter {lead}
Get the locator and formatter; defaults to self._locator if not None.

## Colorbar._get_ticker_locator_formatter {doc}

        Return the ``locator`` and ``formatter`` of the colorbar.

        If they have not been defined (i.e. are *None*), the formatter and
        locator are retrieved from the axis, or from the value of the
        boundaries for a boundary norm.

        Called by update_ticks...
        

## Colorbar._get_ticker_locator_formatter#if:isinstance(self.norm, colors.BoundaryNorm)/elif:isinstance(self.norm, colors.NoNorm)/if:locator is None/assign:nv {lead}
put ticks on integers between the boundaries of NoNorm

## Colorbar._get_ticker_locator_formatter#if:isinstance(self.norm, colors.BoundaryNorm)/else {trail}
most cases:

## Colorbar._get_ticker_locator_formatter#if:isinstance(self.norm, colors.BoundaryNorm)/else/if:locator is None/assign:locator {lead}
we haven't set the locator explicitly, so use the default
for this axis:

## Colorbar.set_ticks {doc}

        Set tick locations.

        Parameters
        ----------
        ticks : list of floats
            List of tick locations.
        labels : list of str, optional
            List of tick labels. If not set, the labels show the data value.
        minor : bool, default: False
            If ``False``, set the major ticks; if ``True``, the minor ticks.
        **kwargs
            `.Text` properties for the labels. These take effect only if you
            pass *labels*. In other cases, please use `~.Axes.tick_params`.
        

## Colorbar.get_ticks {doc}

        Return the ticks as a list of locations.

        Parameters
        ----------
        minor : boolean, default: False
            if True return the minor ticks.
        

## Colorbar.set_ticklabels {doc}

        [*Discouraged*] Set tick labels.

        .. admonition:: Discouraged

            The use of this method is discouraged, because of the dependency
            on tick positions. In most cases, you'll want to use
            ``set_ticks(positions, labels=labels)`` instead.

            If you are using this method, you should always fix the tick
            positions before, e.g. by using `.Colorbar.set_ticks` or by
            explicitly setting a `~.ticker.FixedLocator` on the long axis
            of the colorbar. Otherwise, ticks are free to move and the
            labels may end up in unexpected positions.

        Parameters
        ----------
        ticklabels : sequence of str or of `.Text`
            Texts for labeling each tick location in the sequence set by
            `.Colorbar.set_ticks`; the number of labels must match the number
            of locations.

        update_ticks : bool, default: True
            This keyword argument is ignored and will be removed.
            Deprecated

         minor : bool
            If True, set minor ticks instead of major ticks.

        **kwargs
            `.Text` properties for the labels.
        

## Colorbar.minorticks_on {doc}

        Turn on colorbar minor ticks.
        

## Colorbar.minorticks_off {doc}
Turn the minor ticks of the colorbar off.

## Colorbar.set_label {doc}

        Add a label to the long axis of the colorbar.

        Parameters
        ----------
        label : str
            The label text.
        loc : str, optional
            The location of the label.

            - For horizontal orientation one of {'left', 'center', 'right'}
            - For vertical orientation one of {'bottom', 'center', 'top'}

            Defaults to :rc:`xaxis.labellocation` or :rc:`yaxis.labellocation`
            depending on the orientation.
        **kwargs
            Keyword arguments are passed to `~.Axes.set_xlabel` /
            `~.Axes.set_ylabel`.
            Supported keywords are *labelpad* and `.Text` properties.
        

## Colorbar.set_alpha {doc}

        Set the transparency between 0 (transparent) and 1 (opaque).

        If an array is provided, *alpha* will be set to None to use the
        transparency values associated with the colormap.
        

## Colorbar._set_scale {doc}

        Set the colorbar long axis scale.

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
        

## Colorbar.remove {doc}

        Remove this colorbar from the figure.

        If the colorbar was created with ``use_gridspec=True`` the previous
        gridspec is restored.
        

## Colorbar.remove#call:self.ax.callbacks.disconnect~1 {lead}
Remove the extension callbacks

## Colorbar.remove#try~2/except:AttributeError/assign:pos {lead}
use_gridspec was False

## Colorbar.remove#try~2/else/call:ax.set_subplotspec {lead}
use_gridspec was True

## Colorbar._process_values {doc}

        Set `_boundaries` and `_values` based on the self.boundaries and
        self.values if not None, or based on the size of the colormap and
        the vmin/vmax of the norm.
        

## Colorbar._values {lead}
set self._boundaries from the values...

## Colorbar._process_values#if:self.values is not None/if:self.boundaries is None/assign:b {lead}
bracket values by 1/2 dv:

## Colorbar._process_values#if:isinstance(self.norm, colors.BoundaryNorm) {lead}
otherwise values are set from the boundaries

## Colorbar._process_values#if:isinstance(self.norm, colors.BoundaryNorm)/elif:isinstance(self.norm, colors.NoNorm)/assign:b {lead}
NoNorm has N blocks, so N+1 boundaries, centered on integers:

## Colorbar._process_values#if:isinstance(self.norm, colors.BoundaryNorm)/else/assign:N {lead}
otherwise make the boundaries from the size of the cmap:

## Colorbar._process_values#if:self._extend_lower() {lead}
add extra boundaries if needed:

## Colorbar._process_values#if:not self.norm.scaled() {lead}
transform from 0-1 to vmin-vmax:

## Colorbar._mesh {doc}

        Return the coordinate arrays for the colorbar pcolormesh/patches.

        These are scaled between vmin and vmax, and already handle colorbar
        orientation.
        

## Colorbar._mesh#if:isinstance(self.norm, (colors.BoundaryNorm, colors.NoNorm)) or self.boundaries is not None {lead}
Use the vmin and vmax of the colorbar, which may not be the same
as the norm. There are situations where the colormap has a
narrower range than the colorbar and we want to accommodate the
extra contours.

## Colorbar._mesh#if:isinstance(self.norm, (colors.BoundaryNorm, colors.NoNorm)) or self.boundaries is not None/assign:y {lead}
not using a norm.

## Colorbar._mesh#if:isinstance(self.norm, (colors.BoundaryNorm, colors.NoNorm)) or self.boundaries is not None/else/with:self.norm.callbacks.blocked(), cbook._setattr_cm(self.norm, vmin=self.vmin, vmax=self.vmax) {lead}
Update the norm values in a context manager as it is only
a temporary change and we don't want to propagate any signals
attached to the norm (callbacks.blocked).

## Colorbar._forward_boundaries#assign:b {lead}
map boundaries equally between 0 and 1...

## Colorbar._forward_boundaries#assign:eps {lead}
the following avoids ticks in the extends:

## Colorbar._forward_boundaries#assign:y[x < b[0]-eps] {lead}
map these _well_ out of bounds to keep any ticks out
of the extends region...

## Colorbar._inverse_boundaries#assign:b {lead}
invert the above...

## Colorbar._reset_locator_formatter_scale {doc}

        Reset the locator et al to defaults.  Any user-hardcoded changes
        need to be re-entered if this gets called (either at init, or when
        the mappable normal gets changed: Colorbar.update_normal)
        

## Colorbar._reset_locator_formatter_scale#if:isinstance(self.mappable, contour.ContourSet) and isinstance(self.norm, colors.LogNorm)/call:self._set_scale {lead}
if contours have lognorm, give them a log scale...

## Colorbar._reset_locator_formatter_scale#if:isinstance(self.mappable, contour.ContourSet) and isinstance(self.norm, colors.LogNorm)/elif:getattr(self.norm, '_scale', None)/call:self._set_scale {lead}
use the norm's scale (if it exists and is not None):

## Colorbar._reset_locator_formatter_scale#if:isinstance(self.mappable, contour.ContourSet) and isinstance(self.norm, colors.LogNorm)/elif:type(self.norm) is colors.Normalize/call:self._set_scale {lead}
plain Normalize:

## Colorbar._reset_locator_formatter_scale#if:isinstance(self.mappable, contour.ContourSet) and isinstance(self.norm, colors.LogNorm)/else/assign:funcs {lead}
norm._scale is None or not an attr: derive the scale from
the Norm:

## Colorbar._locate {doc}

        Given a set of color data values, return their
        corresponding colorbar data coordinates.
        

## Colorbar._locate#if:isinstance(self.norm, (colors.NoNorm, colors.BoundaryNorm))/else/assign:b {lead}
Do calculations using normalized coordinates so
as to make the interpolation more accurate.

## Colorbar._uniform_y {lead}
trivial helpers

## Colorbar._uniform_y {doc}

        Return colorbar data coordinates for *N* uniformly
        spaced boundaries, plus extension lengths if required.
        

## Colorbar._proportional_y {doc}

        Return colorbar data coordinates for the boundaries of
        a proportional colorbar, plus extension lengths if required:
        

## Colorbar._proportional_y#if:isinstance(self.norm, colors.BoundaryNorm) or self.boundaries is not None/if:self.spacing == 'uniform' {lead}
need yscaled the same as the axes scale to get
the extend lengths.

## Colorbar._proportional_y#if:isinstance(self.norm, colors.BoundaryNorm) or self.boundaries is not None/else/assign:yscaled {lead}
the norm and the scale should be the same...

## Colorbar._proportional_y#assign:norm~1 {lead}
normalize from 0..1:

## Colorbar._proportional_y#assign:automin {lead}
make the lower and upper extend lengths proportional to the lengths
of the first and last boundary spacing (if extendfrac='auto'):

## Colorbar._get_extension_lengths {doc}

        Return the lengths of colorbar extensions.

        This is a helper method for _uniform_y and _proportional_y.
        

## Colorbar._get_extension_lengths#assign:extendlength {lead}
Set the default value.

## Colorbar._get_extension_lengths#if:isinstance(frac, str)/assign:extendlength[:] {lead}
Use the provided values when 'auto' is required.

## Colorbar._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/assign:extendlength[:] {lead}
Try to set min and max extension fractions directly.

## Colorbar._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/if:np.isnan(extendlength).any() {lead}
If frac is a sequence containing None then NaN may
be encountered. This is an error.

## Colorbar._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/except:(TypeError, ValueError)/raise:ValueError {lead}
Raise an error on encountering an invalid value for frac.

## Colorbar._extend_lower {doc}
Return whether the lower limit is open ended.

## Colorbar._extend_upper {doc}
Return whether the upper limit is open ended.

## Colorbar._long_axis {doc}
Return the long axis

## Colorbar._short_axis {doc}
Return the short axis

## Colorbar._get_view#return {lead}
docstring inherited
An interactive view for a colorbar is the norm's vmin/vmax

## Colorbar._set_view#assign:self.norm.vmin, self.norm.vmax {lead}
docstring inherited
An interactive view for a colorbar is the norm's vmin/vmax

## Colorbar._set_view_from_bbox#assign:new_xbound, new_ybound {lead}
docstring inherited
For colorbars, we use the zoom bbox to scale the norm's vmin/vmax

## Colorbar.drag_pan#assign:points {lead}
docstring inherited

## ColorbarBase {trail}
Backcompat API

## _normalize_location_orientation#if:orientation is not None and orientation != loc_settings["orientation"]/raise:TypeError {lead}
Allow the user to pass both if they are consistent.

## make_axes {doc}

    Create an `~.axes.Axes` suitable for a colorbar.

    The axes is placed in the figure of the *parents* axes, by resizing and
    repositioning *parents*.

    Parameters
    ----------
    parents : `~.axes.Axes` or iterable or `numpy.ndarray` of `~.axes.Axes`
        The Axes to use as parents for placing the colorbar.
    %(_make_axes_kw_doc)s

    Returns
    -------
    cax : `~.axes.Axes`
        The child axes.
    kwargs : dict
        The reduced keyword dictionary to be passed when creating the colorbar
        instance.
    

## make_axes#assign:kwargs['orientation'] {lead}
put appropriate values into the kwargs dict for passing back to
the Colorbar class

## make_axes#if:isinstance(parents, np.ndarray) {lead}
turn parents into a list if it is not already.  Note we cannot
use .flatten or .ravel as these copy the references rather than
reuse them, leading to a memory leak

## make_axes#assign:parents_bbox {lead}
take a bounding box around all of the given axes

## make_axes#if:location in ('left', 'right')/else/assign:aspect {lead}
define the aspect ratio in terms of y's per x rather than x's per y

## make_axes#assign:shrinking_trans {lead}
define a transform which takes us from old axes coordinates to
new axes coordinates

## make_axes#for:ax in parents {lead}
transform each of the axes in parents using the new transform

## make_axes#for:a in parents/assign:a._colorbars {lead}
tell the parent it has a colorbar

## make_axes#call:cax.set_anchor {lead}
and we need to set the aspect ratio by hand...

## make_axes_gridspec {doc}

    Create an `~.axes.Axes` suitable for a colorbar.

    The axes is placed in the figure of the *parent* axes, by resizing and
    repositioning *parent*.

    This function is similar to `.make_axes` and mostly compatible with it.
    Primary differences are

    - `.make_axes_gridspec` requires the *parent* to have a subplotspec.
    - `.make_axes` positions the axes in figure coordinates;
      `.make_axes_gridspec` positions it using a subplotspec.
    - `.make_axes` updates the position of the parent.  `.make_axes_gridspec`
      replaces the parent gridspec with a new one.

    Parameters
    ----------
    parent : `~.axes.Axes`
        The Axes to use as parent for placing the colorbar.
    %(_make_axes_kw_doc)s

    Returns
    -------
    cax : `~.axes.Axes`
        The child axes.
    kwargs : dict
        The reduced keyword dictionary to be passed when creating the colorbar
        instance.
    

## make_axes_gridspec#if:location in ('left', 'right')/assign:height_ratios {lead}
for shrinking

## make_axes_gridspec#if:location in ('left', 'right')/else/assign:width_ratios {lead}
for shrinking
