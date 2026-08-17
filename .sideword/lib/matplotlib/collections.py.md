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


## Collection {doc}

    Base class for Collections.  Must be subclassed to be usable.

    All properties in a collection must be sequences or scalars;
    if scalars, they will be converted to sequences.  The
    property of the ith element of the collection is::

      prop[i % len(props)]

    Exceptions are *capstyle* and *joinstyle* properties, these can
    only be set globally for the whole collection.

    Keyword arguments and default values:

        * *edgecolors*: None
        * *facecolors*: None
        * *linewidths*: None
        * *capstyle*:   None
        * *joinstyle*:  None
        * *antialiaseds*: None
        * *offsets*: None
        * *transOffset*: transforms.IdentityTransform()
        * *offset_position*: 'screen' (default) or 'data'
        * *norm*: None (optional for
          :class:`matplotlib.cm.ScalarMappable`)
        * *cmap*: None (optional for
          :class:`matplotlib.cm.ScalarMappable`)
        * *hatch*: None
        * *zorder*: 1

    *offsets* and *transOffset* are used to translate the patch after
    rendering (default no offsets).  If offset_position is 'screen'
    (default) the offset is applied after the master transform has
    been applied, that is, the offsets are in screen coordinates.  If
    offset_position is 'data', the offset is applied before the master
    transform, i.e., the offsets are in data coordinates.

    If any of *edgecolors*, *facecolors*, *linewidths*, *antialiaseds*
    are None, they default to their :data:`matplotlib.rcParams` patch
    setting, in sequence form.

    The use of :class:`~matplotlib.cm.ScalarMappable` is optional.  If
    the :class:`~matplotlib.cm.ScalarMappable` matrix _A is not None
    (i.e., a call to set_array has been made), at draw time a call to
    scalar mappable will be made to set the face colors.
    

## Collection._transforms {lead}
: Either a list of 3x3 arrays or an Nx3x3 array of transforms, suitable
: for the `all_transforms` argument to
: :meth:`~matplotlib.backend_bases.RendererBase.draw_path_collection`;
: each 3x3 array is used to initialize an
: :class:`~matplotlib.transforms.Affine2D` object.
: Each kind of collection defines this based on its arguments.

## Collection._edge_default {lead}
Whether to draw an edge by default.  Set on a
subclass-by-subclass basis.

## Collection.__init__#param:norm {trail}
optional for ScalarMappable

## Collection.__init__#param:cmap {trail}
ditto

## Collection.__init__ {doc}

        Create a Collection

        %(Collection)s
        

## Collection._us_linestyles {lead}
list of un-scaled dash patterns
this is needed scaling the dash pattern by linewidth

## Collection._linestyles {lead}
list of dash patterns

## Collection._us_lw {lead}
list of unbroadcast/scaled linewidths

## Collection._is_filled {trail}
May be modified by set_facecolor().

## Collection.__init__#if:offsets is not None/if:offsets.shape == (2,) {lead}
Broadcast (2,) -> (1, 2) but nothing else.

## Collection.get_datalim#if:isinstance(offsets, np.ma.MaskedArray)/assign:offsets/arg:np.nan {post}
get_path_collection_extents handles nan but not masked arrays

## Collection.get_window_extent#return {lead}
TODO: check to ensure that this does not fail for
cases other than scatter plot legend

## Collection._prepare_points#param:self {post}
Helper for drawing and hit testing.

## Collection._prepare_points#if:not transOffset.is_affine/assign:transOffset {lead}
This might have changed an ndarray into a masked array.

## Collection._prepare_points#if:isinstance(offsets, np.ma.MaskedArray)/assign:offsets/arg:np.nan {post}
Changing from a masked array to nan-filled ndarray
is probably most efficient at this point.

## Collection.draw#if:self._hatch/try/except:AttributeError/call:cbook.warn_deprecated {lead}
if we end up with a GC that does not have this method

## Collection.draw#assign:trans {lead}
If the collection is made up of a single shape/color/stroke,
it can be rendered once and blitted multiple times, using
`draw_markers` rather than `draw_path_collection`.  This is
*much* faster for Agg, and results in smaller file sizes in
PDF/SVG/PS.

