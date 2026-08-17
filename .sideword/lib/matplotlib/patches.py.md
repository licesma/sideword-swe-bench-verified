---
style: numpy
---

## <module> {doc}

Patches are `.Artist`\s with a face color and an edge color.


## Patch {doc}

    A patch is a 2D artist with a face color and an edge color.

    If any of *edgecolor*, *facecolor*, *linewidth*, or *antialiased*
    are *None*, they default to their rc params setting.
    

## Patch._edge_default {lead}
Whether to draw an edge by default.  Set on a
subclass-by-subclass basis.

## Patch.__init__ {doc}

        The following kwarg properties are supported

        %(Patch:kwdoc)s
        

## Patch._fill {trail}
needed for set_facecolor call

## Patch._unscaled_dash_pattern#item:0 {trail}
offset, dash

## Patch._dash_pattern#item:0 {trail}
offset, dash (scaled by linewidth)

## Patch.get_verts {doc}

        Return a copy of the vertices used in this patch.

        If the patch contains Bézier curves, the curves will be interpolated by
        line segments.  To access the curves as curves, use `get_path`.
        

## Patch.contains {doc}

        Test whether the mouse event occurred in the patch.

        Returns
        -------
        (bool, empty dict)
        

## Patch.contains#if:codes is not None/assign:idxs,~1 {lead}
if the current path is concatenated by multiple sub paths.
get the indexes of the starting code(MOVETO) of all sub paths

## Patch.contains#if:codes is not None/assign:idxs~2 {lead}
Don't split before the first MOVETO.

## Patch.contains_points {doc}

        Return whether the given points are inside the patch.

        Parameters
        ----------
        points : (N, 2) array
            The points to check, in target coordinates of
            ``self.get_transform()``. These are display coordinates for patches
            that are added to a figure or axes. Columns contain x and y values.
        radius : float, optional
            Additional margin on the patch in target coordinates of
            ``self.get_transform()``. See `.Path.contains_point` for further
            details.

        Returns
        -------
        length-N bool array

        Notes
        -----
        The proper use of this method depends on the transform of the patch.
        See the notes on `.Patch.contains_point`.
        

## Patch.update_from#call:super().update_from {lead}
docstring inherited.

## Patch._edgecolor {lead}
For some properties we don't need or don't want to go through the
getters/setters, so we just copy them directly.

## Patch.update_from#call:self.set_linewidth/arg:other._linewidth {trail}
also sets scaled dashes

## Patch._transformSet {lead}
If the transform of other needs further initialization, then it will
be the case for this artist too.

## Patch.get_extents {doc}

        Return the `Patch`'s axis-aligned extents as a `~.transforms.Bbox`.
        

## Patch.get_transform {doc}
Return the `~.transforms.Transform` applied to the `Patch`.

## Patch.get_data_transform {doc}

        Return the `~.transforms.Transform` mapping data coordinates to
        physical coordinates.
        

## Patch.get_patch_transform {doc}

        Return the `~.transforms.Transform` instance mapping patch coordinates
        to data coordinates.

        For example, one may define a patch of a circle which represents a
        radius of 5 by providing coordinates for a unit circle, and a
        transform which scales the coordinates (the patch coordinate) by 5.
        

## Patch.get_antialiased {doc}
Return whether antialiasing is used for drawing.

## Patch.get_edgecolor {doc}
Return the edge color.

## Patch.get_facecolor {doc}
Return the face color.

## Patch.get_linewidth {doc}
Return the line width in points.

## Patch.get_linestyle {doc}
Return the linestyle.

## Patch.set_antialiased {doc}

        Set whether to use antialiased rendering.

        Parameters
        ----------
        aa : bool or None
        

## Patch.set_edgecolor {doc}

        Set the patch edge color.

        Parameters
        ----------
        color : color or None
        

## Patch.set_facecolor {doc}

        Set the patch face color.

        Parameters
        ----------
        color : color or None
        

## Patch.set_color {doc}

        Set both the edgecolor and the facecolor.

        Parameters
        ----------
        c : color

        See Also
        --------
        Patch.set_facecolor, Patch.set_edgecolor
            For setting the edge or face color individually.
        

## Patch.set_alpha#call:super().set_alpha {lead}
docstring inherited

## Patch.set_alpha#call:self._set_edgecolor/arg:self._original_edgecolor {post}
stale is already True

## Patch.set_linewidth {doc}

        Set the patch linewidth in points.

        Parameters
        ----------
        w : float or None
        

## Patch.set_linestyle {doc}

        Set the patch linestyle.

        ==========================================  =================
        linestyle                                   description
        ==========================================  =================
        ``'-'`` or ``'solid'``                      solid line
        ``'--'`` or  ``'dashed'``                   dashed line
        ``'-.'`` or  ``'dashdot'``                  dash-dotted line
        ``':'`` or ``'dotted'``                     dotted line
        ``'none'``, ``'None'``, ``' '``, or ``''``  draw nothing
        ==========================================  =================

        Alternatively a dash tuple of the following form can be provided::

            (offset, onoffseq)

        where ``onoffseq`` is an even length tuple of on and off ink in points.

        Parameters
        ----------
        ls : {'-', '--', '-.', ':', '', (offset, on-off-seq), ...}
            The line style.
        

## Patch.set_fill {doc}

        Set whether to fill the patch.

        Parameters
        ----------
        b : bool
        

## Patch.get_fill {doc}
Return whether the patch is filled.

## Patch.fill {lead}
Make fill a property so as to preserve the long-standing
but somewhat inconsistent behavior in which fill was an
attribute.

## Patch.set_capstyle {doc}

        Set the `.CapStyle`.

        The default capstyle is 'round' for `.FancyArrowPatch` and 'butt' for
        all other patches.

        Parameters
        ----------
        s : `.CapStyle` or %(CapStyle)s
        

## Patch.get_capstyle {doc}
Return the capstyle.

## Patch.set_joinstyle {doc}

        Set the `.JoinStyle`.

        The default joinstyle is 'round' for `.FancyArrowPatch` and 'miter' for
        all other patches.

        Parameters
        ----------
        s : `.JoinStyle` or %(JoinStyle)s
        

## Patch.get_joinstyle {doc}
Return the joinstyle.

## Patch.set_hatch {doc}

        Set the hatching pattern.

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

        Parameters
        ----------
        hatch : {'/', '\\', '|', '-', '+', 'x', 'o', 'O', '.', '*'}
        

## Patch.set_hatch#call:mhatch._validate_hatch_pattern {lead}
Use validate_hatch(list) after deprecation.

## Patch.get_hatch {doc}
Return the hatching pattern.

## Patch._draw_paths_with_artist_properties {doc}

        ``draw()`` helper factored out for sharing with `FancyArrowPatch`.

        Configure *renderer* and the associated graphics context *gc*
        from the artist properties, then repeatedly call
        ``renderer.draw_path(gc, *draw_path_args)`` for each tuple
        *draw_path_args* in *draw_path_args_list*.
        

## Patch.draw#if:not self.get_visible() {lead}
docstring inherited

## Patch.draw#call:self._draw_paths_with_artist_properties/arg:[(tpath, affine, self._facecolor if self._facecolor[3] else None)]/item:(tpath, affine, self._facecolor if self._facecolor[3] else None)/item:self._facecolor if self._facecolor[3] else None {lead}
Work around a bug in the PDF and SVG renderers, which
do not draw the hatches if the facecolor is fully
transparent, but do if it is None.

## Patch.get_path {doc}
Return the path of this patch.

## Patch._convert_xy_units {doc}
Convert x and y units for a tuple (x, y).

## Shadow.__init__ {doc}

        Create a shadow of the given *patch*.

        By default, the shadow will have the same face color as the *patch*,
        but darkened.

        Parameters
        ----------
        patch : `.Patch`
            The patch to create the shadow for.
        ox, oy : float
            The shift of the shadow in data coordinates, scaled by a factor
            of dpi/72.
        **kwargs
            Properties of the shadow patch. Supported keys are:

            %(Patch:kwdoc)s
        

## Shadow.__init__#call:self.update/arg:{'facecolor': color, 'edgecolor': color, 'alpha': 0.5, 'zorder': np.nextafter(self.patch.zorder, -np.inf), **kwargs}/key:zorder {lead}
Place shadow patch directly behind the inherited patch.

## Rectangle {doc}

    A rectangle defined via an anchor point *xy* and its *width* and *height*.

    The rectangle extends from ``xy[0]`` to ``xy[0] + width`` in x-direction
    and from ``xy[1]`` to ``xy[1] + height`` in y-direction. ::

      :                +------------------+
      :                |                  |
      :              height               |
      :                |                  |
      :               (xy)---- width -----+

    One may picture *xy* as the bottom left corner, but which corner *xy* is
    actually depends on the direction of the axis and the sign of *width*
    and *height*; e.g. *xy* would be the bottom right corner if the x-axis
    was inverted or if *width* was negative.
    

