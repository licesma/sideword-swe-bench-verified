---
style: numpy
---

## allow_rasterization {doc}

    Decorator for Artist.draw method. Provides routines
    that run before and after the draw call. The before and after functions
    are useful for changing artist-dependent renderer attributes or making
    other setup function calls, such as starting and flushing a mixed-mode
    renderer.
    

## allow_rasterization.draw_wrapper#decorator:wraps {lead}
the axes class has a second argument inframe for its draw method.

## Artist {doc}

    Abstract base class for objects that render into a FigureCanvas.

    Typically, all visible elements in a figure are subclasses of Artist.
    

## Artist._prop_order {lead}
order of precedence when bulk setting/updating properties
via update.  The keys should be property names and the values
integers

## Artist.eventson {trail}
fire events only if eventson

## Artist._oid {trail}
an observer id

## Artist._propobservers {trail}
a dict from oids to funcs

## Artist.__init__#try/except:AttributeError/pass {lead}
Handle self.axes as a read-only property, as in Figure.

## Artist.__getstate__#assign:d['stale_callback'] {lead}
remove the unpicklable remove method, this will get re-added on load
(by the axes) if the artist lives on an axes.

## Artist.remove {doc}

        Remove the artist from the figure if possible.

        The effect will not be visible until the figure is redrawn, e.g.,
        with `.FigureCanvasBase.draw_idle`.  Call `~.axes.Axes.relim` to
        update the axes limits if desired.

        Note: `~.axes.Axes.relim` will not see collections even if the
        collection was added to the axes with *autolim* = True.

        Note: there is no support for removing the artist's legend entry.
        

## Artist.remove#if:self._remove_method is not None {lead}
There is no method to set the callback.  Instead the parent should
set the _remove_method attribute directly.  This would be a
protected attribute if Python supported that sort of thing.  The
callback has one parameter, which is the child to be removed.

## Artist.remove#if:self._remove_method is not None/assign:self.stale_callback {lead}
clear stale callback

## Artist.remove#if:self._remove_method is not None/if:hasattr(self, 'axes') and self.axes/call:self.axes._mouseover_set.discard {lead}
remove from the mouse hit list

## Artist.remove#if:self._remove_method is not None/if:hasattr(self, 'axes') and self.axes/assign:self.axes.stale {lead}
mark the axes as stale

## Artist.remove#if:self._remove_method is not None/if:hasattr(self, 'axes') and self.axes/assign:self.axes {lead}
decouple the artist from the axes

## Artist.remove#if:self._remove_method is not None/else {post}
TODO: the fix for the collections relim problem is to move the
limits calculation into the artist itself, including the property of
whether or not the artist should affect the limits.  Then there will
be no distinction between axes.add_line, axes.add_patch, etc.
TODO: add legend support

## Artist.have_units {doc}
Return *True* if units are set on the *x* or *y* axes.

## Artist.convert_xunits {doc}

        Convert *x* using the unit type of the xaxis.

        If the artist is not in contained in an Axes or if the xaxis does not
        have units, *x* itself is returned.
        

## Artist.convert_yunits {doc}

        Convert *y* using the unit type of the yaxis.

        If the artist is not in contained in an Axes or if the yaxis does not
        have units, *y* itself is returned.
        

## Artist.axes~1 {doc}
The `~.axes.Axes` instance the artist resides in, or *None*.

## Artist.stale~1 {doc}

        Whether the artist is 'stale' and needs to be re-drawn for the output
        to match the internal state of the artist.
        

## Artist.stale~2#if:self.get_animated() {lead}
if the artist is animated it does not take normal part in the
draw stack and is not expected to be drawn as part of the normal
draw loop (when not saving) so do not propagate this change

## Artist.get_window_extent {doc}

        Get the axes bounding box in display space.

        The bounding box' width and height are nonnegative.

        Subclasses should override for inclusion in the bounding box
        "tight" calculation. Default is to return an empty bounding
        box at 0, 0.

        Be careful when using this function, the results will not update
        if the artist window extent of the artist changes.  The extent
        can change due to any changes in the transform stack, such as
        changing the axes limits, the figure size, or the canvas used
        (as is done when saving a figure).  This can lead to unexpected
        behavior where interactive figures will look fine on the screen,
        but will save incorrectly.
        

