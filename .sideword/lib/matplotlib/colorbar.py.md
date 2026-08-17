---
style: numpy
---

## <module> {doc}

Colorbar toolkit with two classes and a function:

    :class:`ColorbarBase`
        the base class with full colorbar drawing functionality.
        It can be used as-is to make a colorbar for a given colormap;
        a mappable object (e.g., image) is not needed.

    :class:`Colorbar`
        the derived class for use with images or contour plots.

    :func:`make_axes`
        a function for resizing an axes and adding a second axes
        suitable for a colorbar

The :meth:`~matplotlib.figure.Figure.colorbar` method uses :func:`make_axes`
and :class:`Colorbar`; the :func:`~matplotlib.pyplot.colorbar` function
is a thin wrapper over :meth:`~matplotlib.figure.Figure.colorbar`.



## _set_ticks_on_axis_warn#call:cbook._warn_external {lead}
a top level function which gets put in at the axes'
set_xticks set_yticks by _patch_ax

## _ColorbarAutoLocator {doc}

    AutoLocator for Colorbar

    This locator is just a `.MaxNLocator` except the min and max are
    clipped by the norm's min and max (i.e. vmin/vmax from the
    image/pcolor/contour object).  This is necessary so ticks don't
    extrude into the "extend regions".
    

## _ColorbarAutoLocator.__init__ {doc}

        This ticker needs to know the *colorbar* so that it can access
        its *vmin* and *vmax*.  Otherwise it is the same as
        `~.ticker.AutoLocator`.
        

## _ColorbarAutoLocator.tick_values#if:vmin > vmax {lead}
flip if needed:

## _ColorbarAutoMinorLocator {doc}

    AutoMinorLocator for Colorbar

    This locator is just a `.AutoMinorLocator` except the min and max are
    clipped by the norm's min and max (i.e. vmin/vmax from the
    image/pcolor/contour object).  This is necessary so that the minorticks
    don't extrude into the "extend regions".
    

## _ColorbarAutoMinorLocator.__init__ {doc}

        This ticker needs to know the *colorbar* so that it can access
        its *vmin* and *vmax*.
        

## _ColorbarLogLocator {doc}

    LogLocator for Colorbarbar

    This locator is just a `.LogLocator` except the min and max are
    clipped by the norm's min and max (i.e. vmin/vmax from the
    image/pcolor/contour object).  This is necessary so ticks don't
    extrude into the "extend regions".

    

## _ColorbarLogLocator.__init__ {doc}

        _ColorbarLogLocator(colorbar, *args, **kwargs)

        This ticker needs to know the *colorbar* so that it can access
        its *vmin* and *vmax*.  Otherwise it is the same as
        `~.ticker.LogLocator`.  The ``*args`` and ``**kwargs`` are the
        same as `~.ticker.LogLocator`.
        

## _ColorbarMappableDummy {doc}

    Private class to hold deprecated ColorbarBase methods that used to be
    inhereted from ScalarMappable.
    

## _ColorbarMappableDummy.set_norm {doc}

        `.colorbar.Colorbar.set_norm` does nothing; set the norm on
        the mappable associated with this colorbar.
        

## _ColorbarMappableDummy.set_cmap {doc}

        `.colorbar.Colorbar.set_cmap` does nothing; set the norm on
        the mappable associated with this colorbar.
        

## _ColorbarMappableDummy.set_clim {doc}

        `.colorbar.Colorbar.set_clim` does nothing; set the limits on
        the mappable associated with this colorbar.
        

## _ColorbarMappableDummy.get_cmap {doc}

        return the colormap
        

## _ColorbarMappableDummy.get_clim {doc}

        return the min, max of the color limits for image scaling
        

## ColorbarBase {doc}

    Draw a colorbar in an existing axes.

    This is a base class for the :class:`Colorbar` class, which is the
    basis for the :func:`~matplotlib.pyplot.colorbar` function and the
    :meth:`~matplotlib.figure.Figure.colorbar` method, which are the
    usual ways of creating a colorbar.

    It is also useful by itself for showing a colormap.  If the *cmap*
    kwarg is given but *boundaries* and *values* are left as None,
    then the colormap will be displayed on a 0-1 scale. To show the
    under- and over-value colors, specify the *norm* as::

        colors.Normalize(clip=False)

    To show the colors versus index instead of on the 0-1 scale,
    use::

        norm=colors.NoNorm.

    Useful public methods are :meth:`set_label` and :meth:`add_lines`.

    Attributes
    ----------
    ax : Axes
        The `Axes` instance in which the colorbar is drawn.

    lines : list
        A list of `LineCollection` if lines were drawn, otherwise
        an empty list.

    dividers : LineCollection
        A LineCollection if *drawedges* is ``True``, otherwise ``None``.
    