## Rectangle.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            The anchor point.
        width : float
            Rectangle width.
        height : float
            Rectangle height.
        angle : float, default: 0
            Rotation in degrees anti-clockwise about the rotation point.
        rotation_point : {'xy', 'center', (number, number)}, default: 'xy'
            If ``'xy'``, rotate around the anchor point. If ``'center'`` rotate
            around the center. If 2-tuple of number, rotate around this
            coordinate.

        Other Parameters
        ----------------
        **kwargs : `.Patch` properties
            %(Patch:kwdoc)s
        

## Rectangle._aspect_ratio_correction {lead}
Required for RectangleSelector with axes aspect ratio != 1
The patch is defined in data coordinates and when changing the
selector with square modifier and not in data coordinates, we need
to correct for the aspect ratio difference between the data and
display coordinate systems. Its value is typically provide by
Axes._get_aspect_ratio()

## Rectangle.__init__#call:self._convert_units {trail}
Validate the inputs.

## Rectangle.get_path {doc}
Return the vertices of the rectangle.

## Rectangle._convert_units {doc}
Convert bounds of the rectangle.

## Rectangle.get_patch_transform#assign:bbox {lead}
Note: This cannot be called until after this has been added to
an Axes, otherwise unit conversion will fail. This makes it very
important to call the accessor method and not directly access the
transformation member variable.

## Rectangle.rotation_point~1 {doc}
The rotation point of the patch.

## Rectangle.get_x {doc}
Return the left coordinate of the rectangle.

## Rectangle.get_y {doc}
Return the bottom coordinate of the rectangle.

## Rectangle.get_xy {doc}
Return the left and bottom coords of the rectangle as a tuple.

## Rectangle.get_corners {doc}

        Return the corners of the rectangle, moving anti-clockwise from
        (x0, y0).
        

## Rectangle.get_center {doc}
Return the centre of the rectangle.

## Rectangle.get_width {doc}
Return the width of the rectangle.

## Rectangle.get_height {doc}
Return the height of the rectangle.

## Rectangle.get_angle {doc}
Get the rotation angle in degrees.

## Rectangle.set_x {doc}
Set the left coordinate of the rectangle.

## Rectangle.set_y {doc}
Set the bottom coordinate of the rectangle.

## Rectangle.set_angle {doc}

        Set the rotation angle in degrees.

        The rotation is performed anti-clockwise around *xy*.
        

## Rectangle.set_xy {doc}

        Set the left and bottom coordinates of the rectangle.

        Parameters
        ----------
        xy : (float, float)
        

## Rectangle.set_width {doc}
Set the width of the rectangle.

## Rectangle.set_height {doc}
Set the height of the rectangle.

## Rectangle.set_bounds {doc}

        Set the bounds of the rectangle as *left*, *bottom*, *width*, *height*.

        The values may be passed as separate parameters or as a tuple::

            set_bounds(left, bottom, width, height)
            set_bounds((left, bottom, width, height))

        .. ACCEPTS: (left, bottom, width, height)
        

## Rectangle.get_bbox {doc}
Return the `.Bbox`.

## RegularPolygon {doc}
A regular polygon patch.

## RegularPolygon.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            The center position.

        numVertices : int
            The number of vertices.

        radius : float
            The distance from the center to each of the vertices.

        orientation : float
            The polygon rotation angle (in radians).

        **kwargs
            `Patch` properties:

            %(Patch:kwdoc)s
        

## PathPatch {doc}
A general polycurve path patch.

## PathPatch.__init__ {doc}

        *path* is a `.Path` object.

        Valid keyword arguments are:

        %(Patch:kwdoc)s
        

## StepPatch {doc}

    A path patch describing a stepwise constant function.

    By default, the path is not closed and starts and stops at
    baseline value.
    

## StepPatch.__init__ {doc}

        Parameters
        ----------
        values : array-like
            The step heights.

        edges : array-like
            The edge positions, with ``len(edges) == len(vals) + 1``,
            between which the curve takes on vals values.

        orientation : {'vertical', 'horizontal'}, default: 'vertical'
            The direction of the steps. Vertical means that *values* are
            along the y-axis, and edges are along the x-axis.

        baseline : float, array-like or None, default: 0
            The bottom value of the bounding edges or when
            ``fill=True``, position of lower edge. If *fill* is
            True or an array is passed to *baseline*, a closed
            path is drawn.

        Other valid keyword arguments are:

        %(Patch:kwdoc)s
        

## StepPatch._update_path#assign:verts, codes {lead}
Initializing with empty arrays allows supporting empty stairs.

## StepPatch._update_path#for:idx0, idx1 in cbook.contiguous_regions(~_nan_mask)/if:self._baseline is None/elif:self._baseline.ndim == 0 {trail}
single baseline value

## StepPatch._update_path#for:idx0, idx1 in cbook.contiguous_regions(~_nan_mask)/if:self._baseline is None/elif:self._baseline.ndim == 1 {trail}
baseline array

## StepPatch._update_path#for:idx0, idx1 in cbook.contiguous_regions(~_nan_mask)/if:self._baseline is None/else {trail}
no baseline

## StepPatch.get_data {doc}
Get `.StepPatch` values, edges and baseline as namedtuple.

## StepPatch.set_data {doc}

        Set `.StepPatch` values, edges and baseline.

        Parameters
        ----------
        values : 1D array-like or None
            Will not update values, if passing None
        edges : 1D array-like, optional
        baseline : float, 1D array-like or None
        

## Polygon {doc}
A general polygon patch.

## Polygon.__init__ {doc}

        Parameters
        ----------
        xy : (N, 2) array

        closed : bool, default: True
            Whether the polygon is closed (i.e., has identical start and end
            points).

        **kwargs
            %(Patch:kwdoc)s
        

## Polygon.get_path {doc}
Get the `.Path` of the polygon.

## Polygon.get_closed {doc}
Return whether the polygon is closed.

## Polygon.set_closed {doc}

        Set whether the polygon is closed.

        Parameters
        ----------
        closed : bool
           True if the polygon is closed
        

## Polygon.get_xy {doc}

        Get the vertices of the path.

        Returns
        -------
        (N, 2) array
            The coordinates of the vertices.
        

## Polygon.set_xy {doc}

        Set the vertices of the polygon.

        Parameters
        ----------
        xy : (N, 2) array-like
            The coordinates of the vertices.

        Notes
        -----
        Unlike `.Path`, we do not ignore the last input vertex. If the
        polygon is meant to be closed, and the last point of the polygon is not
        equal to the first, we assume that the user has not explicitly passed a
        ``CLOSEPOLY`` vertex, and add it ourselves.
        

## Polygon.set_xy#if:self._closed/if:nverts == 1 or nverts > 1 and (xy[0] != xy[-1]).any() {lead}
if the first and last vertex are the "same", then we assume that
the user explicitly passed the CLOSEPOLY vertex. Otherwise, we
have to append one since the last vertex will be "ignored" by
Path

## Polygon.set_xy#if:self._closed/else/if:nverts > 2 and (xy[0] == xy[-1]).all() {lead}
if we aren't closed, and the last vertex matches the first, then
we assume we have an unnecessary CLOSEPOLY vertex and remove it

## Wedge {doc}
Wedge shaped patch.

## Wedge.__init__ {doc}

        A wedge centered at *x*, *y* center with radius *r* that
        sweeps *theta1* to *theta2* (in degrees).  If *width* is given,
        then a partial wedge is drawn from inner radius *r* - *width*
        to outer radius *r*.

        Valid keyword arguments are:

        %(Patch:kwdoc)s
        

## Wedge._recompute_path#if:abs((self.theta2 - self.theta1) - 360) <= 1e-12 {lead}
Inner and outer rings are connected unless the annulus is complete

## Wedge._recompute_path#assign:arc {lead}
Form the outer ring

## Wedge._recompute_path#if:self.width is not None/assign:v1 {lead}
Partial annulus needs to draw the outer ring
followed by a reversed and scaled inner ring

## Wedge._recompute_path#if:self.width is not None/else/assign:v {lead}
Wedge doesn't need an inner ring

## Wedge._path {lead}
Shift and scale the wedge to the final location.

## Arrow {lead}
COVERAGE NOTE: Not used internally or from examples

## Arrow {doc}
An arrow patch.

## Arrow.__init__ {doc}

        Draws an arrow from (*x*, *y*) to (*x* + *dx*, *y* + *dy*).
        The width of the arrow is scaled by *width*.

        Parameters
        ----------
        x : float
            x coordinate of the arrow tail.
        y : float
            y coordinate of the arrow tail.
        dx : float
            Arrow length in the x direction.
        dy : float
            Arrow length in the y direction.
        width : float, default: 1
            Scale factor for the width of the arrow. With a default value of 1,
            the tail width is 0.2 and head width is 0.6.
        **kwargs
            Keyword arguments control the `Patch` properties:

            %(Patch:kwdoc)s

        See Also
        --------
        FancyArrow
            Patch that allows independent control of the head and tail
            properties.
        

## FancyArrow {doc}

    Like Arrow, but lets you set head width and head height independently.
    