## Artist._get_clipping_extent_bbox {doc}

        Return a bbox with the extents of the intersection of the clip_path
        and clip_box for this artist, or None if both of these are
        None, or ``get_clip_on`` is False.
        

## Artist.get_tightbbox {doc}

        Like `Artist.get_window_extent`, but includes any clipping.

        Parameters
        ----------
        renderer : `.RendererBase` instance
            renderer that will be used to draw the figures (i.e.
            ``fig.canvas.get_renderer()``)

        Returns
        -------
        bbox : `.BBox`
            The enclosing bounding box (in figure pixel co-ordinates).
        

## Artist.add_callback {doc}

        Add a callback function that will be called whenever one of the
        `.Artist`'s properties changes.

        Parameters
        ----------
        func : callable
            The callback function. It must have the signature::

                def func(artist: Artist) -> Any

            where *artist* is the calling `.Artist`. Return values may exist
            but are ignored.

        Returns
        -------
        oid : int
            The observer id associated with the callback. This id can be
            used for removing the callback with `.remove_callback` later.

        See Also
        --------
        remove_callback
        

## Artist.remove_callback {doc}

        Remove a callback based on its observer id.

        See Also
        --------
        add_callback
        

## Artist.pchanged {doc}

        Call all of the registered callbacks.

        This function is triggered internally when a property is changed.

        See Also
        --------
        add_callback
        remove_callback
        

## Artist.is_transform_set {doc}

        Return whether the Artist has an explicitly set transform.

        This is *True* after `.set_transform` has been called.
        

## Artist.set_transform {doc}

        Set the artist transform.

        Parameters
        ----------
        t : `.Transform`
        

## Artist.get_transform {doc}
Return the `.Transform` instance used by this artist.

## Artist.get_children {doc}
Return a list of the child `.Artist`\s of this `.Artist`.

## Artist.contains {doc}
Test whether the artist contains the mouse event.

        Parameters
        ----------
        mouseevent : `matplotlib.backend_bases.MouseEvent`

        Returns
        -------
        contains : bool
            Whether any values are within the radius.
        details : dict
            An artist-specific dictionary of details of the event context,
            such as which points are contained in the pick radius. See the
            individual Artist subclasses for details.

        See Also
        --------
        set_contains, get_contains
        

## Artist.set_contains {doc}

        Define a custom contains test for the artist.

        The provided callable replaces the default `.contains` method
        of the artist.

        Parameters
        ----------
        picker : callable
            A custom picker function to evaluate if an event is within the
            artist. The function must have the signature::

                def contains(artist: Artist, event: MouseEvent) -> bool, dict

            that returns:

            - a bool indicating if the event is within the artist
            - a dict of additional information. The dict should at least
              return the same information as the default ``contains()``
              implementation of the respective artist, but may provide
              additional information.
        

## Artist.get_contains {doc}

        Return the custom contains function of the artist if set, or *None*.

        See Also
        --------
        set_contains
        

## Artist.pickable {doc}

        Return whether the artist is pickable.

        See Also
        --------
        set_picker, get_picker, pick
        

## Artist.pick {doc}

        Process a pick event.

        Each child artist will fire a pick event if *mouseevent* is over
        the artist and the artist has picker set.

        See Also
        --------
        set_picker, get_picker, pickable
        

## Artist.pick#if:self.pickable() {lead}
Pick self

## Artist.pick#for:a in self.get_children() {lead}
Pick children

## Artist.pick#for:a in self.get_children()/assign:ax {lead}
make sure the event happened in the same axes

## Artist.pick#for:a in self.get_children()/if:mouseevent.inaxes is None or ax is None or mouseevent.inaxes == ax/call:a.pick {lead}
we need to check if mouseevent.inaxes is None
because some objects associated with an axes (e.g., a
tick label) can be outside the bounding box of the
axes and inaxes will be None
also check that ax is None so that it traverse objects
which do no have an axes property but children might