## ColorbarBase.n_rasterize {trail}
rasterize solids if number of colors >= n_rasterize

## ColorbarBase.__init__#param:spacing {trail}
uniform or proportional

## ColorbarBase.ax {lead}
: The axes that this colorbar lives in.

## ColorbarBase.__init__#if:np.iterable(ticks)/else/assign:self.locator {trail}
Handle default in _ticker()

## ColorbarBase.__init__#if:isinstance(format, str)/else/assign:self.formatter {trail}
Assume it is a Formatter or None

## ColorbarBase._extend_lower {doc}
Return whether the lower limit is open ended.

## ColorbarBase._extend_upper {doc}
Return whether the uper limit is open ended.

## ColorbarBase._patch_ax#assign:self.ax.set_xticks {lead}
bind some methods to the axes to warn users
against using those methods.

## ColorbarBase.draw_all {doc}

        Calculate any free parameters based on the current cmap and norm,
        and do all the drawing.
        

## ColorbarBase.draw_all#call:self._process_values {lead}
sets self._boundaries and self._values in real data units.
takes into account extend values:

## ColorbarBase.draw_all#call:self._find_range {lead}
sets self.vmin and vmax in data units, but just for
the part of the colorbar that is not part of the extend
patch:

## ColorbarBase.draw_all#assign:X, Y {lead}
returns the X and Y mesh, *but* this was/is in normalized
units:

## ColorbarBase._get_ticker_locator_formatter {doc}

        This code looks at the norm being used by the colorbar
        and decides what locator and formatter to use.  If ``locator`` has
        already been set by hand, it just returns
        ``self.locator, self.formatter``.
        

## ColorbarBase._get_ticker_locator_formatter#if:locator is None/if:self.boundaries is None/if:isinstance(self.norm, colors.NoNorm)/elif:isinstance(self.norm, colors.SymLogNorm)/assign:locator {lead}
The subs setting here should be replaced
by logic in the locator.

## ColorbarBase._use_auto_colorbar_locator {doc}

        Return if we should use an adjustable tick locator or a fixed
        one.  (check is used twice so factored out here...)
        

## ColorbarBase._reset_locator_formatter_scale {doc}

        Reset the locator et al to defaults.  Any user-hardcoded changes
        need to be re-entered if this gets called (either at init, or when
        the mappable normal gets changed: Colorbar.update_normal)
        

## ColorbarBase._reset_locator_formatter_scale#if:isinstance(self.norm, colors.LogNorm) and self._use_auto_colorbar_locator()/call:self.ax.set_xscale {lead}
*both* axes are made log so that determining the
mid point is easier.

## ColorbarBase.update_ticks {doc}

        Force the update of the ticks and ticklabels. This must be
        called whenever the tick locator and/or tick formatter changes.
        

## ColorbarBase.update_ticks#assign:locator, formatter {lead}
get the locator and formatter.  Defaults to
self.locator if not None..

## ColorbarBase.set_ticks {doc}

        Set tick locations.

        Parameters
        ----------
        ticks : {None, sequence, :class:`~matplotlib.ticker.Locator` instance}
            If None, a default Locator will be used.

        update_ticks : {True, False}, optional
            If True, tick locations are updated immediately.  If False,
            use :meth:`update_ticks` to manually update the ticks.

        

## ColorbarBase.get_ticks {doc}
Return the x ticks as a list of locations.

## ColorbarBase.get_ticks#if:self._manual_tick_data_values is None/else/return {lead}
We made the axes manually, the old way, and the ylim is 0-1,
so the majorticklocs are in those units, not data units.

## ColorbarBase.set_ticklabels {doc}

        Set tick labels.

        Tick labels are updated immediately unless *update_ticks* is *False*,
        in which case one should call `.update_ticks` explicitly.
        

## ColorbarBase.minorticks_on {doc}

        Turns on the minor ticks on the colorbar without extruding
        into the "extend regions".
        

## ColorbarBase.minorticks_off {doc}

        Turns off the minor ticks on the colorbar.
        

## ColorbarBase._config_axes {doc}

        Make an axes patch and outline.
        

## ColorbarBase.set_label {doc}
Label the long axis of the colorbar.

## ColorbarBase._outline {doc}

        Return *x*, *y* arrays of colorbar bounding polygon,
        taking orientation into account.
        