## FancyArrow.__init__ {doc}

        Parameters
        ----------
        x, y : float
            The x and y coordinates of the arrow base.

        dx, dy : float
            The length of the arrow along x and y direction.

        width : float, default: 0.001
            Width of full arrow tail.

        length_includes_head : bool, default: False
            True if head is to be counted in calculating the length.

        head_width : float or None, default: 3*width
            Total width of the full arrow head.

        head_length : float or None, default: 1.5*head_width
            Length of arrow head.

        shape : {'full', 'left', 'right'}, default: 'full'
            Draw the left-half, right-half, or full arrow.

        overhang : float, default: 0
            Fraction that the arrow is swept back (0 overhang means
            triangular shape). Can be negative or greater than one.

        head_starts_at_zero : bool, default: False
            If True, the head starts being drawn at coordinate 0
            instead of ending at coordinate 0.

        **kwargs
            `.Patch` properties:

            %(Patch:kwdoc)s
        

## FancyArrow.set_data {doc}

        Set `.FancyArrow` x, y, dx, dy, width, head_with, and head_length.
        Values left as None will not be updated.

        Parameters
        ----------
        x, y : float or None, default: None
            The x and y coordinates of the arrow base.

        dx, dy : float or None, default: None
            The length of the arrow along x and y direction.

        width : float or None, default: None
            Width of full arrow tail.

        head_width : float or None, default: None
            Total width of the full arrow head.

        head_length : float or None, default: None
            Length of arrow head.
        

## FancyArrow.verts#arg:[0, 2]/item:0 {trail}
display nothing if empty

## FancyArrow._make_verts#if:not length/else/assign:hw, hl {lead}
start by drawing horizontal arrow, point at (0, 0)

## FancyArrow._make_verts#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[0.0, 0.0]/item:0.0~1 {trail}
tip

## FancyArrow._make_verts#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-hl, -hw / 2]/item:-hl {trail}
leftmost

## FancyArrow._make_verts#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-hl * (1 - hs), -lw / 2]/item:-hl * (1 - hs) {trail}
meets stem

## FancyArrow._make_verts#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-length, -lw / 2]/item:-length {trail}
bottom left

## FancyArrow._make_verts#if:not length/else/if:not self._length_includes_head {lead}
if we're not including the head, shift up by head length

## FancyArrow._make_verts#if:not length/else/if:self._head_starts_at_zero {lead}
if the head starts at 0, shift up by another head length

## FancyArrow._make_verts#if:not length/else/if:self._shape == 'left' {lead}
figure out the shape, and complete accordingly

## FancyArrow._make_verts#if:not length/else/if:self._shape == 'left'/else/if:self._shape == 'right'/elif:self._shape == 'full'/assign:coords {lead}
The half-arrows contain the midpoint of the stem,
which we can omit from the full arrow. Including it
twice caused a problem with xpdf.

## FancyArrow._make_verts#if:not length/else/if:distance != 0/else/assign:cx, sx {lead}
Account for division by zero

## CirclePolygon {doc}
A polygon-approximation of a circle patch.

## CirclePolygon.__init__#param:resolution {trail}
the number of vertices

## CirclePolygon.__init__ {doc}

        Create a circle at *xy* = (*x*, *y*) with given *radius*.

        This circle is approximated by a regular polygon with *resolution*
        sides.  For a smoother circle drawn with splines, see `Circle`.

        Valid keyword arguments are:

        %(Patch:kwdoc)s
        

## Ellipse {doc}
A scale-free ellipse.

## Ellipse.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            xy coordinates of ellipse centre.
        width : float
            Total length (diameter) of horizontal axis.
        height : float
            Total length (diameter) of vertical axis.
        angle : float, default: 0
            Rotation in degrees anti-clockwise.

        Notes
        -----
        Valid keyword arguments are:

        %(Patch:kwdoc)s
        

## Ellipse._aspect_ratio_correction {lead}
Required for EllipseSelector with axes aspect ratio != 1
The patch is defined in data coordinates and when changing the
selector with square modifier and not in data coordinates, we need
to correct for the aspect ratio difference between the data and
display coordinate systems.

## Ellipse._patch_transform {lead}
Note: This cannot be calculated until this is added to an Axes

## Ellipse._recompute_transform {doc}

        Notes
        -----
        This cannot be called until after this has been added to an Axes,
        otherwise unit conversion will fail. This makes it very important to
        call the accessor method and not directly access the transformation
        member variable.
        

## Ellipse.get_path {doc}
Return the path of the ellipse.

## Ellipse.set_center {doc}

        Set the center of the ellipse.

        Parameters
        ----------
        xy : (float, float)
        

## Ellipse.get_center {doc}
Return the center of the ellipse.

## Ellipse.set_width {doc}

        Set the width of the ellipse.

        Parameters
        ----------
        width : float
        

## Ellipse.get_width {doc}

        Return the width of the ellipse.
        

## Ellipse.set_height {doc}

        Set the height of the ellipse.

        Parameters
        ----------
        height : float
        

## Ellipse.get_height {doc}
Return the height of the ellipse.

## Ellipse.set_angle {doc}

        Set the angle of the ellipse.

        Parameters
        ----------
        angle : float
        

## Ellipse.get_angle {doc}
Return the angle of the ellipse.

## Ellipse.get_corners {doc}

        Return the corners of the ellipse bounding box.

        The bounding box orientation is moving anti-clockwise from the
        lower left corner defined before rotation.
        

## Annulus {doc}

    An elliptical annulus.
    

## Annulus.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            xy coordinates of annulus centre.
        r : float or (float, float)
            The radius, or semi-axes:

            - If float: radius of the outer circle.
            - If two floats: semi-major and -minor axes of outer ellipse.
        width : float
            Width (thickness) of the annular ring. The width is measured inward
            from the outer ellipse so that for the inner ellipse the semi-axes
            are given by ``r - width``. *width* must be less than or equal to
            the semi-minor axis.
        angle : float, default: 0
            Rotation angle in degrees (anti-clockwise from the positive
            x-axis). Ignored for circular annuli (i.e., if *r* is a scalar).
        **kwargs
            Keyword arguments control the `Patch` properties:

            %(Patch:kwdoc)s
        

## Annulus.set_center {doc}

        Set the center of the annulus.

        Parameters
        ----------
        xy : (float, float)
        

## Annulus.get_center {doc}
Return the center of the annulus.

## Annulus.set_width {doc}

        Set the width (thickness) of the annulus ring.

        The width is measured inwards from the outer ellipse.

        Parameters
        ----------
        width : float
        

## Annulus.get_width {doc}
Return the width (thickness) of the annulus ring.

## Annulus.set_angle {doc}

        Set the tilt angle of the annulus.

        Parameters
        ----------
        angle : float
        

## Annulus.get_angle {doc}
Return the angle of the annulus.

## Annulus.set_semimajor {doc}

        Set the semi-major axis *a* of the annulus.

        Parameters
        ----------
        a : float
        

## Annulus.set_semiminor {doc}

        Set the semi-minor axis *b* of the annulus.

        Parameters
        ----------
        b : float
        

## Annulus.set_radii {doc}

        Set the semi-major (*a*) and semi-minor radii (*b*) of the annulus.

        Parameters
        ----------
        r : float or (float, float)
            The radius, or semi-axes:

            - If float: radius of the outer circle.
            - If two floats: semi-major and -minor axes of outer ellipse.
        

## Annulus.get_radii {doc}
Return the semi-major and semi-minor radii of the annulus.

## Annulus._recompute_path#assign:arc {lead}
circular arc

## Annulus._recompute_path#assign:a, b, w {lead}
annulus needs to draw an outer ring
followed by a reversed and scaled inner ring

## Circle {doc}

    A circle patch.
    

## Circle.__init__ {doc}

        Create a true circle at center *xy* = (*x*, *y*) with given *radius*.

        Unlike `CirclePolygon` which is a polygonal approximation, this uses
        Bezier splines and is much closer to a scale-free circle.

        Valid keyword arguments are:

        %(Patch:kwdoc)s
        

## Circle.set_radius {doc}

        Set the radius of the circle.

        Parameters
        ----------
        radius : float
        

## Circle.get_radius {doc}
Return the radius of the circle.

## Arc {doc}

    An elliptical arc, i.e. a segment of an ellipse.

    Due to internal optimizations, the arc cannot be filled.
    

## Arc.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            The center of the ellipse.

        width : float
            The length of the horizontal axis.

        height : float
            The length of the vertical axis.

        angle : float
            Rotation of the ellipse in degrees (counterclockwise).

        theta1, theta2 : float, default: 0, 360
            Starting and ending angles of the arc in degrees. These values
            are relative to *angle*, e.g. if *angle* = 45 and *theta1* = 90
            the absolute starting angle is 135.
            Default *theta1* = 0, *theta2* = 360, i.e. a complete ellipse.
            The arc is drawn in the counterclockwise direction.
            Angles greater than or equal to 360, or smaller than 0, are
            represented by an equivalent angle in the range [0, 360), by
            taking the input value mod 360.

        Other Parameters
        ----------------
        **kwargs : `.Patch` properties
            Most `.Patch` properties are supported as keyword arguments,
            except *fill* and *facecolor* because filling is not supported.

        %(Patch:kwdoc)s
        