## Collection.set_pickradius {doc}

        Set the pick radius used for containment tests.

        Parameters
        ----------
        d : float
            Pick radius, in points.
        

## Collection.contains {doc}

        Test whether the mouse event occurred in the collection.

        Returns ``bool, dict(ind=itemlist)``, where every item in itemlist
        contains the event.
        

## Collection.contains#assign:pickradius {lead}
the bool, not just nonzero or 1

## Collection.set_urls {doc}

        Parameters
        ----------
        urls : List[str] or None
        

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
        

## Collection.get_hatch {doc}
Return the current hatching pattern.

## Collection.set_offsets {doc}

        Set the offsets for the collection.

        Parameters
        ----------
        offsets : float or sequence of floats
        

## Collection.set_offsets#if:offsets.shape == (2,) {trail}
Broadcast (2,) -> (1, 2) but nothing else.

## Collection.set_offsets#if:self._uniform_offsets is None {lead}
This decision is based on how they are initialized above in __init__.

## Collection.get_offsets {doc}
Return the offsets for the collection.

## Collection.get_offsets#if:self._uniform_offsets is None {lead}
This decision is based on how they are initialized above in __init__.

## Collection.set_offset_position {doc}

        Set how offsets are applied.  If *offset_position* is 'screen'
        (default) the offset is applied after the master transform has
        been applied, that is, the offsets are in screen coordinates.
        If offset_position is 'data', the offset is applied before the
        master transform, i.e., the offsets are in data coordinates.

        Parameters
        ----------
        offset_position : {'screen', 'data'}
        

## Collection.get_offset_position {doc}

        Returns how offsets are applied for the collection.  If
        *offset_position* is 'screen', the offset is applied after the
        master transform has been applied, that is, the offsets are in
        screen coordinates.  If offset_position is 'data', the offset
        is applied before the master transform, i.e., the offsets are
        in data coordinates.
        

## Collection.set_linewidth {doc}

        Set the linewidth(s) for the collection.  *lw* can be a scalar
        or a sequence; if it is a sequence the patches will cycle
        through the sequence

        Parameters
        ----------
        lw : float or sequence of floats
        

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
        ls : {'-', '--', '-.', ':', '', (offset, on-off-seq), ...}
            The line style.
        

## Collection.set_linestyle#assign:self._us_linestyles {lead}
get the list of raw 'unscaled' dash patterns

## Collection.set_linestyle#assign:self._linewidths, self._linestyles {lead}
broadcast and scale the lw and dash patterns

## Collection.set_capstyle {doc}

        Set the capstyle for the collection (for all its elements).

        Parameters
        ----------
        cs : {'butt', 'round', 'projecting'}
            The capstyle
        

## Collection.set_joinstyle {doc}

        Set the joinstyle for the collection (for all its elements).

        Parameters
        ----------
        js : {'miter', 'round', 'bevel'}
            The joinstyle
        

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
scale the dash patters

## Collection.set_antialiased {doc}

        Set the antialiasing state for rendering.

        Parameters
        ----------
        aa : bool or sequence of bools
        

## Collection.set_color {doc}

        Set both the edgecolor and the facecolor.

        Parameters
        ----------
        c : color or sequence of rgba tuples

        See Also
        --------
        Collection.set_facecolor, Collection.set_edgecolor
            For setting the edge or face color individually.
        

## Collection.set_facecolor {doc}

        Set the facecolor(s) of the collection.  *c* can be a
        matplotlib color spec (all patches have same color), or a
        sequence of specs; if it is a sequence the patches will
        cycle through the sequence.

        If *c* is 'none', the patch will not be filled.

        Parameters
        ----------
        c : color or sequence of colors
        

## Collection._set_edgecolor#try~2/if:c.lower() == 'face' {trail}
Special case: lookup in "get" method.

## Collection.set_edgecolor {doc}

        Set the edgecolor(s) of the collection.

        Parameters
        ----------
        c : color or sequence of colors or 'face'
            The collection edgecolor(s).  If a sequence, the patches cycle
            through it.  If 'face', match the facecolor.
        

## Collection.set_alpha {doc}

        Set the alpha transparencies of the collection.

        Parameters
        ----------
        alpha : float or None
        

