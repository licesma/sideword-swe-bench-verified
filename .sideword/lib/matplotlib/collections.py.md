---
style: numpy
---

## <module> {doc}

Classes for the efficient drawing of large collections of objects that
share most properties, e.g., a large number of line segments or
polygons.

The classes are not meant to be as flexible as their single element
counterparts (e.g., you may not be able to select all line styles) but
they are meant to be fast for common use cases (e.g., a large set of solid
line segments).


## Collection#decorator:_api.define_aliases {lead}
"color" is excluded; it is a compound setter, and its docstring differs
in LineCollection.

## Collection {doc}

    Base class for Collections. Must be subclassed to be usable.

    A Collection represents a sequence of `.Patch`\es that can be drawn
    more efficiently together than individually. For example, when a single
    path is being drawn repeatedly at different offsets, the renderer can
    typically execute a ``draw_marker()`` call much more efficiently than a
    series of repeated calls to ``draw_path()`` with the offsets put in
    one-by-one.

    Most properties of a collection can be configured per-element. Therefore,
    Collections have "plural" versions of many of the properties of a `.Patch`
    (e.g. `.Collection.get_paths` instead of `.Patch.get_path`). Exceptions are
    the *zorder*, *hatch*, *pickradius*, *capstyle* and *joinstyle* properties,
    which can only be set globally for the whole collection.

    Besides these exceptions, all properties can be specified as single values
    (applying to all elements) or sequences of values. The property of the
    ``i``\th element of the collection is::

      prop[i % len(prop)]

    Each Collection can optionally be used as its own `.ScalarMappable` by
    passing the *norm* and *cmap* parameters to its constructor. If the
    Collection's `.ScalarMappable` matrix ``_A`` has been set (via a call
    to `.Collection.set_array`), then at draw time this internal scalar
    mappable will be used to set the ``facecolors`` and ``edgecolors``,
    ignoring those that were manually passed in.
    

## Collection._transforms {lead}
: Either a list of 3x3 arrays or an Nx3x3 array (representing N
: transforms), suitable for the `all_transforms` argument to
: `~matplotlib.backend_bases.RendererBase.draw_path_collection`;
: each 3x3 array is used to initialize an
: `~matplotlib.transforms.Affine2D` object.
: Each kind of collection defines this based on its arguments.

## Collection._edge_default {lead}
Whether to draw an edge by default.  Set on a
subclass-by-subclass basis.

## Collection.__init__#param:norm {trail}
optional for ScalarMappable

## Collection.__init__#param:cmap {trail}
ditto