## Arc.draw {doc}

        Draw the arc to the given *renderer*.

        Notes
        -----
        Ellipses are normally drawn using an approximation that uses
        eight cubic Bezier splines.  The error of this approximation
        is 1.89818e-6, according to this unverified source:

          Lancaster, Don.  *Approximating a Circle or an Ellipse Using
          Four Bezier Cubic Splines.*

          https://www.tinaja.com/glib/ellipse4.pdf

        There is a use case where very large ellipses must be drawn
        with very high accuracy, and it is too expensive to render the
        entire ellipse with enough segments (either splines or line
        segments).  Therefore, in the case where either radius of the
        ellipse is large enough that the error of the spline
        approximation will be visible (greater than one pixel offset
        from the ideal), a different technique is used.

        In that case, only the visible parts of the ellipse are drawn,
        with each visible arc using a fixed number of spline segments
        (8).  The algorithm proceeds as follows:

        1. The points where the ellipse intersects the axes (or figure)
           bounding box are located.  (This is done by performing an inverse
           transformation on the bbox such that it is relative to the unit
           circle -- this makes the intersection calculation much easier than
           doing rotated ellipse intersection directly.)

           This uses the "line intersecting a circle" algorithm from:

               Vince, John.  *Geometry for Computer Graphics: Formulae,
               Examples & Proofs.*  London: Springer-Verlag, 2005.

        2. The angles of each of the intersection points are calculated.

        3. Proceeding counterclockwise starting in the positive
           x-direction, each of the visible arc-segments between the
           pairs of vertices are drawn using the Bezier arc
           approximation technique implemented in `.Path.arc`.
        

## Arc.draw#assign:data_to_screen_trans {lead}
Get width and height in pixels we need to use
`self.get_data_transform` rather than `self.get_transform`
because we want the transform from dataspace to the
screen space to estimate how big the arc will be in physical
units when rendered (the transform that we get via
`self.get_transform()` goes from an idealized unit-radius
space to screen space).

## Arc.draw.line_circle_intersect#if:discrim >= 0.0/assign:sign_dy/arg:1 {trail}
+/-1, never 0.

## Arc.draw#assign:box_path_transform {lead}
Transform the axes (or figure) box_path so that it is relative to
the unit circle in the same way that it is relative to the desired
ellipse.

## Arc.draw#for:p0, p1 in zip(box_path.vertices[:-1], box_path.vertices[1:]) {lead}
For each of the point pairs, there is a line segment

## Arc.draw#for:p0, p1 in zip(box_path.vertices[:-1], box_path.vertices[1:])/assign:theta {lead}
arctan2 return [-pi, pi), the rest of our angles are in
[0, 360], adjust as needed.

## Arc.draw#assign:path_original {lead}
save original path

## Arc.draw#assign:self._path {lead}
restore original path

## Arc._update_path#assign:stretched {lead}
Compute new values and update and set new _path if any value changed

## Arc._theta_stretch.theta_stretch {lead}
If the width and height of ellipse are not equal, take into account
stretching when calculating angles to draw between

## Arc._theta_stretch.theta_stretch#return {lead}
arctan2 has the range [-pi, pi], we expect [0, 2*pi]

## Arc._theta_stretch#if:width != height and not (self.theta1 != self.theta2 and self.theta1 % 360 == self.theta2 % 360)/assign:theta1 {lead~1}
if we need to stretch the angles because we are distorted

## Arc._theta_stretch#if:width != height and not (self.theta1 != self.theta2 and self.theta1 % 360 == self.theta2 % 360)/assign:theta1 {lead~2}
and we are not doing a full circle.

0 and 360 do not exactly round-trip through the angle
stretching (due to both float precision limitations and
the difference between the range of arctan2 [-pi, pi] and
this method [0, 360]) so avoid doing it if we don't have to.

## bbox_artist {doc}

    A debug function to draw a rectangle around the bounding
    box returned by an artist's `.Artist.get_window_extent`
    to test whether the artist is returning the correct bbox.

    *props* is a dict of rectangle props with the additional property
    'pad' that sets the padding around the bbox in points.
    

## bbox_artist#assign:props {trail}
don't want to alter the pad externally

## draw_bbox {doc}

    A debug function to draw a rectangle around the bounding
    box returned by an artist's `.Artist.get_window_extent`
    to test whether the artist is returning the correct bbox.
    

## _Style {doc}

    A base class for the Styles. It is meant to be a container class,
    where actual styles are declared as subclass of it, and it
    provides some helper functions.
    

## _Style.__init_subclass__#call:_docstring.interpd.update {lead}
Automatically perform docstring interpolation on the subclasses:
This allows listing the supported styles via
- %(BoxStyle:table)s
- %(ConnectionStyle:table)s
- %(ArrowStyle:table)s
and additionally adding .. ACCEPTS: blocks via
- %(BoxStyle:table_and_accepts)s
- %(ConnectionStyle:table_and_accepts)s
- %(ArrowStyle:table_and_accepts)s

## _Style.__new__ {doc}
Return the instance of the subclass with the given style name.

## _Style.__new__#assign:_list {lead}
The "class" should have the _style_list attribute, which is a mapping
of style names to style classes.

## _Style.get_styles {doc}
Return a dictionary of available styles.

## _Style.pprint_styles {doc}
Return the available styles as pretty-printed string.

## _Style.pprint_styles#assign:table/item:*[(cls.__name__, f'``{name}``', str(inspect.signature(cls))[1:-1] or 'None') for name, cls in cls._style_list.items()] {lead~1}
Add backquotes, as - and | have special meaning in reST.

## _Style.pprint_styles#assign:table/item:*[(cls.__name__, f'``{name}``', str(inspect.signature(cls))[1:-1] or 'None') for name, cls in cls._style_list.items()] {lead~2}
[1:-1] drops the surrounding parentheses.

## _Style.pprint_styles#assign:col_len {lead}
Convert to rst table.

## _Style.register {doc}
Register a new style.

## _register_style {doc}
Class decorator that stashes a class in a (style) dictionary.

## BoxStyle {doc}

    `BoxStyle` is a container class which defines several
    boxstyle classes, which are used for `FancyBboxPatch`.

    A style object can be created as::

           BoxStyle.Round(pad=0.2)

    or::

           BoxStyle("Round", pad=0.2)

    or::

           BoxStyle("Round, pad=0.2")

    The following boxstyle classes are defined.

    %(BoxStyle:table)s

    An instance of a boxstyle class is a callable object, with the signature ::

       __call__(self, x0, y0, width, height, mutation_size) -> Path

    *x0*, *y0*, *width* and *height* specify the location and size of the box
    to be drawn; *mutation_size* scales the outline properties such as padding.
    

## BoxStyle.Square {doc}
A square box.

## BoxStyle.Square.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            

## BoxStyle.Square.__call__#assign:width, height {lead}
width and height with padding added.

## BoxStyle.Square.__call__#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.Circle {doc}
A circular box.

## BoxStyle.Circle.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            

## BoxStyle.Circle.__call__#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.Ellipse {doc}

        An elliptical box.

        .. versionadded:: 3.7
        

## BoxStyle.Ellipse.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            

## BoxStyle.Ellipse.__call__#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.LArrow {doc}
A box in the shape of a left-pointing arrow.

## BoxStyle.LArrow.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            

## BoxStyle.LArrow.__call__#assign:pad {lead}
padding

## BoxStyle.LArrow.__call__#assign:width, height {lead}
width and height with padding added.

## BoxStyle.LArrow.__call__#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.LArrow.__call__#assign:x0 {trail}
adjust by ~sqrt(2)

## BoxStyle.LArrow.__call__#return/arg:[(x0 + dxx, y0), (x1, y0), (x1, y1), (x0 + dxx, y1), (x0 + dxx, y1 + dxx), (x0 - dx, y0 + dx), (x0 + dxx, y0 - dxx), (x0 + dxx, y0)]/item:(x0 + dxx, y0 - dxx)/item:x0 + dxx {trail}
arrow

## BoxStyle.RArrow {doc}
A box in the shape of a right-pointing arrow.

## BoxStyle.DArrow {doc}
A box in the shape of a two-way arrow.

## BoxStyle.DArrow#decorator:_register_style {post}
Modified from LArrow to add a right arrow to the bbox.

## BoxStyle.DArrow.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            

## BoxStyle.DArrow.__call__#assign:pad {lead}
padding

## BoxStyle.DArrow.__call__#assign:height {lead}
width and height with padding added.
The width is padded by the arrows, so we don't need to pad it.

## BoxStyle.DArrow.__call__#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.DArrow.__call__#assign:x0 {trail}
adjust by ~sqrt(2)

## BoxStyle.DArrow.__call__#return/arg:[ (x0 + dxx, y0), (x1, y0), (x1, y0 - dxx), (x1 + dx + dxx, y0 + dx), (x1, y1 + dxx), (x1, y1), (x0 + dxx, y1), (x0 + dxx, y1 + dxx), (x0 - dx, y0 + dx), (x0 + dxx, y0 - dxx), (x0 + dxx, y0)]/item:(x0 + dxx, y0)~1/item:x0 + dxx {trail}
bot-segment