## Artist.set_picker {doc}

        Define the picking behavior of the artist.

        Parameters
        ----------
        picker : None or bool or float or callable
            This can be one of the following:

            - *None*: Picking is disabled for this artist (default).

            - A boolean: If *True* then picking will be enabled and the
              artist will fire a pick event if the mouse event is over
              the artist.

            - A float: If picker is a number it is interpreted as an
              epsilon tolerance in points and the artist will fire
              off an event if it's data is within epsilon of the mouse
              event.  For some artists like lines and patch collections,
              the artist may provide additional data to the pick event
              that is generated, e.g., the indices of the data within
              epsilon of the pick event

            - A function: If picker is callable, it is a user supplied
              function which determines whether the artist is hit by the
              mouse event::

                hit, props = picker(artist, mouseevent)

              to determine the hit test.  if the mouse event is over the
              artist, return *hit=True* and props is a dictionary of
              properties you want added to the PickEvent attributes.

        

## Artist.get_picker {doc}

        Return the picking behavior of the artist.

        The possible values are described in `.set_picker`.

        See Also
        --------
        set_picker, pickable, pick
        

## Artist.get_url {doc}
Return the url.

## Artist.set_url {doc}

        Set the url for the artist.

        Parameters
        ----------
        url : str
        

## Artist.get_gid {doc}
Return the group id.

## Artist.set_gid {doc}

        Set the (group) id for the artist.

        Parameters
        ----------
        gid : str
        

## Artist.get_snap {doc}

        Returns the snap setting.

        See `.set_snap` for details.
        

## Artist.set_snap {doc}

        Set the snapping behavior.

        Snapping aligns positions with the pixel grid, which results in
        clearer images. For example, if a black line of 1px width was
        defined at a position in between two pixels, the resulting image
        would contain the interpolated value of that line in the pixel grid,
        which would be a grey value on both adjacent pixel positions. In
        contrast, snapping will move the line to the nearest integer pixel
        value, so that the resulting image will really contain a 1px wide
        black line.

        Snapping is currently only supported by the Agg and MacOSX backends.

        Parameters
        ----------
        snap : bool or None
            Possible values:

            - *True*: Snap vertices to the nearest pixel center.
            - *False*: Do not modify vertex positions.
            - *None*: (auto) If the path contains only rectilinear line
              segments, round to the nearest pixel center.
        

## Artist.get_sketch_params {doc}

        Returns the sketch parameters for the artist.

        Returns
        -------
        sketch_params : tuple or None

            A 3-tuple with the following elements:

            - *scale*: The amplitude of the wiggle perpendicular to the
              source line.
            - *length*: The length of the wiggle along the line.
            - *randomness*: The scale factor by which the length is
              shrunken or expanded.

            Returns *None* if no sketch parameters were set.
        

## Artist.set_sketch_params {doc}

        Sets the sketch parameters.

        Parameters
        ----------

        scale : float, optional
            The amplitude of the wiggle perpendicular to the source
            line, in pixels.  If scale is `None`, or not provided, no
            sketch filter will be provided.

        length : float, optional
             The length of the wiggle along the line, in pixels
             (default 128.0)

        randomness : float, optional
            The scale factor by which the length is shrunken or
            expanded (default 16.0)

            .. ACCEPTS: (scale: float, length: float, randomness: float)
        

## Artist.set_path_effects {doc}
Set the path effects.

        Parameters
        ----------
        path_effects : `.AbstractPathEffect`
        

## Artist.get_figure {doc}
Return the `.Figure` instance the artist belongs to.

## Artist.set_figure {doc}

        Set the `.Figure` instance the artist belongs to.

        Parameters
        ----------
        fig : `.Figure`
        

## Artist.set_figure#if:self.figure is fig {lead}
if this is a no-op just return