## ColorbarBase._edges {doc}

        Return the separator line segments; helper for _add_solids.
        

## ColorbarBase._edges#if:self.orientation == 'vertical' {lead}
Using the non-array form of these line segments is much
simpler than making them into arrays.

## ColorbarBase._add_solids {doc}

        Draw the colors using :meth:`~matplotlib.axes.Axes.pcolormesh`;
        optionally add separators.
        

## ColorbarBase._add_solids#assign:col/arg:*args {post}
self.add_observer(col) # We should observe, not be observed...

## ColorbarBase.add_lines {doc}

        Draw lines on the colorbar.

        *colors* and *linewidths* must be scalars or
        sequences the same length as *levels*.

        Set *erase* to False to add lines without first
        removing any previously added lines.
        

## ColorbarBase._ticker {doc}

        Return the sequence of ticks (colorbar data locations),
        ticklabels (strings), and the corresponding offset string.
        

## ColorbarBase._process_values {doc}

        Set the :attr:`_boundaries` and :attr:`_values` attributes
        based on the input boundaries and values.  Input boundaries
        can be *self.boundaries* or the argument *b*.
        

## ColorbarBase._process_values#if:isinstance(self.norm, colors.NoNorm) {lead}
Neither boundaries nor values are specified;
make reasonable ones based on cmap and norm.

## ColorbarBase._process_values#if:isinstance(self.norm, colors.NoNorm)/else/if:isinstance(self.norm, (colors.PowerNorm, colors.LogNorm))/if:self._extend_lower() {lead}
If using a lognorm or powernorm, ensure extensions don't
go negative

## ColorbarBase._find_range {doc}

        Set :attr:`vmin` and :attr:`vmax` attributes to the first and
        last boundary excluding extended end boundaries.
        

## ColorbarBase._central_N {doc}
Return the number of boundaries excluding end extensions.

## ColorbarBase._extended_N {doc}

        Based on the colormap and extend variable, return the
        number of boundaries.
        

## ColorbarBase._get_extension_lengths {doc}

        Get the lengths of colorbar extensions.

        A helper method for _uniform_y and _proportional_y.
        

## ColorbarBase._get_extension_lengths#assign:extendlength {lead}
Set the default value.

## ColorbarBase._get_extension_lengths#if:isinstance(frac, str)/if:frac.lower() == 'auto'/assign:extendlength[:] {lead}
Use the provided values when 'auto' is required.

## ColorbarBase._get_extension_lengths#if:isinstance(frac, str)/if:frac.lower() == 'auto'/else/raise:ValueError {lead}
Any other string is invalid.

## ColorbarBase._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/assign:extendlength[:] {lead}
Try to set min and max extension fractions directly.

## ColorbarBase._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/if:np.isnan(extendlength).any() {lead}
If frac is a sequence containing None then NaN may
be encountered. This is an error.

## ColorbarBase._get_extension_lengths#if:isinstance(frac, str)/elif:frac is not None/try/except:(TypeError, ValueError)/raise:ValueError {lead}
Raise an error on encountering an invalid value for frac.

## ColorbarBase._uniform_y {doc}

        Return colorbar data coordinates for *N* uniformly
        spaced boundaries, plus ends if required.
        

## ColorbarBase._proportional_y {doc}

        Return colorbar data coordinates for the boundaries of
        a proportional colorbar.
        

## ColorbarBase._proportional_y#if:self.extend == 'min'/assign:clen {lead}
Exclude leftmost interval of y.

## ColorbarBase._proportional_y#if:self.extend == 'min'/elif:self.extend == 'max'/assign:clen {lead}
Exclude rightmost interval in y.

## ColorbarBase._proportional_y#if:self.extend == 'min'/elif:self.extend == 'both'/assign:clen {lead}
Exclude leftmost and rightmost intervals in y.

## ColorbarBase._mesh {doc}

        Return X,Y, the coordinate arrays for the colorbar pcolormesh.
        These are suitable for a vertical colorbar; swapping and
        transposition for a horizontal colorbar are done outside
        this function.
        

## ColorbarBase._mesh#param:self {post}
if boundaries and values are None, then we can go ahead and
scale this up for Auto tick location.  Otherwise we
want to keep normalized between 0 and 1 and use manual tick
locations.

## ColorbarBase._locate {doc}

        Given a set of color data values, return their
        corresponding colorbar data coordinates.
        

## ColorbarBase._locate#if:isinstance(self.norm, (colors.NoNorm, colors.BoundaryNorm))/else/assign:b {lead}
Do calculations using normalized coordinates so
as to make the interpolation more accurate.