## BoxStyle.DArrow.__call__#return/arg:[ (x0 + dxx, y0), (x1, y0), (x1, y0 - dxx), (x1 + dx + dxx, y0 + dx), (x1, y1 + dxx), (x1, y1), (x0 + dxx, y1), (x0 + dxx, y1 + dxx), (x0 - dx, y0 + dx), (x0 + dxx, y0 - dxx), (x0 + dxx, y0)]/item:(x1, y1 + dxx)/item:x1 {trail}
right-arrow

## BoxStyle.DArrow.__call__#return/arg:[ (x0 + dxx, y0), (x1, y0), (x1, y0 - dxx), (x1 + dx + dxx, y0 + dx), (x1, y1 + dxx), (x1, y1), (x0 + dxx, y1), (x0 + dxx, y1 + dxx), (x0 - dx, y0 + dx), (x0 + dxx, y0 - dxx), (x0 + dxx, y0)]/item:(x1, y1)/item:x1 {trail}
top-segment

## BoxStyle.DArrow.__call__#return/arg:[ (x0 + dxx, y0), (x1, y0), (x1, y0 - dxx), (x1 + dx + dxx, y0 + dx), (x1, y1 + dxx), (x1, y1), (x0 + dxx, y1), (x0 + dxx, y1 + dxx), (x0 - dx, y0 + dx), (x0 + dxx, y0 - dxx), (x0 + dxx, y0)]/item:(x0 + dxx, y0 - dxx)/item:x0 + dxx {trail}
left-arrow

## BoxStyle.Round {doc}
A box with round corners.

## BoxStyle.Round.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            rounding_size : float, default: *pad*
                Radius of the corners.
            

## BoxStyle.Round.__call__#assign:pad {lead}
padding

## BoxStyle.Round.__call__#if:self.rounding_size {lead}
size of the rounding corner

## BoxStyle.Round.__call__#assign:cp {lead}
Round corners are implemented as quadratic Bezier, e.g.,
[(x0, y0-dr), (x0, y0), (x0+dr, y0)] for lower left corner.

## BoxStyle.Round4 {doc}
A box with rounded edges.

## BoxStyle.Round4.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            rounding_size : float, default: *pad*/2
                Rounding of edges.
            

## BoxStyle.Round4.__call__#assign:pad {lead}
padding

## BoxStyle.Round4.__call__#if:self.rounding_size {lead}
Rounding size; defaults to half of the padding.

## BoxStyle.Sawtooth {doc}
A box with a sawtooth outline.

## BoxStyle.Sawtooth.__init__ {doc}

            Parameters
            ----------
            pad : float, default: 0.3
                The amount of padding around the original box.
            tooth_size : float, default: *pad*/2
                Size of the sawtooth.
            

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:pad {lead}
padding

## BoxStyle.Sawtooth._get_sawtooth_vertices#if:self.tooth_size is None {lead}
size of sawtooth

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:dsx_n {lead}
the sizes of the vertical and horizontal sawtooth are
separately adjusted to fit the given box size.

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:xs/item:*np.linspace(x0 + hsz, x1 - hsz, 2 * dsx_n + 1)/arg:x0 + hsz {trail}
bottom

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:xs/item:*([x1, x1 + hsz, x1, x1 - hsz] * dsy_n)[:2*dsy_n+2] {trail}
right

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:xs/item:*np.linspace(x1 - hsz, x0 + hsz, 2 * dsx_n + 1)/arg:x1 - hsz {trail}
top

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:xs/item:*([x0, x0 - hsz, x0, x0 + hsz] * dsy_n)[:2*dsy_n+2] {trail}
left

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:ys/item:*([y0, y0 - hsz, y0, y0 + hsz] * dsx_n)[:2*dsx_n+2] {trail}
bottom

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:ys/item:*np.linspace(y0 + hsz, y1 - hsz, 2 * dsy_n + 1)/arg:y0 + hsz {trail}
right

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:ys/item:*([y1, y1 + hsz, y1, y1 - hsz] * dsx_n)[:2*dsx_n+2] {trail}
top

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:ys/item:*np.linspace(y1 - hsz, y0 + hsz, 2 * dsy_n + 1)/arg:y1 - hsz {trail}
left

## BoxStyle.Roundtooth {doc}
A box with a rounded sawtooth outline.

## BoxStyle.Roundtooth.__call__#assign:saw_vertices~2 {lead}
Add a trailing vertex to allow us to close the polygon correctly

## ConnectionStyle {doc}

    `ConnectionStyle` is a container class which defines
    several connectionstyle classes, which is used to create a path
    between two points.  These are mainly used with `FancyArrowPatch`.

    A connectionstyle object can be either created as::

           ConnectionStyle.Arc3(rad=0.2)

    or::

           ConnectionStyle("Arc3", rad=0.2)

    or::

           ConnectionStyle("Arc3, rad=0.2")

    The following classes are defined

    %(ConnectionStyle:table)s

    An instance of any connection style class is a callable object,
    whose call signature is::

        __call__(self, posA, posB,
                 patchA=None, patchB=None,
                 shrinkA=2., shrinkB=2.)

    and it returns a `.Path` instance. *posA* and *posB* are
    tuples of (x, y) coordinates of the two points to be
    connected. *patchA* (or *patchB*) is given, the returned path is
    clipped so that it start (or end) from the boundary of the
    patch. The path is further shrunk by *shrinkA* (or *shrinkB*)
    which is given in points.
    

## ConnectionStyle._Base {doc}

        A base class for connectionstyle classes. The subclass needs
        to implement a *connect* method whose call signature is::

          connect(posA, posB)

        where posA and posB are tuples of x, y coordinates to be
        connected.  The method needs to return a path connecting two
        points. This base class defines a __call__ method, and a few
        helper methods.
        

## ConnectionStyle._Base._in_patch {doc}

            Return a predicate function testing whether a point *xy* is
            contained in *patch*.
            

## ConnectionStyle._Base._clip {doc}

            Clip *path* at its start by the region where *in_start* returns
            True, and at its stop by the region where *in_stop* returns True.

            The original path is assumed to start in the *in_start* region and
            to stop in the *in_stop* region.
            

## ConnectionStyle._Base.__call__ {doc}

            Call the *connect* method to create a path between *posA* and
            *posB*; then clip and shrink the path.
            

## ConnectionStyle.Arc3 {doc}

        Creates a simple quadratic Bézier curve between two
        points. The curve is created so that the middle control point
        (C1) is located at the same distance from the start (C0) and
        end points(C2) and the distance of the C1 to the line
        connecting C0-C2 is *rad* times the distance of C0-C2.
        

## ConnectionStyle.Arc3.__init__ {doc}

            Parameters
            ----------
            rad : float
              Curvature of the curve.
            

## ConnectionStyle.Angle3 {doc}

        Creates a simple quadratic Bézier curve between two points. The middle
        control point is placed at the intersecting point of two lines which
        cross the start and end point, and have a slope of *angleA* and
        *angleB*, respectively.
        

## ConnectionStyle.Angle3.__init__ {doc}

            Parameters
            ----------
            angleA : float
              Starting angle of the path.

            angleB : float
              Ending angle of the path.
            

## ConnectionStyle.Angle {doc}

        Creates a piecewise continuous quadratic Bézier path between two
        points. The path has a one passing-through point placed at the
        intersecting point of two lines which cross the start and end point,
        and have a slope of *angleA* and *angleB*, respectively.
        The connecting edges are rounded with *rad*.
        

## ConnectionStyle.Angle.__init__ {doc}

            Parameters
            ----------
            angleA : float
              Starting angle of the path.

            angleB : float
              Ending angle of the path.

            rad : float
              Rounding radius of the edge.
            

## ConnectionStyle.Arc {doc}

        Creates a piecewise continuous quadratic Bézier path between two
        points. The path can have two passing-through points, a
        point placed at the distance of *armA* and angle of *angleA* from
        point A, another point with respect to point B. The edges are
        rounded with *rad*.
        

## ConnectionStyle.Arc.__init__ {doc}

            Parameters
            ----------
            angleA : float
              Starting angle of the path.

            angleB : float
              Ending angle of the path.

            armA : float or None
              Length of the starting arm.

            armB : float or None
              Length of the ending arm.

            rad : float
              Rounding radius of the edges.
            

## ConnectionStyle.Arc.connect#if:self.armA/assign:d~1 {lead}
x_armA, y_armB

## ConnectionStyle.Bar {doc}

        A line with *angle* between A and B with *armA* and *armB*. One of the
        arms is extended so that they are connected in a right angle. The
        length of *armA* is determined by (*armA* + *fraction* x AB distance).
        Same for *armB*.
        

## ConnectionStyle.Bar.__init__ {doc}

            Parameters
            ----------
            armA : float
                Minimum length of armA.

            armB : float
                Minimum length of armB.

            fraction : float
                A fraction of the distance between two points that will be
                added to armA and armB.

            angle : float or None
                Angle of the connecting line (if None, parallel to A and B).
            

## ConnectionStyle.Bar.connect#if:self.angle is not None/assign:dx, dy {lead}
update