## Collection.update_scalarmappable {doc}
Update colors from the scalar mappable array, if it is not None.

## Collection.get_fill {doc}
return whether fill is set

## Collection.update_from {doc}
copy properties from other to self

## Collection._A {lead}
update_from for scalarmappable

## Collection.update_from#assign:self.stale {lead}
self.update_dict = other.update_dict # do we need to copy this? -JJL

## <module>#call:docstring.interpd.update~1 {lead}
these are not available for the object inspector until after the
class is built so we define an initial set here for the init
function and they will be overridden after object defn

## _CollectionWithSizes {doc}

    Base class for collections that have an array of sizes.
    

## _CollectionWithSizes.get_sizes {doc}

        Returns the sizes of the elements in the collection.  The
        value represents the 'area' of the element.

        Returns
        -------
        sizes : array
            The 'area' of each element.
        

## _CollectionWithSizes.set_sizes {doc}

        Set the sizes of each member of the collection.

        Parameters
        ----------
        sizes : ndarray or None
            The size to set for each element of the collection.  The
            value is the 'area' of the element.
        dpi : float
            The dpi of the canvas. Defaults to 72.0.
        

## PathCollection {doc}

    This is the most basic :class:`Collection` subclass.
    A :class:`PathCollection` is e.g. created by a :meth:`~.Axes.scatter` plot.
    

## PathCollection.__init__ {doc}

        *paths* is a sequence of :class:`matplotlib.path.Path`
        instances.

        %(Collection)s
        

## PathCollection.legend_elements {doc}

        Creates legend handles and labels for a PathCollection. This is useful
        for obtaining a legend for a :meth:`~.Axes.scatter` plot. E.g.::

            scatter = plt.scatter([1,2,3], [4,5,6], c=[7,2,3])
            plt.legend(*scatter.legend_elements())

        Also see the :ref:`automatedlegendcreation` example.

        Parameters
        ----------
        prop : string, optional, default *"colors"*
            Can be *"colors"* or *"sizes"*. In case of *"colors"*, the legend
            handles will show the different colors of the collection. In case
            of "sizes", the legend will show the different sizes.
        num : int, None, "auto" (default), array-like, or `~.ticker.Locator`,
            optional
            Target number of elements to create.
            If None, use all unique elements of the mappable array. If an
            integer, target to use *num* elements in the normed range.
            If *"auto"*, try to determine which option better suits the nature
            of the data.
            The number of created elements may slightly deviate from *num* due
            to a `~.ticker.Locator` being used to find useful locations.
            If a list or array, use exactly those elements for the legend.
            Finally, a `~.ticker.Locator` can be provided.
        fmt : string, `~matplotlib.ticker.Formatter`, or None (default)
            The format or formatter to use for the labels. If a string must be
            a valid input for a `~.StrMethodFormatter`. If None (the default),
            use a `~.ScalarFormatter`.
        func : function, default *lambda x: x*
            Function to calculate the labels. Often the size (or color)
            argument to :meth:`~.Axes.scatter` will have been pre-processed
            by the user using a function *s = f(x)* to make the markers
            visible; e.g. *size = np.log10(x)*. Providing the inverse of this
            function here allows that pre-processing to be inverted, so that
            the legend labels have the correct values;
            e.g. *func = np.exp(x, 10)*.
        kwargs : further parameters
            Allowed kwargs are *color* and *size*. E.g. it may be useful to
            set the color of the markers if *prop="sizes"* is used; similarly
            to set the size of the markers if *prop="colors"* is used.
            Any further parameters are passed onto the `.Line2D` instance.
            This may be useful to e.g. specify a different *markeredgecolor* or
            *alpha* for the legend handles.

        Returns
        -------
        tuple (handles, labels)
            with *handles* being a list of `.Line2D`  objects
            and *labels* a matching list of strings.
        