## Artist.set_figure#if:self.figure is not None {lead}
if we currently have a figure (the case of both `self.figure`
and `fig` being none is taken care of above) we then user is
trying to change the figure an artist is associated with which
is not allowed for the same reason as adding the same instance
to more than one Axes

## Artist.set_clip_box {doc}

        Set the artist's clip `.Bbox`.

        Parameters
        ----------
        clipbox : `.Bbox`
        

## Artist.set_clip_path {doc}

        Set the artist's clip path, which may be:

        - a :class:`~matplotlib.patches.Patch` (or subclass) instance; or
        - a :class:`~matplotlib.path.Path` instance, in which case a
          :class:`~matplotlib.transforms.Transform` instance, which will be
          applied to the path before using it for clipping, must be provided;
          or
        - ``None``, to remove a previously set clipping path.

        For efficiency, if the path happens to be an axis-aligned rectangle,
        this method will set the clipping box to the corresponding rectangle
        and set the clipping path to ``None``.

        ACCEPTS: [(`~matplotlib.path.Path`, `.Transform`) | `.Patch` | None]
        

## Artist.set_clip_path#call:self.pchanged {lead}
This may result in the callbacks being hit twice, but guarantees they
will be hit at least once.

## Artist.get_alpha {doc}

        Return the alpha value used for blending - not supported on all
        backends
        

## Artist.get_visible {doc}
Return the visibility.

## Artist.get_animated {doc}
Return the animated state.

## Artist.get_in_layout {doc}

        Return boolean flag, ``True`` if artist is included in layout
        calculations.

        E.g. :doc:`/tutorials/intermediate/constrainedlayout_guide`,
        `.Figure.tight_layout()`, and
        ``fig.savefig(fname, bbox_inches='tight')``.
        

## Artist.get_clip_on {doc}
Return whether the artist uses clipping.

## Artist.get_clip_box {doc}
Return the clipbox.

## Artist.get_clip_path {doc}
Return the clip path.

## Artist.get_transformed_clip_path_and_affine {doc}

        Return the clip path with the non-affine part of its
        transformation applied, and the remaining affine part of its
        transformation.
        

## Artist.set_clip_on {doc}

        Set whether the artist uses clipping.

        When False artists will be visible out side of the axes which
        can lead to unexpected results.

        Parameters
        ----------
        b : bool
        

## Artist.set_clip_on#call:self.pchanged {lead}
This may result in the callbacks being hit twice, but ensures they
are hit at least once

## Artist._set_gc_clip {doc}
Set the clip properly for the gc

## Artist.get_rasterized {doc}
Return whether the artist is to be rasterized.

## Artist.set_rasterized {doc}

        Force rasterized (bitmap) drawing in vector backend output.

        Defaults to None, which implies the backend's default behavior.

        Parameters
        ----------
        rasterized : bool or None
        

## Artist.get_agg_filter {doc}
Return filter function to be used for agg filter.

## Artist.set_agg_filter {doc}
Set the agg filter.

        Parameters
        ----------
        filter_func : callable
            A filter function, which takes a (m, n, 3) float array and a dpi
            value, and returns a (m, n, 3) array.

            .. ACCEPTS: a filter function, which takes a (m, n, 3) float array
                and a dpi value, and returns a (m, n, 3) array
        

## Artist.draw {doc}

        Draw the Artist using the given renderer.

        This method will be overridden in the Artist subclasses. Typically,
        it is implemented to not have any effect if the Artist is not visible
        (`.Artist.get_visible` is *False*).

        Parameters
        ----------
        renderer : `.RendererBase` subclass.
        

## Artist.set_alpha {doc}

        Set the alpha value used for blending - not supported on all backends.

        Parameters
        ----------
        alpha : float
        

## Artist.set_visible {doc}

        Set the artist's visibility.

        Parameters
        ----------
        b : bool
        

## Artist.set_animated {doc}

        Set the artist's animation state.

        Parameters
        ----------
        b : bool
        