## _point_along_a_line {doc}

    Return the point on the line connecting (*x0*, *y0*) -- (*x1*, *y1*) whose
    distance from (*x0*, *y0*) is *d*.
    

## ArrowStyle {doc}

    `ArrowStyle` is a container class which defines several
    arrowstyle classes, which is used to create an arrow path along a
    given path.  These are mainly used with `FancyArrowPatch`.

    An arrowstyle object can be either created as::

           ArrowStyle.Fancy(head_length=.4, head_width=.4, tail_width=.4)

    or::

           ArrowStyle("Fancy", head_length=.4, head_width=.4, tail_width=.4)

    or::

           ArrowStyle("Fancy, head_length=.4, head_width=.4, tail_width=.4")

    The following classes are defined

    %(ArrowStyle:table)s

    An instance of any arrow style class is a callable object,
    whose call signature is::

        __call__(self, path, mutation_size, linewidth, aspect_ratio=1.)

    and it returns a tuple of a `.Path` instance and a boolean
    value. *path* is a `.Path` instance along which the arrow
    will be drawn. *mutation_size* and *aspect_ratio* have the same
    meaning as in `BoxStyle`. *linewidth* is a line width to be
    stroked. This is meant to be used to correct the location of the
    head so that it does not overshoot the destination point, but not all
    classes support it.

    Notes
    -----
    *angleA* and *angleB* specify the orientation of the bracket, as either a
    clockwise or counterclockwise angle depending on the arrow type. 0 degrees
    means perpendicular to the line connecting the arrow's head and tail.

    .. plot:: gallery/text_labels_and_annotations/angles_on_bracket_arrows.py
    

## ArrowStyle._Base {doc}

        Arrow Transmuter Base class

        ArrowTransmuterBase and its derivatives are used to make a fancy
        arrow around a given path. The __call__ method returns a path
        (which will be used to create a PathPatch instance) and a boolean
        value indicating the path is open therefore is not fillable.  This
        class is not an artist and actual drawing of the fancy arrow is
        done by the FancyArrowPatch class.
        

## ArrowStyle._Base.ensure_quadratic_bezier#decorator:staticmethod {lead}
The derived classes are required to be able to be initialized
w/o arguments, i.e., all its argument (except self) must have
the default values.

## ArrowStyle._Base.ensure_quadratic_bezier {doc}

            Some ArrowStyle classes only works with a simple quadratic
            Bézier curve (created with `.ConnectionStyle.Arc3` or
            `.ConnectionStyle.Angle3`). This static method checks if the
            provided path is a simple quadratic Bézier curve and returns its
            control points if true.
            

## ArrowStyle._Base.transmute {doc}

            The transmute method is the very core of the ArrowStyle class and
            must be overridden in the subclasses. It receives the *path*
            object along which the arrow will be drawn, and the
            *mutation_size*, with which the arrow head etc. will be scaled.
            The *linewidth* may be used to adjust the path so that it does not
            pass beyond the given points. It returns a tuple of a `.Path`
            instance and a boolean. The boolean value indicate whether the
            path can be filled or not. The return value can also be a list of
            paths and list of booleans of the same length.
            

## ArrowStyle._Base.__call__ {doc}

            The __call__ method is a thin wrapper around the transmute method
            and takes care of the aspect ratio.
            

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/assign:vertices {lead}
Squeeze the given height by the aspect_ratio

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/assign:path_mutated, fillable {lead}
call transmute method with squeezed height.

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/if:np.iterable(fillable)/assign:path_list {lead}
Restore the height

## ArrowStyle._Curve {doc}

        A simple arrow which will work with any path instance. The
        returned path is the concatenation of the original path, and at
        most two paths representing the arrow head or bracket at the start
        point and at the end point. The arrow heads can be either open
        or closed.
        

## ArrowStyle._Curve#assign:fillbegin {trail}
Whether arrows are filled.

## ArrowStyle._Curve.__init__ {doc}

            Parameters
            ----------
            head_length : float, default: 0.4
                Length of the arrow head, relative to *mutation_scale*.
            head_width : float, default: 0.2
                Width of the arrow head, relative to *mutation_scale*.
            widthA : float, default: 1.0
                Width of the bracket at the beginning of the arrow
            widthB : float, default: 1.0
                Width of the bracket at the end of the arrow
            lengthA : float, default: 0.2
                Length of the bracket at the beginning of the arrow
            lengthB : float, default: 0.2
                Length of the bracket at the end of the arrow
            angleA : float, default 0
                Orientation of the bracket at the beginning, as a
                counterclockwise angle. 0 degrees means perpendicular
                to the line.
            angleB : float, default 0
                Orientation of the bracket at the beginning, as a
                counterclockwise angle. 0 degrees means perpendicular
                to the line.
            scaleA : float, default *mutation_size*
                The mutation_size for the beginning bracket
            scaleB : float, default *mutation_size*
                The mutation_size for the end bracket
            

## ArrowStyle._Curve._get_arrow_wedge {doc}

            Return the paths for arrow heads. Since arrow lines are
            drawn with capstyle=projected, The arrow goes beyond the
            desired point. This method also returns the amount of the path
            to be shrunken so that it does not overshoot.
            

## ArrowStyle._Curve._get_arrow_wedge#assign:dx, dy {lead}
arrow from x0, y0 to x1, y1

## ArrowStyle._Curve._get_arrow_wedge#assign:pad_projected {lead}
pad_projected : amount of pad to account the
overshooting of the projection of the wedge

## ArrowStyle._Curve._get_arrow_wedge#if:cp_distance == 0 {lead}
Account for division by zero

## ArrowStyle._Curve._get_arrow_wedge#assign:ddx {lead}
apply pad for projected edge

## ArrowStyle._Curve._get_arrow_wedge#assign:dx {lead}
offset for arrow wedge

## ArrowStyle._Curve._get_bracket#import:matplotlib.bezier {lead}
arrow from x0, y0 to x1, y1

## ArrowStyle._Curve.transmute#if:self._beginarrow_head or self._endarrow_head {lead}
docstring inherited

## ArrowStyle._Curve.transmute#assign:x0, y0 {lead}
begin arrow

## ArrowStyle._Curve.transmute#assign:has_begin_arrow {lead}
If there is no room for an arrow and a line, then skip the arrow

## ArrowStyle._Curve.transmute#assign:x2, y2 {lead}
end arrow

## ArrowStyle._Curve.transmute#assign:has_end_arrow {lead}
If there is no room for an arrow and a line, then skip the arrow

## ArrowStyle._Curve.transmute#assign:paths {lead}
This simple code will not work if ddx, ddy is greater than the
separation between vertices.

## ArrowStyle.Curve {doc}
A simple curve without any arrow head.

## ArrowStyle.Curve.__init__ {trail}
hide head_length, head_width

## ArrowStyle.Curve.__init__#call:super().__init__ {lead}
These attributes (whose values come from backcompat) only matter
if someone modifies beginarrow/etc. on an ArrowStyle instance.

## ArrowStyle.CurveA {doc}
An arrow with a head at its start point.

## ArrowStyle.CurveB {doc}
An arrow with a head at its end point.

## ArrowStyle.CurveAB {doc}
An arrow with heads both at the start and the end point.

## ArrowStyle.CurveFilledA {doc}
An arrow with filled triangle head at the start.

## ArrowStyle.CurveFilledB {doc}
An arrow with filled triangle head at the end.

## ArrowStyle.CurveFilledAB {doc}
An arrow with filled triangle heads at both ends.

## ArrowStyle.BracketA {doc}
An arrow with an outward square bracket at its start.

## ArrowStyle.BracketA.__init__ {doc}

            Parameters
            ----------
            widthA : float, default: 1.0
                Width of the bracket.
            lengthA : float, default: 0.2
                Length of the bracket.
            angleA : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.BracketB {doc}
An arrow with an outward square bracket at its end.

## ArrowStyle.BracketB.__init__ {doc}

            Parameters
            ----------
            widthB : float, default: 1.0
                Width of the bracket.
            lengthB : float, default: 0.2
                Length of the bracket.
            angleB : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.BracketAB {doc}
An arrow with outward square brackets at both ends.

## ArrowStyle.BracketAB.__init__ {doc}

            Parameters
            ----------
            widthA, widthB : float, default: 1.0
                Width of the bracket.
            lengthA, lengthB : float, default: 0.2
                Length of the bracket.
            angleA, angleB : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.BarAB {doc}
An arrow with vertical bars ``|`` at both ends.

## ArrowStyle.BarAB.__init__ {doc}

            Parameters
            ----------
            widthA, widthB : float, default: 1.0
                Width of the bracket.
            angleA, angleB : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.BracketCurve {doc}

        An arrow with an outward square bracket at its start and a head at
        the end.
        

## ArrowStyle.BracketCurve.__init__ {doc}

            Parameters
            ----------
            widthA : float, default: 1.0
                Width of the bracket.
            lengthA : float, default: 0.2
                Length of the bracket.
            angleA : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.CurveBracket {doc}

        An arrow with an outward square bracket at its end and a head at
        the start.
        