## Collection.__init__ {doc}

        Parameters
        ----------
        edgecolors : color or list of colors, default: :rc:`patch.edgecolor`
            Edge color for each patch making up the collection. The special
            value 'face' can be passed to make the edgecolor match the
            facecolor.
        facecolors : color or list of colors, default: :rc:`patch.facecolor`
            Face color for each patch making up the collection.
        linewidths : float or list of floats, default: :rc:`patch.linewidth`
            Line width for each patch making up the collection.
        linestyles : str or tuple or list thereof, default: 'solid'
            Valid strings are ['solid', 'dashed', 'dashdot', 'dotted', '-',
            '--', '-.', ':']. Dash tuples should be of the form::

                (offset, onoffseq),

            where *onoffseq* is an even length tuple of on and off ink lengths
            in points. For examples, see
            :doc:`/gallery/lines_bars_and_markers/linestyles`.
        capstyle : `.CapStyle`-like, default: :rc:`patch.capstyle`
            Style to use for capping lines for all paths in the collection.
            Allowed values are %(CapStyle)s.
        joinstyle : `.JoinStyle`-like, default: :rc:`patch.joinstyle`
            Style to use for joining lines for all paths in the collection.
            Allowed values are %(JoinStyle)s.
        antialiaseds : bool or list of bool, default: :rc:`patch.antialiased`
            Whether each patch in the collection should be drawn with
            antialiasing.
        offsets : (float, float) or list thereof, default: (0, 0)
            A vector by which to translate each patch after rendering (default
            is no translation). The translation is performed in screen (pixel)
            coordinates (i.e. after the Artist's transform is applied).
        offset_transform : `~.Transform`, default: `.IdentityTransform`
            A single transform which will be applied to each *offsets* vector
            before it is used.
        norm : `~.colors.Normalize`, optional
            Forwarded to `.ScalarMappable`. The default of
            ``None`` means that the first draw call will set ``vmin`` and
            ``vmax`` using the minimum and maximum values of the data.
        cmap : `~.colors.Colormap`, optional
            Forwarded to `.ScalarMappable`. The default of
            ``None`` will result in :rc:`image.cmap` being used.
        hatch : str, optional
            Hatching pattern to use in filled paths, if any. Valid strings are
            ['/', '\\', '|', '-', '+', 'x', 'o', 'O', '.', '*']. See
            :doc:`/gallery/shapes_and_collections/hatch_style_reference` for
            the meaning of each hatch type.
        pickradius : float, default: 5.0
            If ``pickradius <= 0``, then `.Collection.contains` will return
            ``True`` whenever the test point is inside of one of the polygons
            formed by the control points of a Path in the Collection. On the
            other hand, if it is greater than 0, then we instead check if the
            test point is contained in a stroke of width ``2*pickradius``
            following any of the Paths in the Collection.
        urls : list of str, default: None
            A URL for each patch to link to once drawn. Currently only works
            for the SVG backend. See :doc:`/gallery/misc/hyperlinks_sgskip` for
            examples.
        zorder : float, default: 1
            The drawing order, shared by all Patches in the Collection. See
            :doc:`/gallery/misc/zorder_demo` for all defaults and examples.
        

## Collection._us_linestyles {lead}
list of un-scaled dash patterns
this is needed scaling the dash pattern by linewidth

## Collection._linestyles {lead}
list of dash patterns

## Collection._us_lw {lead}
list of unbroadcast/scaled linewidths

## Collection._face_is_mapped {lead}
Flags set by _set_mappable_flags: are colors from mapping an array?

## Collection._mapped_colors {trail}
calculated in update_scalarmappable

## Collection.__init__#if:offsets is not None/if:offsets.shape == (2,) {lead}
Broadcast (2,) -> (1, 2) but nothing else.

## Collection.get_offset_transform {doc}
Return the `.Transform` instance used by this artist offset.

## Collection.set_offset_transform {doc}

        Set the artist offset transform.

        Parameters
        ----------
        offset_transform : `.Transform`
        

## Collection.get_datalim#param:self {post}
Calculate the data limits and return them as a `.Bbox`.

This operation depends on the transforms for the data in the
collection and whether the collection has offsets:

1. offsets = None, transform child of transData: use the paths for
the automatic limits (i.e. for LineCollection in streamline).
2. offsets != None: offset_transform is child of transData:

   a. transform is child of transData: use the path + offset for
      limits (i.e for bar).
   b. transform is not a child of transData: just use the offsets
      for the limits (i.e. for scatter)

3. otherwise return a null Bbox.

## Collection.get_datalim#if:not (isinstance(offset_trf, transforms.IdentityTransform) or offset_trf.contains_branch(transData))/return {lead}
if the offsets are in some coords other than data,
then don't use them for autoscaling.

## Collection.get_datalim#if:not len(paths)/return {lead}
No paths to transform

## Collection.get_datalim#if:not transform.is_affine/assign:paths {post}
Don't convert transform to transform.get_affine() here because
we may have transform.contains_branch(transData) but not
transforms.get_affine().contains_branch(transData).  But later,
be careful to only apply the affine part that remains.

## Collection.get_datalim#if:any(transform.contains_branch_seperately(transData))/if:isinstance(offsets, np.ma.MaskedArray) {lead}
collections that are just in data units (like quiver)
can properly have the axes limits set by their shape +
offset.  LineCollections that have no offsets can
also use this algorithm (like streamplot).

## Collection.get_datalim#if:any(transform.contains_branch_seperately(transData))/if:isinstance(offsets, np.ma.MaskedArray)/assign:offsets/arg:np.nan {post}
get_path_collection_extents handles nan but not masked arrays

## Collection.get_datalim#if:self._offsets is not None {lead}
NOTE: None is the default case where no offsets were passed in

## Collection.get_datalim#if:self._offsets is not None/assign:offsets~1 {lead}
this is for collections that have their paths (shapes)
in physical, axes-relative, or figure-relative units
(i.e. like scatter). We can't uniquely set limits based on
those shapes, so we just set the limits based on their
location.

## Collection.get_datalim#if:self._offsets is not None/assign:offsets~2 {lead}
note A-B means A B^{-1}

## Collection.get_window_extent#return {lead}
TODO: check to ensure that this does not fail for
cases other than scatter plot legend

## Collection._prepare_points#param:self {post}
Helper for drawing and hit testing.

## Collection._prepare_points#if:not offset_trf.is_affine/assign:offset_trf {lead}
This might have changed an ndarray into a masked array.

## Collection._prepare_points#if:isinstance(offsets, np.ma.MaskedArray)/assign:offsets/arg:np.nan {post}
Changing from a masked array to nan-filled ndarray
is probably most efficient at this point.

## Collection.draw#assign:trans {lead}
If the collection is made up of a single shape/color/stroke,
it can be rendered once and blitted multiple times, using
`draw_markers` rather than `draw_path_collection`.  This is
*much* faster for Agg, and results in smaller file sizes in
PDF/SVG/PS.

## Collection.draw#if:do_single_path_optimization/else/call:renderer.draw_path_collection/arg:"screen" {trail}
offset_position, kept for backcompat.

## Collection.set_pickradius {doc}

        Set the pick radius used for containment tests.

        Parameters
        ----------
        pr : float
            Pick radius, in points.
        

## Collection.contains {doc}

        Test whether the mouse event occurred in the collection.

        Returns ``bool, dict(ind=itemlist)``, where every item in itemlist
        contains the event.
        

## Collection.contains#assign:pickradius {lead}
the bool, not just nonzero or 1

## Collection.contains#assign:ind {lead}
Tests if the point is contained on one of the polygons formed
by the control points of each of the paths. A point is considered
"on" a path if it would lie within a stroke of width 2*pickradius
following the path. If pickradius <= 0, then we instead simply check
if the point is *inside* of the path instead.

## Collection.set_urls {doc}

        Parameters
        ----------
        urls : list of str or None

        Notes
        -----
        URLs are currently only implemented by the SVG backend. They are
        ignored by all other backends.
        

## Collection.get_urls {doc}

        Return a list of URLs, one for each element of the collection.

        The list contains *None* for elements without a URL. See
        :doc:`/gallery/misc/hyperlinks_sgskip` for an example.
        

## Collection.set_hatch {doc}

        Set the hatching pattern

        *hatch* can be one of::

          /   - diagonal hatching
          \   - back diagonal
          |   - vertical
          -   - horizontal
          +   - crossed
          x   - crossed diagonal
          o   - small circle
          O   - large circle
          .   - dots
          *   - stars

        Letters can be combined, in which case all the specified
        hatchings are done.  If same letter repeats, it increases the
        density of hatching of that pattern.

        Hatching is supported in the PostScript, PDF, SVG and Agg
        backends only.

        Unlike other properties such as linewidth and colors, hatching
        can only be specified for the collection as a whole, not separately
        for each member.

        Parameters
        ----------
        hatch : {'/', '\\', '|', '-', '+', 'x', 'o', 'O', '.', '*'}
        

## Collection.set_hatch#call:mhatch._validate_hatch_pattern {lead}
Use validate_hatch(list) after deprecation.

## Collection.get_hatch {doc}
Return the current hatching pattern.

## Collection.set_offsets {doc}

        Set the offsets for the collection.

        Parameters
        ----------
        offsets : (N, 2) or (2,) array-like
        

## Collection.set_offsets#if:offsets.shape == (2,) {trail}
Broadcast (2,) -> (1, 2) but nothing else.

## Collection.get_offsets {doc}
Return the offsets for the collection.

## Collection.get_offsets#return {lead}
Default to zeros in the no-offset (None) case

## Collection._get_default_linewidth#return {lead}
This may be overridden in a subclass.

## Collection._get_default_linewidth#return {trail}
validated as float

## Collection.set_linewidth {doc}

        Set the linewidth(s) for the collection.  *lw* can be a scalar
        or a sequence; if it is a sequence the patches will cycle
        through the sequence

        Parameters
        ----------
        lw : float or list of floats
        

## Collection.set_linewidth#assign:self._us_lw {lead}
get the un-scaled/broadcast lw

## Collection.set_linewidth#assign:self._linewidths, self._linestyles {lead}
scale all of the dash patterns.

## Collection.set_linestyle {doc}

        Set the linestyle(s) for the collection.

        ===========================   =================
        linestyle                     description
        ===========================   =================
        ``'-'`` or ``'solid'``        solid line
        ``'--'`` or  ``'dashed'``     dashed line
        ``'-.'`` or  ``'dashdot'``    dash-dotted line
        ``':'`` or ``'dotted'``       dotted line
        ===========================   =================

        Alternatively a dash tuple of the following form can be provided::

            (offset, onoffseq),

        where ``onoffseq`` is an even length tuple of on and off ink in points.

        Parameters
        ----------
        ls : str or tuple or list thereof
            Valid values for individual linestyles include {'-', '--', '-.',
            ':', '', (offset, on-off-seq)}. See `.Line2D.set_linestyle` for a
            complete description.
        

## Collection.set_linestyle#assign:self._us_linestyles {lead}
get the list of raw 'unscaled' dash patterns

## Collection.set_linestyle#assign:self._linewidths, self._linestyles {lead}
broadcast and scale the lw and dash patterns

## Collection.set_capstyle {doc}

        Set the `.CapStyle` for the collection (for all its elements).

        Parameters
        ----------
        cs : `.CapStyle` or %(CapStyle)s
        

## Collection.set_joinstyle {doc}

        Set the `.JoinStyle` for the collection (for all its elements).

        Parameters
        ----------
        js : `.JoinStyle` or %(JoinStyle)s
        

## Collection._bcast_lwls {doc}

        Internal helper function to broadcast + scale ls/lw

        In the collection drawing code, the linewidth and linestyle are cycled
        through as circular buffers (via ``v[i % len(v)]``).  Thus, if we are
        going to scale the dash pattern at set time (not draw time) we need to
        do the broadcasting now and expand both lists to be the same length.

        Parameters
        ----------
        linewidths : list
            line widths of collection
        dashes : list
            dash specification (offset, (dash pattern tuple))

        Returns
        -------
        linewidths, dashes : list
            Will be the same length, dashes are scaled by paired linewidth
        

## Collection._bcast_lwls#if:len(dashes) != len(linewidths) {lead}
make sure they are the same length so we can zip them

## Collection._bcast_lwls#assign:dashes {lead}
scale the dash patterns

## Collection.set_antialiased {doc}

        Set the antialiasing state for rendering.

        Parameters
        ----------
        aa : bool or list of bools
        

## Collection._get_default_antialiased#return {lead}
This may be overridden in a subclass.

## Collection.set_color {doc}

        Set both the edgecolor and the facecolor.

        Parameters
        ----------
        c : color or list of rgba tuples

        See Also
        --------
        Collection.set_facecolor, Collection.set_edgecolor
            For setting the edge or face color individually.
        

## Collection._get_default_facecolor#return {lead}
This may be overridden in a subclass.

## Collection.set_facecolor {doc}

        Set the facecolor(s) of the collection. *c* can be a color (all patches
        have same color), or a sequence of colors; if it is a sequence the
        patches will cycle through the sequence.

        If *c* is 'none', the patch will not be filled.

        Parameters
        ----------
        c : color or list of colors
        

## Collection._get_default_edgecolor#return {lead}
This may be overridden in a subclass.

## Collection.set_edgecolor {doc}

        Set the edgecolor(s) of the collection.

        Parameters
        ----------
        c : color or list of colors or 'face'
            The collection edgecolor(s).  If a sequence, the patches cycle
            through it.  If 'face', match the facecolor.
        

## Collection.set_edgecolor#if:isinstance(c, str) and c.lower() in ("none", "face") {lead}
We pass through a default value for use in LineCollection.
This allows us to maintain None as the default indicator in
_original_edgecolor.

## Collection.set_alpha {doc}

        Set the transparency of the collection.

        Parameters
        ----------
        alpha : float or array of float or None
            If not None, *alpha* values must be between 0 and 1, inclusive.
            If an array is provided, its length must match the number of
            elements in the collection.  Masked values and nans are not
            supported.
        

## Collection._set_mappable_flags {doc}

        Determine whether edges and/or faces are color-mapped.

        This is a helper for update_scalarmappable.
        It sets Boolean flags '_edge_is_mapped' and '_face_is_mapped'.

        Returns
        -------
        mapping_change : bool
            True if either flag is True, or if a flag has changed.
        

## Collection._set_mappable_flags#assign:edge0 {lead}
The flags are initialized to None to ensure this returns True
the first time it is called.

## Collection._set_mappable_flags#assign:self._edge_is_mapped {lead}
After returning, the flags must be Booleans, not None.

## Collection.update_scalarmappable {doc}

        Update colors from the scalar mappable array, if any.

        Assign colors to edges and faces based on the array and/or
        colors that were directly set, as appropriate.
        

## Collection.update_scalarmappable#if:self._A is not None {lead}
Allow possibility to call 'self.set_array(None)'.

## Collection.update_scalarmappable#if:self._A is not None/if:self._A.ndim > 1 and not isinstance(self, QuadMesh) {lead}
QuadMesh can map 2d arrays (but pcolormesh supplies 1d array)

## Collection._alpha {lead}
pcolormesh, scatter, maybe others flatten their _A

## Collection.get_fill {doc}
Return whether face is colored.

## Collection.update_from {doc}
Copy properties from other to self.

## Collection._A {lead}
update_from for scalarmappable

## _CollectionWithSizes {doc}

    Base class for collections that have an array of sizes.
    

## _CollectionWithSizes.get_sizes {doc}

        Return the sizes ('areas') of the elements in the collection.

        Returns
        -------
        array
            The 'area' of each element.
        

## _CollectionWithSizes.set_sizes {doc}

        Set the sizes of each member of the collection.

        Parameters
        ----------
        sizes : ndarray or None
            The size to set for each element of the collection.  The
            value is the 'area' of the element.
        dpi : float, default: 72
            The dpi of the canvas.
        

## PathCollection {doc}

    A collection of `~.path.Path`\s, as created by e.g. `~.Axes.scatter`.
    

## PathCollection.__init__ {doc}

        Parameters
        ----------
        paths : list of `.path.Path`
            The paths that will make up the `.Collection`.
        sizes : array-like
            The factor by which to scale each drawn `~.path.Path`. One unit
            squared in the Path's data space is scaled to be ``sizes**2``
            points when rendered.
        **kwargs
            Forwarded to `.Collection`.
        

## PathCollection.legend_elements {doc}

        Create legend handles and labels for a PathCollection.

        Each legend handle is a `.Line2D` representing the Path that was drawn,
        and each label is a string what each Path represents.

        This is useful for obtaining a legend for a `~.Axes.scatter` plot;
        e.g.::

            scatter = plt.scatter([1, 2, 3],  [4, 5, 6],  c=[7, 2, 3])
            plt.legend(*scatter.legend_elements())

        creates three legend elements, one for each color with the numerical
        values passed to *c* as the labels.

        Also see the :ref:`automatedlegendcreation` example.

        Parameters
        ----------
        prop : {"colors", "sizes"}, default: "colors"
            If "colors", the legend handles will show the different colors of
            the collection. If "sizes", the legend will show the different
            sizes. To set both, use *kwargs* to directly edit the `.Line2D`
            properties.
        num : int, None, "auto" (default), array-like, or `~.ticker.Locator`
            Target number of elements to create.
            If None, use all unique elements of the mappable array. If an
            integer, target to use *num* elements in the normed range.
            If *"auto"*, try to determine which option better suits the nature
            of the data.
            The number of created elements may slightly deviate from *num* due
            to a `~.ticker.Locator` being used to find useful locations.
            If a list or array, use exactly those elements for the legend.
            Finally, a `~.ticker.Locator` can be provided.
        fmt : str, `~matplotlib.ticker.Formatter`, or None (default)
            The format or formatter to use for the labels. If a string must be
            a valid input for a `.StrMethodFormatter`. If None (the default),
            use a `.ScalarFormatter`.
        func : function, default: ``lambda x: x``
            Function to calculate the labels.  Often the size (or color)
            argument to `~.Axes.scatter` will have been pre-processed by the
            user using a function ``s = f(x)`` to make the markers visible;
            e.g. ``size = np.log10(x)``.  Providing the inverse of this
            function here allows that pre-processing to be inverted, so that
            the legend labels have the correct values; e.g. ``func = lambda
            x: 10**x``.
        **kwargs
            Allowed keyword arguments are *color* and *size*. E.g. it may be
            useful to set the color of the markers if *prop="sizes"* is used;
            similarly to set the size of the markers if *prop="colors"* is
            used. Any further parameters are passed onto the `.Line2D`
            instance. This may be useful to e.g. specify a different
            *markeredgecolor* or *alpha* for the legend handles.

        Returns
        -------
        handles : list of `.Line2D`
            Visual representation of each element of the legend.
        labels : list of str
            The string labels for elements of the legend.
        

## PolyCollection.__init__ {doc}

        Parameters
        ----------
        verts : list of array-like
            The sequence of polygons [*verts0*, *verts1*, ...] where each
            element *verts_i* defines the vertices of polygon *i* as a 2D
            array-like of shape (M, 2).
        sizes : array-like, default: None
            Squared scaling factors for the polygons. The coordinates of each
            polygon *verts_i* are multiplied by the square-root of the
            corresponding entry in *sizes* (i.e., *sizes* specify the scaling
            of areas). The scaling is applied before the Artist master
            transform.
        closed : bool, default: True
            Whether the polygon should be closed by adding a CLOSEPOLY
            connection at the end.
        **kwargs
            Forwarded to `.Collection`.
        

## PolyCollection.set_verts {doc}

        Set the vertices of the polygons.

        Parameters
        ----------
        verts : list of array-like
            The sequence of polygons [*verts0*, *verts1*, ...] where each
            element *verts_i* defines the vertices of polygon *i* as a 2D
            array-like of shape (M, 2).
        closed : bool, default: True
            Whether the polygon should be closed by adding a CLOSEPOLY
            connection at the end.
        

## PolyCollection.set_verts#if:not closed {lead}
No need to do anything fancy if the path isn't closed.

## PolyCollection.set_verts#if:isinstance(verts, np.ndarray) and len(verts.shape) == 3 {lead}
Fast path for arrays

## PolyCollection.set_verts#if:isinstance(verts, np.ndarray) and len(verts.shape) == 3/assign:codes {lead}
Creating the codes once is much faster than having Path do it
separately each time by passing closed=True.

## PolyCollection.set_verts_and_codes {doc}
Initialize vertices with path codes.

## BrokenBarHCollection {doc}

    A collection of horizontal bars spanning *yrange* with a sequence of
    *xranges*.
    

## BrokenBarHCollection.__init__ {doc}

        Parameters
        ----------
        xranges : list of (float, float)
            The sequence of (left-edge-position, width) pairs for each bar.
        yrange : (float, float)
            The (lower-edge, height) common to all bars.
        **kwargs
            Forwarded to `.Collection`.
        

## BrokenBarHCollection.span_where {doc}

        Return a `.BrokenBarHCollection` that plots horizontal bars from
        over the regions in *x* where *where* is True.  The bars range
        on the y-axis from *ymin* to *ymax*

        *kwargs* are passed on to the collection.
        

## RegularPolyCollection {doc}
A collection of n-sided regular polygons.

## RegularPolyCollection.__init__ {doc}

        Parameters
        ----------
        numsides : int
            The number of sides of the polygon.
        rotation : float
            The rotation of the polygon in radians.
        sizes : tuple of float
            The area of the circle circumscribing the polygon in points^2.
        **kwargs
            Forwarded to `.Collection`.

        Examples
        --------
        See :doc:`/gallery/event_handling/lasso_demo` for a complete example::

            offsets = np.random.rand(20, 2)
            facecolors = [cm.jet(x) for x in np.random.rand(20)]

            collection = RegularPolyCollection(
                numsides=5, # a pentagon
                rotation=0, sizes=(50,),
                facecolors=facecolors,
                edgecolors=("black",),
                linewidths=(1,),
                offsets=offsets,
                offset_transform=ax.transData,
                )
        

## RegularPolyCollection.draw#call:Collection.draw {lead}
Explicitly not super().draw, because set_sizes must be called before
updating self._transforms.

## StarPolygonCollection {doc}
Draw a collection of regular stars with *numsides* points.

## AsteriskPolygonCollection {doc}
Draw a collection of regular asterisks with *numsides* points.

## LineCollection {doc}

    Represents a sequence of `.Line2D`\s that should be drawn together.

    This class extends `.Collection` to represent a sequence of
    `.Line2D`\s instead of just a sequence of `.Patch`\s.
    Just as in `.Collection`, each property of a *LineCollection* may be either
    a single value or a list of values. This list is then used cyclically for
    each element of the LineCollection, so the property of the ``i``\th element
    of the collection is::

      prop[i % len(prop)]

    The properties of each member of a *LineCollection* default to their values
    in :rc:`lines.*` instead of :rc:`patch.*`, and the property *colors* is
    added in place of *edgecolors*.
    

## LineCollection.__init__ {lead}
Can be None.

## LineCollection.__init__#param:zorder {trail}
Collection.zorder is 1

## LineCollection.__init__ {doc}

        Parameters
        ----------
        segments : list of array-like
            A sequence of (*line0*, *line1*, *line2*), where::

                linen = (x0, y0), (x1, y1), ... (xm, ym)

            or the equivalent numpy array with two columns. Each line
            can have a different number of segments.
        linewidths : float or list of float, default: :rc:`lines.linewidth`
            The width of each line in points.
        colors : color or list of color, default: :rc:`lines.color`
            A sequence of RGBA tuples (e.g., arbitrary color strings, etc, not
            allowed).
        antialiaseds : bool or list of bool, default: :rc:`lines.antialiased`
            Whether to use antialiasing for each line.
        zorder : int, default: 2
            zorder of the lines once drawn.

        facecolors : color or list of color, default: 'none'
            When setting *facecolors*, each line is interpreted as a boundary
            for an area, implicitly closing the path from the last point to the
            first point. The enclosed area is filled with *facecolor*.
            In order to manually specify what should count as the "interior" of
            each line, please use `.PathCollection` instead, where the
            "interior" can be specified by appropriate usage of
            `~.path.Path.CLOSEPOLY`.

        **kwargs
            Forwarded to `.Collection`.
        

## LineCollection.__init__#call:kwargs.setdefault {lead}
Unfortunately, mplot3d needs this explicit setting of 'facecolors'.

## LineCollection.set_verts {trail}
for compatibility with PolyCollection

## LineCollection.get_segments {doc}

        Returns
        -------
        list
            List of segments in the LineCollection. Each list item contains an
            array of vertices.
        

## LineCollection.get_segments#for:path in self._paths/assign:vertices~1 {lead}
Never simplify here, we want to get the data-space values
back and there in no way to know the "right" simplification
threshold so never try.

## LineCollection.set_color {doc}

        Set the edgecolor(s) of the LineCollection.

        Parameters
        ----------
        c : color or list of colors
            Single color (all lines have same color), or a
            sequence of rgba tuples; if it is a sequence the lines will
            cycle through the sequence.
        

## LineCollection.get_colors {trail}
for compatibility with old versions

## EventCollection {doc}

    A collection of locations along a single axis at which an "event" occurred.

    The events are given by a 1-dimensional array. They do not have an
    amplitude and are displayed as parallel lines.
    

## EventCollection.__init__#param:positions {trail}
Cannot be None.

## EventCollection.__init__ {doc}

        Parameters
        ----------
        positions : 1D array-like
            Each value is an event.
        orientation : {'horizontal', 'vertical'}, default: 'horizontal'
            The sequence of events is plotted along this direction.
            The marker lines of the single events are along the orthogonal
            direction.
        lineoffset : float, default: 0
            The offset of the center of the markers from the origin, in the
            direction orthogonal to *orientation*.
        linelength : float, default: 1
            The total height of the marker (i.e. the marker stretches from
            ``lineoffset - linelength/2`` to ``lineoffset + linelength/2``).
        linewidth : float or list thereof, default: :rc:`lines.linewidth`
            The line width of the event lines, in points.
        color : color or list of colors, default: :rc:`lines.color`
            The color of the event lines.
        linestyle : str or tuple or list thereof, default: 'solid'
            Valid strings are ['solid', 'dashed', 'dashdot', 'dotted',
            '-', '--', '-.', ':']. Dash tuples should be of the form::

                (offset, onoffseq),

            where *onoffseq* is an even length tuple of on and off ink
            in points.
        antialiased : bool or list thereof, default: :rc:`lines.antialiased`
            Whether to use antialiasing for drawing the lines.
        **kwargs
            Forwarded to `.LineCollection`.

        Examples
        --------
        .. plot:: gallery/lines_bars_and_markers/eventcollection_demo.py
        

## EventCollection._is_horizontal {trail}
Initial value, may be switched below.

## EventCollection.get_positions {doc}

        Return an array containing the floating-point values of the positions.
        

## EventCollection.set_positions {doc}
Set the positions of the events.

## EventCollection.add_positions {doc}
Add one or more events at the specified positions.

## EventCollection.is_horizontal {doc}
True if the eventcollection is horizontal, False if vertical.

## EventCollection.get_orientation {doc}

        Return the orientation of the event line ('horizontal' or 'vertical').
        

## EventCollection.switch_orientation {doc}

        Switch the orientation of the event line, either from vertical to
        horizontal or vice versus.
        

## EventCollection.set_orientation {doc}

        Set the orientation of the event line.

        Parameters
        ----------
        orientation : {'horizontal', 'vertical'}
        

## EventCollection.get_linelength {doc}
Return the length of the lines used to mark each event.

## EventCollection.set_linelength {doc}
Set the length of the lines used to mark each event.

## EventCollection.get_lineoffset {doc}
Return the offset of the lines used to mark each event.

## EventCollection.set_lineoffset {doc}
Set the offset of the lines used to mark each event.

## EventCollection.get_linewidth {doc}
Get the width of the lines used to mark each event.

## EventCollection.get_color {doc}
Return the color of the lines used to mark each event.

## CircleCollection {doc}
A collection of circles, drawn using splines.

## CircleCollection.__init__ {doc}

        Parameters
        ----------
        sizes : float or array-like
            The area of each circle in points^2.
        **kwargs
            Forwarded to `.Collection`.
        

## EllipseCollection {doc}
A collection of ellipses, drawn using splines.

## EllipseCollection.__init__ {doc}

        Parameters
        ----------
        widths : array-like
            The lengths of the first axes (e.g., major axis lengths).
        heights : array-like
            The lengths of second axes.
        angles : array-like
            The angles of the first axes, degrees CCW from the x-axis.
        units : {'points', 'inches', 'dots', 'width', 'height', 'x', 'y', 'xy'}
            The units in which majors and minors are given; 'width' and
            'height' refer to the dimensions of the axes, while 'x' and 'y'
            refer to the *offsets* data units. 'xy' differs from all others in
            that the angle as plotted varies with the aspect ratio, and equals
            the specified angle only when the aspect ratio is unity.  Hence
            it behaves the same as the `~.patches.Ellipse` with
            ``axes.transData`` as its transform.
        **kwargs
            Forwarded to `Collection`.
        

## EllipseCollection._set_transforms {doc}
Calculate transforms immediately before drawing.

## PatchCollection {doc}

    A generic collection of patches.

    PatchCollection draws faster than a large number of equivalent individual
    Patches. It also makes it easier to assign a colormap to a heterogeneous
    collection of patches.
    

## PatchCollection.__init__ {doc}

        Parameters
        ----------
        patches : list of `.Patch`
            A sequence of Patch objects.  This list may include
            a heterogeneous assortment of different patch types.

        match_original : bool, default: False
            If True, use the colors and linewidths of the original
            patches.  If False, new colors may be assigned by
            providing the standard collection arguments, facecolor,
            edgecolor, linewidths, norm or cmap.

        **kwargs
            All other parameters are forwarded to `.Collection`.

            If any of *edgecolors*, *facecolors*, *linewidths*, *antialiaseds*
            are None, they default to their `.rcParams` patch setting, in
            sequence form.

        Notes
        -----
        The use of `~matplotlib.cm.ScalarMappable` functionality is optional.
        If the `~matplotlib.cm.ScalarMappable` matrix ``_A`` has been set (via
        a call to `~.ScalarMappable.set_array`), at draw time a call to scalar
        mappable will be made to set the face colors.
        

## TriMesh {doc}

    Class for the efficient drawing of a triangular mesh using Gouraud shading.

    A triangular mesh is a `~matplotlib.tri.Triangulation` object.
    

## TriMesh.__init__#assign:xy {lead}
Unfortunately this requires a copy, unless Triangulation
was rewritten.

## TriMesh.convert_mesh_to_paths {doc}

        Convert a given mesh into a sequence of `.Path` objects.

        This function is primarily of use to implementers of backends that do
        not directly support meshes.
        

## TriMesh.draw#assign:tri {lead}
Get a list of triangles and the color at each vertex.

## QuadMesh {doc}

    Class for the efficient drawing of a quadrilateral mesh.

    A quadrilateral mesh is a grid of M by N adjacent quadrilaterals that are
    defined via a (M+1, N+1) grid of vertices. The quadrilateral (m, n) is
    defined by the vertices ::

               (m+1, n) ----------- (m+1, n+1)
                  /                   /
                 /                 /
                /               /
            (m, n) -------- (m, n+1)

    The mesh need not be regular and the polygons need not be convex.

    Parameters
    ----------
    coordinates : (M+1, N+1, 2) array-like
        The vertices. ``coordinates[m, n]`` specifies the (x, y) coordinates
        of vertex (m, n).

    antialiased : bool, default: True

    shading : {'flat', 'gouraud'}, default: 'flat'

    Notes
    -----
    Unlike other `.Collection`\s, the default *pickradius* of `.QuadMesh` is 0,
    i.e. `~.Artist.contains` checks whether the test point is within any of the
    mesh quadrilaterals.

    There exists a deprecated API version ``QuadMesh(M, N, coords)``, where
    the dimensions are given explicitly and ``coords`` is a (M*N, 2)
    array-like. This has been deprecated in Matplotlib 3.5. The following
    describes the semantics of this deprecated API.

    A quadrilateral mesh consists of a grid of vertices.
    The dimensions of this array are (*meshWidth* + 1, *meshHeight* + 1).
    Each vertex in the mesh has a different set of "mesh coordinates"
    representing its position in the topology of the mesh.
    For any values (*m*, *n*) such that 0 <= *m* <= *meshWidth*
    and 0 <= *n* <= *meshHeight*, the vertices at mesh coordinates
    (*m*, *n*), (*m*, *n* + 1), (*m* + 1, *n* + 1), and (*m* + 1, *n*)
    form one of the quadrilaterals in the mesh. There are thus
    (*meshWidth* * *meshHeight*) quadrilaterals in the mesh.  The mesh
    need not be regular and the polygons need not be convex.

    A quadrilateral mesh is represented by a (2 x ((*meshWidth* + 1) *
    (*meshHeight* + 1))) numpy array *coordinates*, where each row is
    the *x* and *y* coordinates of one of the vertices.  To define the
    function that maps from a data point to its corresponding color,
    use the :meth:`set_cmap` method.  Each of these arrays is indexed in
    row-major order by the mesh coordinates of the vertex (or the mesh
    coordinates of the lower left vertex, in the case of the colors).

    For example, the first entry in *coordinates* is the coordinates of the
    vertex at mesh coordinates (0, 0), then the one at (0, 1), then at (0, 2)
    .. (0, meshWidth), (1, 0), (1, 1), and so on.
    

## QuadMesh.__init__#assign:params {lead}
signature deprecation since="3.5": Change to new signature after the
deprecation has expired. Also remove setting __init__.__signature__,
and remove the Notes from the docstring.

## QuadMesh.__init__#if:old_w_h {trail}
The old signature matched.

## QuadMesh.__init__#call:kwargs.setdefault/arg:"pickradius" {post}
end of signature deprecation code

## QuadMesh.__init__#call:super().__init__ {lead}
super init delayed after own init because array kwarg requires
self._coordinates and self._shading

## QuadMesh#assign:__init__.__signature__ {lead}
Only needed during signature deprecation

## QuadMesh.set_array {doc}

        Set the data values.

        Parameters
        ----------
        A : (M, N) array-like or M*N array-like
            If the values are provided as a 2D grid, the shape must match the
            coordinates grid. If the values are 1D, they are reshaped to 2D.
            M, N follow from the coordinates grid, where the coordinates grid
            shape is (M, N) for 'gouraud' *shading* and (M+1, N+1) for 'flat'
            shading.
        

## QuadMesh.get_coordinates {doc}

        Return the vertices of the mesh as an (M+1, N+1, 2) array.

        M, N are the number of quadrilaterals in the rows / columns of the
        mesh, corresponding to (M+1, N+1) vertices.
        The last dimension specifies the components (x, y).
        

## QuadMesh._convert_mesh_to_paths {doc}

        Convert a given mesh into a sequence of `.Path` objects.

        This function is primarily of use to implementers of backends that do
        not directly support quadmeshes.
        

## QuadMesh._convert_mesh_to_triangles {doc}

        Convert a given mesh into a sequence of triangles, each point
        with its own color.  The result can be used to construct a call to
        `~.RendererBase.draw_gouraud_triangle`.
        

## QuadMesh.draw#if:self._shading == 'gouraud'/else/call:renderer.draw_quad_mesh/arg:self.get_facecolor().reshape((-1, 4)) {lead}
Backends expect flattened rgba arrays (n*m, 4) for fc and ec