## ColorbarBase._locate#if:b[0] == b[1] {lead}
trim extra b values at beginning and end if they are
not unique.  These are here for extended colorbars, and are not
wanted for the interpolation.

## ColorbarBase.remove {doc}

        Remove this colorbar from the figure
        

## Colorbar {doc}

    This class connects a :class:`ColorbarBase` to a
    :class:`~matplotlib.cm.ScalarMappable` such as a
    :class:`~matplotlib.image.AxesImage` generated via
    :meth:`~matplotlib.axes.Axes.imshow`.

    It is not intended to be instantiated directly; instead,
    use :meth:`~matplotlib.figure.Figure.colorbar` or
    :func:`~matplotlib.pyplot.colorbar` to make your colorbar.

    

## Colorbar.__init__#if:mappable.get_array() is not None {lead}
Ensure the given mappable's norm has appropriate vmin and vmax set
even if mappable.draw has not yet been called.

## Colorbar.on_mappable_changed {doc}

        Updates this colorbar to match the mappable's properties.

        Typically this is automatically registered as an event handler
        by :func:`colorbar_factory` and should not be called manually.

        

## Colorbar.add_lines {doc}

        Add the lines from a non-filled
        :class:`~matplotlib.contour.ContourSet` to the colorbar.

        Set *erase* to False if these lines should be added to
        any pre-existing lines.
        

## Colorbar.add_lines#call:ColorbarBase.add_lines {lead}
The following was an attempt to get the colorbar lines
to follow subsequent changes in the contour lines,
but more work is needed: specifically, a careful
look at event sequences, and at how
to make one object track another automatically.
tcolors = [col.get_colors()[0] for col in CS.collections]
tlinewidths = [col.get_linewidth()[0] for lw in CS.collections]

## Colorbar.update_normal {doc}

        Update solid patches, lines, etc.

        Unlike `.update_bruteforce`, this does not clear the axes.  This is
        meant to be called when the norm of the image or contour plot to which
        this colorbar belongs changes.

        If the norm on the mappable is different than before, this resets the
        locator and formatter for the axis, so if these have been customized,
        they will need to be customized again.  However, if the norm only
        changes values of *vmin*, *vmax* or *cmap* then the old formatter
        and locator will be preserved.
        

## Colorbar.update_bruteforce {doc}

        Destroy and rebuild the colorbar.  This is
        intended to become obsolete, and will probably be
        deprecated and then removed.  It is not called when
        the pyplot.colorbar function or the Figure.colorbar
        method are used to create the colorbar.

        

## Colorbar.update_bruteforce#call:self.ax.cla {lead}
We are using an ugly brute-force method: clearing and
redrawing the whole thing.  The problem is that if any
properties have been changed by methods other than the
colorbar methods, those changes will be lost.

## Colorbar.outline {lead}
clearing the axes will delete outline, patch, solids, and lines:

## Colorbar.update_bruteforce#if:isinstance(self.mappable, contour.ContourSet)/if:not CS.filled {post}
if self.lines is not None:
   tcolors = [c[0] for c in CS.tcolors]
   self.lines.set_color(tcolors)

## Colorbar.update_bruteforce#if:isinstance(self.mappable, contour.ContourSet) {post}
Fixme? Recalculate boundaries, ticks if vmin, vmax have changed.
Fixme: Some refactoring may be needed; we should not
be recalculating everything if there was a simple alpha
change.

## Colorbar.remove {doc}

        Remove this colorbar from the figure.  If the colorbar was created with
        ``use_gridspec=True`` then restore the gridspec to its previous value.
        

## Colorbar.remove#try~2/except:AttributeError/assign:pos {lead}
use_gridspec was False

## Colorbar.remove#try~2/else/call:ax.set_subplotspec {lead}
use_gridspec was True

## make_axes {doc}

    Resize and reposition parent axes, and return a child
    axes suitable for a colorbar.

    Keyword arguments may include the following (with defaults):

        location : [None|'left'|'right'|'top'|'bottom']
            The position, relative to **parents**, where the colorbar axes
            should be created. If None, the value will either come from the
            given ``orientation``, else it will default to 'right'.

        orientation :  [None|'vertical'|'horizontal']
            The orientation of the colorbar. Typically, this keyword shouldn't
            be used, as it can be derived from the ``location`` keyword.

    %s

    Returns (cax, kw), the child axes and the reduced kw dictionary to be
    passed when creating the colorbar instance.
    

## make_axes#if:location is None and orientation is None {lead}
provide a default location