## Artist.set_in_layout {doc}

        Set if artist is to be included in layout calculations,
        E.g. :doc:`/tutorials/intermediate/constrainedlayout_guide`,
        `.Figure.tight_layout()`, and
        ``fig.savefig(fname, bbox_inches='tight')``.

        Parameters
        ----------
        in_layout : bool
        

## Artist.update {doc}

        Update this artist's properties from the dictionary *props*.
        

## Artist.update._update_property {doc}
Sorting out how to update property (setter or setattr).

            Parameters
            ----------
            k : str
                The name of property to update
            v : obj
                The value to assign to the property

            Returns
            -------
            ret : obj or None
                If using a `set_*` method return it's return, else None.
            

## Artist.update._update_property#if:k in {'axes'} {lead}
white list attributes we want to be able to update through
art.update, art.set, setp

## Artist.get_label {doc}
Return the label used for this artist in the legend.

## Artist.set_label {doc}

        Set a label that will be displayed in the legend.

        Parameters
        ----------
        s : object
            *s* will be converted to a string by calling `str`.
        

## Artist.get_zorder {doc}
Return the artist's zorder.

## Artist.set_zorder {doc}

        Set the zorder for the artist.  Artists with lower zorder
        values are drawn first.

        Parameters
        ----------
        level : float
        

## Artist.update_from {doc}
Copy properties from *other* to *self*.

## Artist.properties {doc}
Return a dictionary of all the properties of the artist.

## Artist.set {doc}
A property batch setter.  Pass *kwargs* to set properties.

## Artist.findobj {doc}

        Find artist objects.

        Recursively find all `.Artist` instances contained in the artist.

        Parameters
        ----------
        match
            A filter criterion for the matches. This can be

            - *None*: Return all objects contained in artist.
            - A function with signature ``def match(artist: Artist) -> bool``.
              The result will only contain artists for which the function
              returns *True*.
            - A class instance: e.g., `.Line2D`. The result will only contain
              artists of this class or its subclasses (``isinstance`` check).

        include_self : bool
            Include *self* in the list to be checked for a match.

        Returns
        -------
        artists : list of `.Artist`

        

## Artist.findobj#if:match is None {trail}
always return True

## Artist.get_cursor_data {doc}

        Return the cursor data for a given event.

        .. note::
            This method is intended to be overridden by artist subclasses.
            As an end-user of Matplotlib you will most likely not call this
            method yourself.

        Cursor data can be used by Artists to provide additional context
        information for a given event. The default implementation just returns
        *None*.

        Subclasses can override the method and return arbitrary data. However,
        when doing so, they must ensure that `.format_cursor_data` can convert
        the data to a string representation.

        The only current use case is displaying the z-value of an `.AxesImage`
        in the status bar of a plot window, while moving the mouse.

        Parameters
        ----------
        event : `matplotlib.backend_bases.MouseEvent`

        See Also
        --------
        format_cursor_data

        

## Artist.format_cursor_data {doc}

        Return a string representation of *data*.

        .. note::
            This method is intended to be overridden by artist subclasses.
            As an end-user of Matplotlib you will most likely not call this
            method yourself.

        The default implementation converts ints and floats and arrays of ints
        and floats into a comma-separated string enclosed in square brackets.

        See Also
        --------
        get_cursor_data
        

## ArtistInspector {doc}

    A helper class to inspect an `~matplotlib.artist.Artist` and return
    information about its settable properties and their current values.
    

## ArtistInspector.__init__ {doc}

        Initialize the artist inspector with an `Artist` or an iterable of
        `Artist`\s.  If an iterable is used, we assume it is a homogeneous
        sequence (all `Artists` are of the same type) and it is your
        responsibility to make sure this is so.
        

## ArtistInspector.get_aliases {doc}

        Get a dict mapping property fullnames to sets of aliases for each alias
        in the :class:`~matplotlib.artist.ArtistInspector`.

        e.g., for lines::

          {'markerfacecolor': {'mfc'},
           'linewidth'      : {'lw'},
          }
        

## ArtistInspector.get_aliases#for:name in names/assign:propname/arg:"`({}.*)`".format(name[:4])/arg:name[:4] {trail}
get_.*/set_.*