## ArrowStyle.CurveBracket.__init__ {doc}

            Parameters
            ----------
            widthB : float, default: 1.0
                Width of the bracket.
            lengthB : float, default: 0.2
                Length of the bracket.
            angleB : float, default: 0 degrees
                Orientation of the bracket, as a counterclockwise angle.
                0 degrees means perpendicular to the line.
            

## ArrowStyle.Simple {doc}
A simple arrow. Only works with a quadratic Bézier curve.

## ArrowStyle.Simple.__init__ {doc}

            Parameters
            ----------
            head_length : float, default: 0.5
                Length of the arrow head.

            head_width : float, default: 0.5
                Width of the arrow head.

            tail_width : float, default: 0.2
                Width of the arrow tail.
            

## ArrowStyle.Simple.transmute#assign:x0, y0, x1, y1, x2, y2 {lead}
docstring inherited

## ArrowStyle.Simple.transmute#assign:head_length {lead}
divide the path into a head and a tail

## ArrowStyle.Simple.transmute#try/except:NonIntersectingPathException/assign:x0, y0 {lead}
if this happens, make a straight line of the head_length
long.

## ArrowStyle.Simple.transmute#assign:head_width {lead}
head

## ArrowStyle.Simple.transmute#if:arrow_out is not None {lead}
tail

## ArrowStyle.Fancy {doc}
A fancy arrow. Only works with a quadratic Bézier curve.

## ArrowStyle.Fancy.__init__ {doc}

            Parameters
            ----------
            head_length : float, default: 0.4
                Length of the arrow head.

            head_width : float, default: 0.4
                Width of the arrow head.

            tail_width : float, default: 0.4
                Width of the arrow tail.
            

## ArrowStyle.Fancy.transmute#assign:x0, y0, x1, y1, x2, y2 {lead}
docstring inherited

## ArrowStyle.Fancy.transmute#assign:head_length {lead}
divide the path into a head and a tail

## ArrowStyle.Fancy.transmute#assign:in_f~1 {lead}
path for head

## ArrowStyle.Fancy.transmute#try/except:NonIntersectingPathException/assign:x0, y0 {lead}
if this happens, make a straight line of the head_length
long.

## ArrowStyle.Fancy.transmute#assign:in_f~2 {lead}
path for head

## ArrowStyle.Fancy.transmute#assign:head_width {lead}
head

## ArrowStyle.Fancy.transmute#assign:tail_width {lead}
tail

## ArrowStyle.Fancy.transmute#assign:in_f~3 {lead}
path for head

## ArrowStyle.Wedge {doc}

        Wedge(?) shape. Only works with a quadratic Bézier curve.  The
        start point has a width of the *tail_width* and the end point has a
        width of 0. At the middle, the width is *shrink_factor*x*tail_width*.
        

## ArrowStyle.Wedge.__init__ {doc}

            Parameters
            ----------
            tail_width : float, default: 0.3
                Width of the tail.

            shrink_factor : float, default: 0.5
                Fraction of the arrow width at the middle point.
            

## ArrowStyle.Wedge.transmute#assign:x0, y0, x1, y1, x2, y2 {lead}
docstring inherited

## FancyBboxPatch {doc}

    A fancy box around a rectangle with lower left at *xy* = (*x*, *y*)
    with specified width and height.

    `.FancyBboxPatch` is similar to `.Rectangle`, but it draws a fancy box
    around the rectangle. The transformation of the rectangle box to the
    fancy box is delegated to the style classes defined in `.BoxStyle`.
    

## FancyBboxPatch.__init__ {doc}

        Parameters
        ----------
        xy : float, float
          The lower left corner of the box.

        width : float
            The width of the box.

        height : float
            The height of the box.

        boxstyle : str or `matplotlib.patches.BoxStyle`
            The style of the fancy box. This can either be a `.BoxStyle`
            instance or a string of the style name and optionally comma
            separated attributes (e.g. "Round, pad=0.2"). This string is
            passed to `.BoxStyle` to construct a `.BoxStyle` object. See
            there for a full documentation.

            The following box styles are available:

            %(BoxStyle:table)s

        mutation_scale : float, default: 1
            Scaling factor applied to the attributes of the box style
            (e.g. pad or rounding_size).

        mutation_aspect : float, default: 1
            The height of the rectangle will be squeezed by this value before
            the mutation and the mutated box will be stretched by the inverse
            of it. For example, this allows different horizontal and vertical
            padding.

        Other Parameters
        ----------------
        **kwargs : `.Patch` properties

        %(Patch:kwdoc)s
        

## FancyBboxPatch.set_boxstyle {doc}

        Set the box style, possibly with further attributes.

        Attributes from the previous box style are not reused.

        Without argument (or with ``boxstyle=None``), the available box styles
        are returned as a human-readable string.

        Parameters
        ----------
        boxstyle : str or `matplotlib.patches.BoxStyle`
            The style of the box: either a `.BoxStyle` instance, or a string,
            which is the style name and optionally comma separated attributes
            (e.g. "Round,pad=0.2"). Such a string is used to construct a
            `.BoxStyle` object, as documented in that class.

            The following box styles are available:

            %(BoxStyle:table_and_accepts)s

        **kwargs
            Additional attributes for the box style. See the table above for
            supported parameters.

        Examples
        --------
        ::

            set_boxstyle("Round,pad=0.2")
            set_boxstyle("round", pad=0.2)
        

## FancyBboxPatch.get_boxstyle {doc}
Return the boxstyle object.

## FancyBboxPatch.set_mutation_scale {doc}

        Set the mutation scale.

        Parameters
        ----------
        scale : float
        

## FancyBboxPatch.get_mutation_scale {doc}
Return the mutation scale.

## FancyBboxPatch.set_mutation_aspect {doc}

        Set the aspect ratio of the bbox mutation.

        Parameters
        ----------
        aspect : float
        

## FancyBboxPatch.get_mutation_aspect {doc}
Return the aspect ratio of the bbox mutation.

## FancyBboxPatch.get_mutation_aspect#return {trail}
backcompat.

## FancyBboxPatch.get_path {doc}
Return the mutated path of the rectangle.

## FancyBboxPatch.get_path#assign:path {lead}
Call boxstyle with y, height squeezed by aspect_ratio.

## FancyBboxPatch.get_path#return/arg:path.vertices * [1, m_aspect] {trail}
Unsqueeze y.

## FancyBboxPatch.get_x {lead}
Following methods are borrowed from the Rectangle class.

## FancyBboxPatch.get_x {doc}
Return the left coord of the rectangle.

## FancyBboxPatch.get_y {doc}
Return the bottom coord of the rectangle.

## FancyBboxPatch.get_width {doc}
Return the width of the rectangle.

## FancyBboxPatch.get_height {doc}
Return the height of the rectangle.

## FancyBboxPatch.set_x {doc}

        Set the left coord of the rectangle.

        Parameters
        ----------
        x : float
        

## FancyBboxPatch.set_y {doc}

        Set the bottom coord of the rectangle.

        Parameters
        ----------
        y : float
        

## FancyBboxPatch.set_width {doc}

        Set the rectangle width.

        Parameters
        ----------
        w : float
        

## FancyBboxPatch.set_height {doc}

        Set the rectangle height.

        Parameters
        ----------
        h : float
        

## FancyBboxPatch.set_bounds {doc}

        Set the bounds of the rectangle.

        Call signatures::

            set_bounds(left, bottom, width, height)
            set_bounds((left, bottom, width, height))

        Parameters
        ----------
        left, bottom : float
            The coordinates of the bottom left corner of the rectangle.
        width, height : float
            The width/height of the rectangle.
        

## FancyBboxPatch.get_bbox {doc}
Return the `.Bbox`.

## FancyArrowPatch {doc}

    A fancy arrow patch. It draws an arrow using the `ArrowStyle`.

    The head and tail positions are fixed at the specified start and end points
    of the arrow, but the size and shape (in display coordinates) of the arrow
    does not change when the axis is moved or zoomed.
    

## FancyArrowPatch.__init__ {doc}

        There are two ways for defining an arrow:

        - If *posA* and *posB* are given, a path connecting two points is
          created according to *connectionstyle*. The path will be
          clipped with *patchA* and *patchB* and further shrunken by
          *shrinkA* and *shrinkB*. An arrow is drawn along this
          resulting path using the *arrowstyle* parameter.

        - Alternatively if *path* is provided, an arrow is drawn along this
          path and *patchA*, *patchB*, *shrinkA*, and *shrinkB* are ignored.

        Parameters
        ----------
        posA, posB : (float, float), default: None
            (x, y) coordinates of arrow tail and arrow head respectively.

        path : `~matplotlib.path.Path`, default: None
            If provided, an arrow is drawn along this path and *patchA*,
            *patchB*, *shrinkA*, and *shrinkB* are ignored.

        arrowstyle : str or `.ArrowStyle`, default: 'simple'
            The `.ArrowStyle` with which the fancy arrow is drawn.  If a
            string, it should be one of the available arrowstyle names, with
            optional comma-separated attributes.  The optional attributes are
            meant to be scaled with the *mutation_scale*.  The following arrow
            styles are available:

            %(ArrowStyle:table)s

        connectionstyle : str or `.ConnectionStyle` or None, optional, \