## make_axes#if:location is None {lead}
allow the user to not specify the location by specifying the
orientation instead

## make_axes#assign:default_location_settings/key:bottom/key:pad {trail}
backwards compat

## make_axes#assign:kw['orientation'] {lead}
put appropriate values into the kw dict for passing back to
the Colorbar class

## make_axes#assign:parents {lead}
turn parents into a list if it is not already. We do this w/ np
because `plt.subplots` can return an ndarray and is natural to
pass to `colorbar`.

## make_axes#try {lead}
check if using constrained_layout:

## make_axes#assign:pad0 {lead}
defaults are not appropriate for constrained_layout:

## make_axes#assign:parents_bbox {lead}
take a bounding box around all of the given axes

## make_axes#if:location in ('left', 'right')/else/assign:aspect {lead}
define the aspect ratio in terms of y's per x rather than x's per y

## make_axes#assign:shrinking_trans {lead}
define a transform which takes us from old axes coordinates to
new axes coordinates

## make_axes#for:ax in parents {lead}
transform each of the axes in parents using the new transform

## make_axes#if:not using_constrained_layout {lead}
OK, now make a layoutbox for the cb axis.  Later, we will use this
to make the colorbar fit nicely.

## make_axes#if:not using_constrained_layout/assign:lb {lead}
no layout boxes:

## make_axes#if:not using_constrained_layout/call:cax.set_aspect {lead}
and we need to set the aspect ratio by hand...

## make_axes#if:not using_constrained_layout/else/if:not parents_iterable/assign:ax {lead}
this is a single axis...

## make_axes#if:not using_constrained_layout/else/if:not parents_iterable/else {trail}
there is more than one parent, so lets use gridspec

## make_axes#if:not using_constrained_layout/else/if:not parents_iterable/assign:lb, lbpos {post}
the colorbar will be a sibling of this gridspec, so the
parent is the same parent as the gridspec.  Either the figure,
or a subplotspec.

## make_axes_gridspec {doc}

    Resize and reposition a parent axes, and return a child axes
    suitable for a colorbar. This function is similar to
    make_axes. Prmary differences are

     * *make_axes_gridspec* only handles the *orientation* keyword
       and cannot handle the "location" keyword.

     * *make_axes_gridspec* should only be used with a subplot parent.

     * *make_axes* creates an instance of Axes. *make_axes_gridspec*
        creates an instance of Subplot.

     * *make_axes* updates the position of the
        parent. *make_axes_gridspec* replaces the grid_spec attribute
        of the parent with a new one.

    While this function is meant to be compatible with *make_axes*,
    there could be some minor differences.

    Keyword arguments may include the following (with defaults):

        *orientation*
            'vertical' or 'horizontal'

    %s

    All but the first of these are stripped from the input kw set.

    Returns (cax, kw), the child axes and the reduced kw dictionary to be
    passed when creating the colorbar instance.
    

## make_axes_gridspec#assign:pad_s {lead}
for shrinking

## make_axes_gridspec#assign:gs {lead}
we need to none the tree of layoutboxes because
constrained_layout can't remove and replace the tree
hierarchy w/o a seg fault.

## ColorbarPatch {doc}

    A Colorbar which is created using :class:`~matplotlib.patches.Patch`
    rather than the default :func:`~matplotlib.axes.pcolor`.

    It uses a list of Patch instances instead of a
    :class:`~matplotlib.collections.PatchCollection` because the
    latter does not allow the hatch pattern to vary among the
    members of the collection.
    

## ColorbarPatch.solids_patches {lead}
we do not want to override the behaviour of solids
so add a new attribute which will be a list of the
colored patches in the colorbar

## ColorbarPatch._add_solids {doc}

        Draw the colors using :class:`~matplotlib.patches.Patch`;
        optionally add separators.
        

## ColorbarPatch._add_solids#assign:hatches {lead}
ensure there are sufficient hatches

## ColorbarPatch._add_solids#for:i in range(len(X) - 1)/if:self.orientation == 'horizontal'/assign:xy {lead}
if horizontal swap the xs and ys

## colorbar_factory {doc}

    Creates a colorbar on the given axes for the given mappable.

    Typically, for automatic colorbar placement given only a mappable use
    :meth:`~matplotlib.figure.Figure.colorbar`.

    

## colorbar_factory#if:isinstance(mappable, contour.ContourSet) and any(hatch is not None for hatch in mappable.hatches) {lead}
if the given mappable is a contourset with any hatching, use
ColorbarPatch else use Colorbar