## PolyCollection.__init__ {doc}

        *verts* is a sequence of ( *verts0*, *verts1*, ...) where
        *verts_i* is a sequence of *xy* tuples of vertices, or an
        equivalent :mod:`numpy` array of shape (*nv*, 2).

        *sizes* is *None* (default) or a sequence of floats that
        scale the corresponding *verts_i*.  The scaling is applied
        before the Artist master transform; if the latter is an identity
        transform, then the overall scaling is such that if
        *verts_i* specify a unit square, then *sizes_i* is the area
        of that square in points^2.
        If len(*sizes*) < *nv*, the additional values will be
        taken cyclically from the array.

        *closed*, when *True*, will explicitly close the polygon.

        %(Collection)s
        

## PolyCollection.set_verts {doc}
This allows one to delay initialization of the vertices.

## PolyCollection.set_verts#if:isinstance(verts, np.ma.MaskedArray)/assign:verts/arg:float {post}
This is much faster than having Path do it one at a time.

## PolyCollection.set_verts_and_codes {doc}
This allows one to initialize vertices with path codes.

## BrokenBarHCollection {doc}

    A collection of horizontal bars spanning *yrange* with a sequence of
    *xranges*.
    

## BrokenBarHCollection.__init__ {doc}

        *xranges*
            sequence of (*xmin*, *xwidth*)

        *yrange*
            *ymin*, *ywidth*

        %(Collection)s
        

## BrokenBarHCollection.span_where {doc}

        Create a BrokenBarHCollection to plot horizontal bars from
        over the regions in *x* where *where* is True.  The bars range
        on the y-axis from *ymin* to *ymax*

        A :class:`BrokenBarHCollection` is returned.  *kwargs* are
        passed on to the collection.
        

## RegularPolyCollection {doc}
Draw a collection of regular polygons with *numsides*.

## RegularPolyCollection.__init__ {doc}

        *numsides*
            the number of sides of the polygon

        *rotation*
            the rotation of the polygon in radians

        *sizes*
            gives the area of the circle circumscribing the
            regular polygon in points^2

        %(Collection)s

        Example: see :doc:`/gallery/event_handling/lasso_demo` for a
        complete example::

            offsets = np.random.rand(20,2)
            facecolors = [cm.jet(x) for x in np.random.rand(20)]
            black = (0,0,0,1)

            collection = RegularPolyCollection(
                numsides=5, # a pentagon
                rotation=0, sizes=(50,),
                facecolors=facecolors,
                edgecolors=(black,),
                linewidths=(1,),
                offsets=offsets,
                transOffset=ax.transData,
                )
        

## StarPolygonCollection {doc}
Draw a collection of regular stars with *numsides* points.

## AsteriskPolygonCollection {doc}
Draw a collection of regular asterisks with *numsides* points.

## LineCollection {doc}

    All parameters must be sequences or scalars; if scalars, they will
    be converted to sequences.  The property of the ith line
    segment is::

       prop[i % len(props)]

    i.e., the properties cycle if the ``len`` of props is less than the
    number of segments.
    

## LineCollection.__init__ {lead}
Can be None.

## LineCollection.__init__ {doc}

        Parameters
        ----------
        segments
            A sequence of (*line0*, *line1*, *line2*), where::

                linen = (x0, y0), (x1, y1), ... (xm, ym)

            or the equivalent numpy array with two columns. Each line
            can be a different length.

        colors : sequence, optional
            A sequence of RGBA tuples (e.g., arbitrary color
            strings, etc, not allowed).

        antialiaseds : sequence, optional
            A sequence of ones or zeros.

        linestyles : string, tuple, optional
            Either one of [ 'solid' | 'dashed' | 'dashdot' | 'dotted' ], or
            a dash tuple. The dash tuple is::

                (offset, onoffseq)

            where ``onoffseq`` is an even length tuple of on and off ink
            in points.

        norm : Normalize, optional
            `~.colors.Normalize` instance.

        cmap : string or Colormap, optional
            Colormap name or `~.colors.Colormap` instance.

        pickradius : float, optional
            The tolerance in points for mouse clicks picking a line.
            Default is 5 pt.

        zorder : int, optional
           zorder of the LineCollection. Default is 2.

        facecolors : optional
           The facecolors of the LineCollection. Default is 'none'.
           Setting to a value other than 'none' will lead to a filled
           polygon being drawn between points on each line.

        Notes
        -----
        If *linewidths*, *colors*, or *antialiaseds* is None, they
        default to their rcParams setting, in sequence form.

        If *offsets* and *transOffset* are not None, then
        *offsets* are transformed by *transOffset* and applied after
        the segments have been transformed to display coordinates.

        If *offsets* is not None but *transOffset* is None, then the
        *offsets* are added to the segments before any transformation.
        In this case, a single offset can be specified as::

            offsets=(xo,yo)

        and this value will be added cumulatively to each successive
        segment, so as to produce a set of successively offset curves.

        The use of :class:`~matplotlib.cm.ScalarMappable` is optional.
        If the :class:`~matplotlib.cm.ScalarMappable` array
        :attr:`~matplotlib.cm.ScalarMappable._A` is not None (i.e., a call to
        :meth:`~matplotlib.cm.ScalarMappable.set_array` has been made), at
        draw time a call to scalar mappable will be made to set the colors.
        