default: 'arc3'
            The `.ConnectionStyle` with which *posA* and *posB* are connected.
            If a string, it should be one of the available connectionstyle
            names, with optional comma-separated attributes.  The following
            connection styles are available:

            %(ConnectionStyle:table)s

        patchA, patchB : `.Patch`, default: None
            Head and tail patches, respectively.

        shrinkA, shrinkB : float, default: 2
            Shrinking factor of the tail and head of the arrow respectively.

        mutation_scale : float, default: 1
            Value with which attributes of *arrowstyle* (e.g., *head_length*)
            will be scaled.

        mutation_aspect : None or float, default: None
            The height of the rectangle will be squeezed by this value before
            the mutation and the mutated box will be stretched by the inverse
            of it.

        Other Parameters
        ----------------
        **kwargs : `.Patch` properties, optional
            Here is a list of available `.Patch` properties:

        %(Patch:kwdoc)s

            In contrast to other patches, the default ``capstyle`` and
            ``joinstyle`` for `FancyArrowPatch` are set to ``"round"``.
        

## FancyArrowPatch.__init__#call:kwargs.setdefault~1 {lead}
Traditionally, the cap- and joinstyle for FancyArrowPatch are round

## FancyArrowPatch.set_positions {doc}

        Set the start and end positions of the connecting path.

        Parameters
        ----------
        posA, posB : None, tuple
            (x, y) coordinates of arrow tail and arrow head respectively. If
            `None` use current value.
        

## FancyArrowPatch.set_patchA {doc}

        Set the tail patch.

        Parameters
        ----------
        patchA : `.patches.Patch`
        

## FancyArrowPatch.set_patchB {doc}

        Set the head patch.

        Parameters
        ----------
        patchB : `.patches.Patch`
        

## FancyArrowPatch.set_connectionstyle {doc}

        Set the connection style, possibly with further attributes.

        Attributes from the previous connection style are not reused.

        Without argument (or with ``connectionstyle=None``), the available box
        styles are returned as a human-readable string.

        Parameters
        ----------
        connectionstyle : str or `matplotlib.patches.ConnectionStyle`
            The style of the connection: either a `.ConnectionStyle` instance,
            or a string, which is the style name and optionally comma separated
            attributes (e.g. "Arc,armA=30,rad=10"). Such a string is used to
            construct a `.ConnectionStyle` object, as documented in that class.

            The following connection styles are available:

            %(ConnectionStyle:table_and_accepts)s

        **kwargs
            Additional attributes for the connection style. See the table above
            for supported parameters.

        Examples
        --------
        ::

            set_connectionstyle("Arc,armA=30,rad=10")
            set_connectionstyle("arc", armA=30, rad=10)
        

## FancyArrowPatch.get_connectionstyle {doc}
Return the `ConnectionStyle` used.

## FancyArrowPatch.set_arrowstyle {doc}

        Set the arrow style, possibly with further attributes.

        Attributes from the previous arrow style are not reused.

        Without argument (or with ``arrowstyle=None``), the available box
        styles are returned as a human-readable string.

        Parameters
        ----------
        arrowstyle : str or `matplotlib.patches.ArrowStyle`
            The style of the arrow: either a `.ArrowStyle` instance, or a
            string, which is the style name and optionally comma separated
            attributes (e.g. "Fancy,head_length=0.2"). Such a string is used to
            construct a `.ArrowStyle` object, as documented in that class.

            The following arrow styles are available:

            %(ArrowStyle:table_and_accepts)s

        **kwargs
            Additional attributes for the arrow style. See the table above for
            supported parameters.

        Examples
        --------
        ::

            set_arrowstyle("Fancy,head_length=0.2")
            set_arrowstyle("fancy", head_length=0.2)
        

## FancyArrowPatch.get_arrowstyle {doc}
Return the arrowstyle object.

## FancyArrowPatch.set_mutation_scale {doc}

        Set the mutation scale.

        Parameters
        ----------
        scale : float
        

## FancyArrowPatch.get_mutation_scale {doc}

        Return the mutation scale.

        Returns
        -------
        scalar
        

## FancyArrowPatch.set_mutation_aspect {doc}

        Set the aspect ratio of the bbox mutation.

        Parameters
        ----------
        aspect : float
        

## FancyArrowPatch.get_mutation_aspect {doc}
Return the aspect ratio of the bbox mutation.

## FancyArrowPatch.get_mutation_aspect#return {trail}
backcompat.

## FancyArrowPatch.get_path {doc}
Return the path of the arrow in the data coordinates.

## FancyArrowPatch.get_path#assign:_path, fillable {lead}
The path is generated in display coordinates, then converted back to
data coordinates.

## FancyArrowPatch._get_path_in_displaycoord {doc}
Return the mutated path of the arrow in display coordinates.

## FancyArrowPatch.draw#assign:self._dpi_cor {lead}
FIXME: dpi_cor is for the dpi-dependency of the linewidth.  There
could be room for improvement.  Maybe _get_path_in_displaycoord could
take a renderer argument, but get_path should be adapted too.

## ConnectionPatch {doc}
A patch that connects two points (possibly in different axes).

## ConnectionPatch.__init__ {doc}

        Connect point *xyA* in *coordsA* with point *xyB* in *coordsB*.

        Valid keys are

        ===============  ======================================================
        Key              Description
        ===============  ======================================================
        arrowstyle       the arrow style
        connectionstyle  the connection style
        relpos           default is (0.5, 0.5)
        patchA           default is bounding box of the text
        patchB           default is None
        shrinkA          default is 2 points
        shrinkB          default is 2 points
        mutation_scale   default is text size (in points)
        mutation_aspect  default is 1.
        ?                any key for `matplotlib.patches.PathPatch`
        ===============  ======================================================

        *coordsA* and *coordsB* are strings that indicate the
        coordinates of *xyA* and *xyB*.

        ==================== ==================================================
        Property             Description
        ==================== ==================================================
        'figure points'      points from the lower left corner of the figure
        'figure pixels'      pixels from the lower left corner of the figure
        'figure fraction'    0, 0 is lower left of figure and 1, 1 is upper
                             right
        'subfigure points'   points from the lower left corner of the subfigure
        'subfigure pixels'   pixels from the lower left corner of the subfigure
        'subfigure fraction' fraction of the subfigure, 0, 0 is lower left.
        'axes points'        points from lower left corner of axes
        'axes pixels'        pixels from lower left corner of axes
        'axes fraction'      0, 0 is lower left of axes and 1, 1 is upper right
        'data'               use the coordinate system of the object being
                             annotated (default)
        'offset points'      offset (in points) from the *xy* value
        'polar'              you can specify *theta*, *r* for the annotation,
                             even in cartesian plots.  Note that if you are
                             using a polar axes, you do not need to specify
                             polar for the coordinate system since that is the
                             native "data" coordinate system.
        ==================== ==================================================

        Alternatively they can be set to any valid
        `~matplotlib.transforms.Transform`.

        Note that 'subfigure pixels' and 'figure pixels' are the same
        for the parent figure, so users who want code that is usable in
        a subfigure can use 'subfigure pixels'.

        .. note::

           Using `ConnectionPatch` across two `~.axes.Axes` instances
           is not directly compatible with :doc:`constrained layout
           </tutorials/intermediate/constrainedlayout_guide>`. Add the artist
           directly to the `.Figure` instead of adding it to a specific Axes,
           or exclude it from the layout using ``con.set_in_layout(False)``.

           .. code-block:: default

              fig, ax = plt.subplots(1, 2, constrained_layout=True)
              con = ConnectionPatch(..., axesA=ax[0], axesB=ax[1])
              fig.add_artist(con)

        

## ConnectionPatch.xy1 {lead}
we'll draw ourself after the artist we annotate by default

## ConnectionPatch._annotation_clip {lead}
if True, draw annotation only if self.xy is inside the axes

## ConnectionPatch._get_xy {doc}
Calculate the pixel position of given point.

## ConnectionPatch._get_xy#assign:s0 {trail}
For the error message, if needed.

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/if:self.xycoords == 'offset points' {trail}
prevent recursion

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/return {lead}
converted data point

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/return {trail}
converted offset

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'figure pixels'/assign:bb {lead}
pixels from the lower left corner of the figure

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'subfigure pixels'/assign:bb {lead}
pixels from the lower left corner of the figure

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'axes pixels'/assign:bb {lead}
pixels from the lower left corner of the axes

## ConnectionPatch.set_annotation_clip {doc}

        Set the annotation's clipping behavior.

        Parameters
        ----------
        b : bool or None
            - True: The annotation will be clipped when ``self.xy`` is
              outside the axes.
            - False: The annotation will always be drawn.
            - None: The annotation will be clipped when ``self.xy`` is
              outside the axes and ``self.xycoords == "data"``.
        

## ConnectionPatch.get_annotation_clip {doc}

        Return the clipping behavior.

        See `.set_annotation_clip` for the meaning of the return value.
        

## ConnectionPatch._get_path_in_displaycoord {doc}
Return the mutated path of the arrow in display coordinates.

## ConnectionPatch._check_xy {doc}
Check whether the annotation needs to be drawn.