## ArtistInspector.get_valid_values {doc}

        Get the legal arguments for the setter associated with *attr*.

        This is done by querying the docstring of the setter for a line that
        begins with "ACCEPTS:" or ".. ACCEPTS:", and then by looking for a
        numpydoc-style documentation for the setter's first argument.
        

## ArtistInspector.get_valid_values#assign:param_name {lead}
Much faster than list(inspect.signature(func).parameters)[1],
although barely relevant wrt. matplotlib's total import time.

## ArtistInspector.get_valid_values#assign:match~2 {lead}
We could set the presence * based on whether the parameter is a
varargs (it can't be a varkwargs) but it's not really worth the it.

## ArtistInspector._get_setters_and_targets {doc}

        Get the attribute strings and a full path to where the setter
        is defined for all setters in an object.
        

## ArtistInspector._replace_path {doc}

        Changes the full path to the public API path that is used
        in sphinx. This is needed for links to work.
        

## ArtistInspector.get_setters {doc}

        Get the attribute strings with setters for object.  e.g., for a line,
        return ``['markerfacecolor', 'linewidth', ....]``.
        

## ArtistInspector.is_alias {doc}
Return whether method object *o* is an alias for another method.

## ArtistInspector.aliased_name {doc}

        Return 'PROPNAME or alias' if *s* has an alias, else return 'PROPNAME'.

        e.g., for the line markerfacecolor property, which has an
        alias, return 'markerfacecolor or mfc' and for the transform
        property, which does not, return 'transform'.
        

## ArtistInspector.aliased_name_rest {doc}

        Return 'PROPNAME or alias' if *s* has an alias, else return 'PROPNAME',
        formatted for ReST.

        e.g., for the line markerfacecolor property, which has an
        alias, return 'markerfacecolor or mfc' and for the transform
        property, which does not, return 'transform'.
        

## ArtistInspector.pprint_setters {doc}

        If *prop* is *None*, return a list of strings of all settable
        properties and their valid values.

        If *prop* is not *None*, it is a valid property name and that
        property will be returned as a string of property : valid
        values.
        

## ArtistInspector.pprint_setters_rest {doc}

        If *prop* is *None*, return a list of strings of all settable
        properties and their valid values.  Format the output for ReST

        If *prop* is not *None*, it is a valid property name and that
        property will be returned as a string of property : valid
        values.
        

## ArtistInspector.properties {doc}
Return a dictionary mapping property name -> value.

## ArtistInspector.pprint_getters {doc}
Return the getters and actual values as list of strings.

## getp {doc}

    Return the value of object's property.  *property* is an optional string
    for the property you want to return

    Example usage::

        getp(obj)  # get all the object properties
        getp(obj, 'linestyle')  # get the linestyle property

    *obj* is a :class:`Artist` instance, e.g.,
    :class:`~matplotlib.lines.Line2D` or an instance of a
    :class:`~matplotlib.axes.Axes` or :class:`matplotlib.text.Text`.
    If the *property* is 'somename', this function returns

      obj.get_somename()

    :func:`getp` can be used to query all the gettable properties with
    ``getp(obj)``. Many properties have aliases for shorter typing, e.g.
    'lw' is an alias for 'linewidth'.  In the output, aliases and full
    property names will be listed as:

      property or alias = value

    e.g.:

      linewidth or lw = 2
    

## get {lead}
alias

## setp#assign:printArgs {lead}
file has to be popped before checking if kwargs is empty

## setp#assign:funcvals {lead}
put args into ordereddict to maintain order

## kwdoc {doc}

    Inspect an `~matplotlib.artist.Artist` class (using `.ArtistInspector`) and
    return information about its settable properties and their current values.

    Parameters
    ----------
    artist : `~matplotlib.artist.Artist` or an iterable of `Artist`\s

    Returns
    -------
    string
        The settable properties of *artist*, as plain text if
        :rc:`docstring.hardcopy` is False and as a rst table (intended for
        use in Sphinx) if it is True.
    