## LineCollection.set_verts {trail}
for compatibility with PolyCollection

## LineCollection.get_segments {doc}

        Returns
        -------
        segments : list
            List of segments in the LineCollection. Each list item contains an
            array of vertices.
        

## LineCollection.set_color {doc}

        Set the color(s) of the LineCollection.

        Parameters
        ----------
        c : color or list of colors
            Matplotlib color argument (all patches have same color), or a
            sequence or rgba tuples; if it is a sequence the patches will
            cycle through the sequence.
        

## LineCollection.get_colors {trail}
for compatibility with old versions

## EventCollection {doc}

    A collection of discrete events.

    The events are given by a 1-dimensional array, usually the position of
    something along an axis, such as time or length.  They do not have an
    amplitude and are displayed as vertical or horizontal parallel bars.
    

## EventCollection.__init__#param:positions {trail}
Cannot be None.

## EventCollection.__init__ {doc}

        Parameters
        ----------
        positions : 1D array-like object
            Each value is an event.

        orientation : {None, 'horizontal', 'vertical'}, optional
            The orientation of the **collection** (the event bars are along
            the orthogonal direction). Defaults to 'horizontal' if not
            specified or None.

        lineoffset : scalar, optional, default: 0
            The offset of the center of the markers from the origin, in the
            direction orthogonal to *orientation*.

        linelength : scalar, optional, default: 1
            The total height of the marker (i.e. the marker stretches from
            ``lineoffset - linelength/2`` to ``lineoffset + linelength/2``).

        linewidth : scalar or None, optional, default: None
            If it is None, defaults to its rcParams setting, in sequence form.

        color : color, sequence of colors or None, optional, default: None
            If it is None, defaults to its rcParams setting, in sequence form.

        linestyle : str or tuple, optional, default: 'solid'
            Valid strings are ['solid', 'dashed', 'dashdot', 'dotted',
            '-', '--', '-.', ':']. Dash tuples should be of the form::

                (offset, onoffseq),

            where *onoffseq* is an even length tuple of on and off ink
            in points.

        antialiased : {None, 1, 2}, optional
            If it is None, defaults to its rcParams setting, in sequence form.

        **kwargs : optional
            Other keyword arguments are line collection properties.  See
            :class:`~matplotlib.collections.LineCollection` for a list of
            the valid properties.

        Examples
        --------

        .. plot:: gallery/lines_bars_and_markers/eventcollection_demo.py
        

## EventCollection.get_positions {doc}

        return an array containing the floating-point values of the positions
        

## EventCollection.set_positions {doc}

        set the positions of the events to the specified value
        

## EventCollection.add_positions {doc}

        add one or more events at the specified positions
        

## EventCollection.is_horizontal {doc}

        True if the eventcollection is horizontal, False if vertical
        

## EventCollection.get_orientation {doc}

        get the orientation of the event line, may be:
        [ 'horizontal' | 'vertical' ]
        

## EventCollection.switch_orientation {doc}

        switch the orientation of the event line, either from vertical to
        horizontal or vice versus
        

## EventCollection.set_orientation {doc}

        set the orientation of the event line
        [ 'horizontal' | 'vertical' | None ]
        defaults to 'horizontal' if not specified or None
        

## EventCollection.get_linelength {doc}

        get the length of the lines used to mark each event
        

## EventCollection.set_linelength {doc}

        set the length of the lines used to mark each event
        

## EventCollection.get_lineoffset {doc}

        get the offset of the lines used to mark each event
        

## EventCollection.set_lineoffset {doc}

        set the offset of the lines used to mark each event
        

## EventCollection.get_linewidth {doc}
Get the width of the lines used to mark each event.

## EventCollection.get_color {doc}

        get the color of the lines used to mark each event
        

## CircleCollection {doc}
A collection of circles, drawn using splines.

## CircleCollection.__init__ {doc}

        *sizes*
            Gives the area of the circle in points^2

        %(Collection)s
        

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
            'height' refer to the dimensions of the axes, while 'x'
            and 'y' refer to the *offsets* data units. 'xy' differs
            from all others in that the angle as plotted varies with
            the aspect ratio, and equals the specified angle only when
            the aspect ratio is unity.  Hence it behaves the same as
            the :class:`~matplotlib.patches.Ellipse` with
            ``axes.transData`` as its transform.

        Other Parameters
        ----------------
        **kwargs
            Additional kwargs inherited from the base :class:`Collection`.

        %(Collection)s
        

## EllipseCollection._set_transforms {doc}
Calculate transforms immediately before drawing.

## PatchCollection {doc}

    A generic collection of patches.

    This makes it easier to assign a color map to a heterogeneous
    collection of patches.

    This also may improve plotting speed, since PatchCollection will
    draw faster than a large number of patches.
    

## PatchCollection.__init__ {doc}

        *patches*
            a sequence of Patch objects.  This list may include
            a heterogeneous assortment of different patch types.

        *match_original*
            If True, use the colors and linewidths of the original
            patches.  If False, new colors may be assigned by
            providing the standard collection arguments, facecolor,
            edgecolor, linewidths, norm or cmap.

        If any of *edgecolors*, *facecolors*, *linewidths*,
        *antialiaseds* are None, they default to their
        :data:`matplotlib.rcParams` patch setting, in sequence form.

        The use of :class:`~matplotlib.cm.ScalarMappable` is optional.
        If the :class:`~matplotlib.cm.ScalarMappable` matrix _A is not
        None (i.e., a call to set_array has been made), at draw time a
        call to scalar mappable will be made to set the face colors.
        

## TriMesh {doc}

    Class for the efficient drawing of a triangular mesh using Gouraud shading.

    A triangular mesh is a `~matplotlib.tri.Triangulation` object.
    

## TriMesh.__init__#assign:xy {lead}
Unfortunately this requires a copy, unless Triangulation
was rewritten.

## TriMesh.convert_mesh_to_paths {doc}

        Converts a given mesh into a sequence of `~.Path` objects.

        This function is primarily of use to implementers of backends that do
        not directly support meshes.
        

## TriMesh.draw#assign:tri {lead}
Get a list of triangles and the color at each vertex.

## QuadMesh {doc}

    Class for the efficient drawing of a quadrilateral mesh.

    A quadrilateral mesh consists of a grid of vertices. The
    dimensions of this array are (*meshWidth* + 1, *meshHeight* +
    1). Each vertex in the mesh has a different set of "mesh
    coordinates" representing its position in the topology of the
    mesh. For any values (*m*, *n*) such that 0 <= *m* <= *meshWidth*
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
    coordinates of the lower left vertex, in the case of the
    colors).

    For example, the first entry in *coordinates* is the
    coordinates of the vertex at mesh coordinates (0, 0), then the one
    at (0, 1), then at (0, 2) .. (0, meshWidth), (1, 0), (1, 1), and
    so on.

    *shading* may be 'flat', or 'gouraud'
    

## QuadMesh._coordinates {lead}
By converting to floats now, we can avoid that on every draw.

## QuadMesh.convert_mesh_to_paths {doc}

        Converts a given mesh into a sequence of `~.Path` objects.

        This function is primarily of use to implementers of backends that do
        not directly support quadmeshes.
        

## QuadMesh.convert_mesh_to_triangles {doc}

        Converts a given mesh into a sequence of triangles, each point
        with its own color.  This is useful for experiments using
        `draw_gouraud_triangle`.
        
