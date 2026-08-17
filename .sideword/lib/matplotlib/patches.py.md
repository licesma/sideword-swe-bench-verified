---
style: numpy
---

## Patch {doc}

    A patch is a 2D artist with a face color and an edge color.

    If any of *edgecolor*, *facecolor*, *linewidth*, or *antialiased*
    are *None*, they default to their rc params setting.
    

## Patch._edge_default {lead}
Whether to draw an edge by default.  Set on a
subclass-by-subclass basis.

## Patch.__init__ {doc}

        The following kwarg properties are supported

        %(Patch)s
        

## Patch._fill {trail}
needed for set_facecolor call

## Patch._us_dashes {lead}
unscaled dashes.  Needed to scale dash patterns by lw

## Patch.get_verts {doc}

        Return a copy of the vertices used in this patch

        If the patch contains Bezier curves, the curves will be
        interpolated by line segments.  To access the curves as
        curves, use :meth:`get_path`.
        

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

## Patch.contains_point {doc}

        Returns ``True`` if the given *point* is inside the path
        (transformed with its transform attribute).

        *radius* allows the path to be made slightly larger or smaller.
        

## Patch.contains_points {doc}

        Returns a bool array which is ``True`` if the (closed) path
        contains the corresponding point.
        (transformed with its transform attribute).

        *points* must be Nx2 array.
        *radius* allows the path to be made slightly larger or smaller.
        

## Patch.update_from {doc}

        Updates this :class:`Patch` from the properties of *other*.
        

## Patch._edgecolor {lead}
For some properties we don't need or don't want to go through the
getters/setters, so we just copy them directly.

## Patch.update_from#assign:self._us_dashes {lead}
copy the unscaled dash pattern

## Patch.update_from#call:self.set_linewidth/arg:other._linewidth {trail}
also sets dash properties

## Patch._transformSet {lead}
If the transform of other needs further initialization, then it will
be the case for this artist too.

## Patch.get_extents {doc}

        Return a :class:`~matplotlib.transforms.Bbox` object defining
        the axis-aligned extents of the :class:`Patch`.
        

## Patch.get_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform` applied
        to the :class:`Patch`.
        

## Patch.get_data_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform` instance which
        maps data coordinates to physical coordinates.
        

## Patch.get_patch_transform {doc}

        Return the :class:`~matplotlib.transforms.Transform` instance which
        takes patch coordinates to data coordinates.

        For example, one may define a patch of a circle which represents a
        radius of 5 by providing coordinates for a unit circle, and a
        transform which scales the coordinates (the patch coordinate) by 5.
        

## Patch.get_antialiased {doc}

        Returns True if the :class:`Patch` is to be drawn with antialiasing.
        

## Patch.get_edgecolor {doc}

        Return the edge color of the :class:`Patch`.
        

## Patch.get_facecolor {doc}

        Return the face color of the :class:`Patch`.
        

## Patch.get_linewidth {doc}

        Return the line width in points.
        

## Patch.get_linestyle {doc}

        Return the linestyle.
        

## Patch.set_antialiased {doc}

        Set whether to use antialiased rendering.

        Parameters
        ----------
        b : bool or None
        

## Patch.set_edgecolor {doc}

        Set the patch edge color.

        Parameters
        ----------
        color : color or None or 'auto'
        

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
        

## Patch.set_alpha {doc}

        Set the alpha transparency of the patch.

        Parameters
        ----------
        alpha : float or None
        

## Patch.set_alpha#call:self._set_edgecolor/arg:self._original_edgecolor {post}
stale is already True

## Patch.set_linewidth {doc}

        Set the patch linewidth in points.

        Parameters
        ----------
        w : float or None
        

## Patch.set_linewidth#assign:offset, ls {lead}
scale the dash pattern by the linewidth

## Patch.set_linestyle {doc}

        Set the patch linestyle.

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
        

## Patch.set_linestyle#assign:offset, ls {lead}
get the unscaled dash pattern

## Patch.set_linestyle#assign:self._dashoffset, self._dashes {lead}
scale the dash pattern by the linewidth

## Patch.set_fill {doc}

        Set whether to fill the patch.

        Parameters
        ----------
        b : bool
        

## Patch.get_fill {doc}
return whether fill is set

## Patch.fill {lead}
Make fill a property so as to preserve the long-standing
but somewhat inconsistent behavior in which fill was an
attribute.

## Patch.set_capstyle {doc}

        Set the patch capstyle

        Parameters
        ----------
        s : {'butt', 'round', 'projecting'}
        

## Patch.get_capstyle {doc}
Return the current capstyle

## Patch.set_joinstyle {doc}

        Set the patch joinstyle

        Parameters
        ----------
        s : {'miter', 'round', 'bevel'}
        

## Patch.get_joinstyle {doc}
Return the current joinstyle

## Patch.set_hatch {doc}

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

        Parameters
        ----------
        hatch : {'/', '\\', '|', '-', '+', 'x', 'o', 'O', '.', '*'}
        

## Patch.get_hatch {doc}
Return the current hatching pattern

## Patch._bind_draw_path_function {doc}

        ``draw()`` helper factored out for sharing with `FancyArrowPatch`.

        Yields a callable ``dp`` such that calling ``dp(*args, **kwargs)`` is
        equivalent to calling ``renderer1.draw_path(gc, *args, **kwargs)``
        where ``renderer1`` and ``gc`` have been suitably set from ``renderer``
        and the artist's properties.
        

## Patch._bind_draw_path_function#if:self._hatch/try/except:AttributeError/call:cbook.warn_deprecated {lead}
if we end up with a GC that does not have this method

## Patch._bind_draw_path_function#yield {lead}
In `with _bind_draw_path_function(renderer) as draw_path: ...`
(in the implementations of `draw()` below), calls to `draw_path(...)`
will occur as if they took place here with `gc` inserted as
additional first argument.

## Patch.draw {doc}
Draw the :class:`Patch` to the given *renderer*.

## Patch.draw#with:cbook._setattr_cm(self, _dashoffset=0), self._bind_draw_path_function(renderer) {lead}
Patch has traditionally ignored the dashoffset.

## Patch.draw#with:cbook._setattr_cm(self, _dashoffset=0), self._bind_draw_path_function(renderer)/call:draw_path/arg:self._facecolor if self._facecolor[3] else None {lead}
Work around a bug in the PDF and SVG renderers, which
do not draw the hatches if the facecolor is fully
transparent, but do if it is None.

## Patch.get_path {doc}

        Return the path of this patch
        

## Patch._convert_xy_units {doc}

        Convert x and y units for a tuple (x, y)
        

## <module>#call:docstring.dedent_interpd {lead}
define Patch.__init__ docstring after the class has been added to interpd

## Shadow.__init__ {doc}

        Create a shadow of the given *patch* offset by *ox*, *oy*.
        *props*, if not *None*, is a patch property update dictionary.
        If *None*, the shadow will have have the same color as the face,
        but darkened.

        kwargs are
        %(Patch)s
        

## Shadow._update#call:self.set_zorder {lead}
Place the shadow patch directly behind the inherited patch.

## Rectangle {doc}

    A rectangle with lower left at *xy* = (*x*, *y*) with
    specified *width*, *height* and rotation *angle*.
    

## Rectangle.__init__ {doc}

        Parameters
        ----------
        xy : (float, float)
            The bottom and left rectangle coordinates
        width : float
            Rectangle width
        height : float
            Rectangle height
        angle : float, optional
          rotation in degrees anti-clockwise about *xy* (default is 0.0)
        fill : bool, optional
            Whether to fill the rectangle (default is ``True``)

        Notes
        -----
        Valid kwargs are:
        %(Patch)s
        

## Rectangle._rect_transform {lead}
Note: This cannot be calculated until this is added to an Axes

## Rectangle.get_path {doc}

        Return the vertices of the rectangle.
        

## Rectangle._update_patch_transform {doc}
NOTE: This cannot be called until after this has been added
                 to an Axes, otherwise unit conversion will fail. This
                 makes it very important to call the accessor method and
                 not directly access the transformation member variable.
        

## Rectangle._convert_units {doc}

        Convert bounds of the rectangle.
        

## Rectangle.get_x {doc}
Return the left coord of the rectangle.

## Rectangle.get_y {doc}
Return the bottom coord of the rectangle.

## Rectangle.get_xy {doc}
Return the left and bottom coords of the rectangle.

## Rectangle.get_width {doc}
Return the width of the rectangle.

## Rectangle.get_height {doc}
Return the height of the rectangle.

## Rectangle.set_x {doc}
Set the left coord of the rectangle.

## Rectangle.set_y {doc}
Set the bottom coord of the rectangle.

## Rectangle.set_xy {doc}

        Set the left and bottom coords of the rectangle.

        Parameters
        ----------
        xy : (float, float)
        

## Rectangle.set_width {doc}
Set the width of the rectangle.

## Rectangle.set_height {doc}
Set the height of the rectangle.

## Rectangle.set_bounds {doc}

        Set the bounds of the rectangle: l,b,w,h

        ACCEPTS: (left, bottom, width, height)
        

## RegularPolygon {doc}

    A regular polygon patch.
    

## RegularPolygon.__init__ {doc}

        Constructor arguments:

        *xy*
          A length 2 tuple (*x*, *y*) of the center.

        *numVertices*
          the number of vertices.

        *radius*
          The distance from the center to each of the vertices.

        *orientation*
          rotates the polygon (in radians).

        Valid kwargs are:
        %(Patch)s
        

## PathPatch {doc}

    A general polycurve path patch.
    

## PathPatch.__init__ {doc}

        *path* is a :class:`matplotlib.path.Path` object.

        Valid kwargs are:
        %(Patch)s
        

## Polygon {doc}

    A general polygon patch.
    

## Polygon.__init__ {doc}

        *xy* is a numpy array with shape Nx2.

        If *closed* is *True*, the polygon will be closed so the
        starting and ending points are the same.

        Valid kwargs are:
        %(Patch)s
        

## Polygon.get_path {doc}

        Get the path of the polygon

        Returns
        -------
        path : Path
           The :class:`~matplotlib.path.Path` object for
           the polygon
        

## Polygon.get_closed {doc}

        Returns if the polygon is closed

        Returns
        -------
        closed : bool
            If the path is closed
        

## Polygon.set_closed {doc}

        Set if the polygon is closed

        Parameters
        ----------
        closed : bool
           True if the polygon is closed
        

## Polygon.get_xy {doc}

        Get the vertices of the path.

        Returns
        -------
        vertices : (N, 2) numpy array
            The coordinates of the vertices.
        

## Polygon.set_xy {doc}

        Set the vertices of the polygon.

        Parameters
        ----------
        xy : (N, 2) array-like
            The coordinates of the vertices.
        

## Wedge {doc}

    Wedge shaped patch.
    

## Wedge.__init__ {doc}

        A wedge centered at *x*, *y* center with radius *r* that
        sweeps *theta1* to *theta2* (in degrees).  If *width* is given,
        then a partial wedge is drawn from inner radius *r* - *width*
        to outer radius *r*.

        Valid kwargs are:

        %(Patch)s
        

## Wedge._recompute_path#if:abs((self.theta2 - self.theta1) - 360) <= 1e-12 {lead}
Inner and outer rings are connected unless the annulus is complete

## Wedge._recompute_path#assign:arc {lead}
Form the outer ring

## Wedge._recompute_path#if:self.width is not None/assign:v1 {lead}
Partial annulus needs to draw the outer ring
followed by a reversed and scaled inner ring

## Wedge._recompute_path#if:self.width is not None/else/assign:v {lead}
Wedge doesn't need an inner ring

## Wedge._recompute_path#assign:v~1 {lead}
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
        x : scalar
            x coordinate of the arrow tail
        y : scalar
            y coordinate of the arrow tail
        dx : scalar
            Arrow length in the x direction
        dy : scalar
            Arrow length in the y direction
        width : scalar, optional (default: 1)
            Scale factor for the width of the arrow. With a default value of
            1, the tail width is 0.2 and head width is 0.6.
        **kwargs
            Keyword arguments control the :class:`~matplotlib.patches.Patch`
            properties:

            %(Patch)s

        See Also
        --------
        :class:`FancyArrow` :
            Patch that allows independent control of the head and tail
            properties
        

## Arrow.__init__#if:L != 0/else/assign:cx, sx {lead}
Account for division by zero

## FancyArrow {doc}

    Like Arrow, but lets you set head width and head height independently.
    

## FancyArrow.__init__#if:not length/assign:verts/arg:[0, 2]/item:0 {trail}
display nothing if empty

## FancyArrow.__init__#if:not length/else/assign:hw, hl, hs, lw {lead}
start by drawing horizontal arrow, point at (0,0)

## FancyArrow.__init__#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[0.0, 0.0]/item:0.0~1 {trail}
tip

## FancyArrow.__init__#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-hl, -hw / 2]/item:-hl {trail}
leftmost

## FancyArrow.__init__#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-hl * (1 - hs), -lw / 2]/item:-hl * (1 - hs) {trail}
meets stem

## FancyArrow.__init__#if:not length/else/assign:left_half_arrow/arg:[ [0.0, 0.0], [-hl, -hw / 2], [-hl * (1 - hs), -lw / 2], [-length, -lw / 2], [-length, 0], ]/item:[-length, -lw / 2]/item:-length {trail}
bottom left

## FancyArrow.__init__#if:not length/else/if:not length_includes_head {lead}
if we're not including the head, shift up by head length

## FancyArrow.__init__#if:not length/else/if:head_starts_at_zero {lead}
if the head starts at 0, shift up by another head length

## FancyArrow.__init__#if:not length/else/if:shape == 'left' {lead}
figure out the shape, and complete accordingly

## FancyArrow.__init__#if:not length/else/if:shape == 'left'/else/if:shape == 'right'/elif:shape == 'full'/assign:coords {lead}
The half-arrows contain the midpoint of the stem,
which we can omit from the full arrow. Including it
twice caused a problem with xpdf.

## FancyArrow.__init__#if:not length/else/if:distance != 0/else/assign:cx, sx {lead}
Account for division by zero

## YAArrow {doc}

    Yet another arrow class.

    This is an arrow that is defined in display space and has a tip at
    *x1*, *y1* and a base at *x2*, *y2*.
    

## YAArrow.__init__ {doc}

        Constructor arguments:

        *xytip*
          (*x*, *y*) location of arrow tip

        *xybase*
          (*x*, *y*) location the arrow base mid point

        *figure*
          The `Figure` instance (used to get the dpi setting).

        *width*
          The width of the arrow in points

        *frac*
          The fraction of the arrow length occupied by the head

        *headwidth*
          The width of the base of the arrow head in points

        Valid kwargs are:
        %(Patch)s

        

## YAArrow.figure {lead}
Set self.figure after Patch.__init__, since it sets self.figure to
None

## YAArrow.get_path#param:self {post}
Since this is dpi dependent, we need to recompute the path
every time.

## YAArrow.get_path#assign:x1, y1 {lead}
the base vertices

## YAArrow.get_path#assign:xm {lead}
a point on the segment 20% of the distance from the tip to the base

## YAArrow.getpoints {doc}

        For line segment defined by (*x1*, *y1*) and (*x2*, *y2*)
        return the points on the line that is perpendicular to the
        line and intersects (*x2*, *y2*) and the distance from (*x2*,
        *y2*) of the returned points is *k*.
        

## CirclePolygon {doc}

    A polygon-approximation of a circle patch.
    

## CirclePolygon.__init__#param:resolution {trail}
the number of vertices

## CirclePolygon.__init__ {doc}

        Create a circle at *xy* = (*x*, *y*) with given *radius*.
        This circle is approximated by a regular polygon with
        *resolution* sides.  For a smoother circle drawn with splines,
        see :class:`~matplotlib.patches.Circle`.

        Valid kwargs are:
        %(Patch)s

        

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
        angle : scalar, optional
            Rotation in degrees anti-clockwise.

        Notes
        -----
        Valid keyword arguments are
        %(Patch)s
        

## Ellipse._patch_transform {lead}
Note: This cannot be calculated until this is added to an Axes

## Ellipse._recompute_transform {doc}
NOTE: This cannot be called until after this has been added
                 to an Axes, otherwise unit conversion will fail. This
                 makes it very important to call the accessor method and
                 not directly access the transformation member variable.
        

## Ellipse.get_path {doc}

        Return the vertices of the rectangle
        

## Ellipse.set_center {doc}

        Set the center of the ellipse.

        Parameters
        ----------
        xy : (float, float)
        

## Ellipse.get_center {doc}

        Return the center of the ellipse
        

## Circle {doc}

    A circle patch.
    

## Circle.__init__ {doc}

        Create true circle at center *xy* = (*x*, *y*) with given
        *radius*.  Unlike :class:`~matplotlib.patches.CirclePolygon`
        which is a polygonal approximation, this uses Bezier splines
        and is much closer to a scale-free circle.

        Valid kwargs are:
        %(Patch)s

        

## Circle.set_radius {doc}

        Set the radius of the circle

        Parameters
        ----------
        radius : float
        

## Circle.get_radius {doc}

        Return the radius of the circle
        

## Arc {doc}

    An elliptical arc, i.e. a segment of an ellipse.

    Due to internal optimizations, there are certain restrictions on using Arc:

    - The arc cannot be filled.

    - The arc must be used in an :class:`~.axes.Axes` instance---it can not be
      added directly to a `.Figure`---because it is optimized to only render
      the segments that are inside the axes bounding box with high resolution.
    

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

        theta1, theta2 : float, optional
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
            with the exception of *fill* and *facecolor* because filling is
            not supported.

        %(Patch)s

        

## Arc.draw {doc}

        Draw the arc to the given *renderer*.

        Notes
        -----
        Ellipses are normally drawn using an approximation that uses
        eight cubic Bezier splines.  The error of this approximation
        is 1.89818e-6, according to this unverified source:

          Lancaster, Don.  *Approximating a Circle or an Ellipse Using
          Four Bezier Cubic Splines.*

          http://www.tinaja.com/glib/ellipse4.pdf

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

        1. The points where the ellipse intersects the axes bounding
           box are located.  (This is done be performing an inverse
           transformation on the axes bbox such that it is relative
           to the unit circle -- this makes the intersection
           calculation much easier than doing rotated ellipse
           intersection directly).

           This uses the "line intersecting a circle" algorithm
           from:

               Vince, John.  *Geometry for Computer Graphics: Formulae,
               Examples & Proofs.*  London: Springer-Verlag, 2005.

        2. The angles of each of the intersection points are
           calculated.

        3. Proceeding counterclockwise starting in the positive
           x-direction, each of the visible arc-segments between the
           pairs of vertices are drawn using the Bezier arc
           approximation technique implemented in
           :meth:`matplotlib.path.Path.arc`.
        

## Arc.draw.theta_stretch {lead}
If the width and height of ellipse are not equal, take into account
stretching when calculating angles to draw between

## Arc.draw#assign:width, height {lead}
Get width and height in pixels

## Arc.draw.iter_circle_intersect_on_line#if:discrim == 0.0 {lead}
Single (tangential) intersection

## Arc.draw.iter_circle_intersect_on_line#if:discrim == 0.0/elif:discrim > 0.0/if:dy < 0.0 {lead}
The definition of "sign" here is different from
np.sign: we never want to get 0.0

## Arc.draw#assign:box_path~1 {lead}
Transforms the axes box_path so that it is relative to the unit
circle in the same way that it is relative to the desired
ellipse.

## Arc.draw#for:p0, p1 in zip(box_path.vertices[:-1], box_path.vertices[1:]) {lead}
For each of the point pairs, there is a line segment

## Arc.draw#for:p0, p1 in zip(box_path.vertices[:-1], box_path.vertices[1:])/for:x, y in iter_circle_intersect_on_line_seg(x0, y0, x1, y1)/assign:theta~2 {lead}
Convert radians to angles

## Arc.draw#assign:path_original {lead}
save original path

## Arc.draw#assign:self._path {lead}
restore original path

## bbox_artist {doc}

    This is a debug function to draw a rectangle around the bounding
    box returned by
    :meth:`~matplotlib.artist.Artist.get_window_extent` of an artist,
    to test whether the artist is returning the correct bbox.

    *props* is a dict of rectangle props with the additional property
    'pad' that sets the padding around the bbox in points.
    

## bbox_artist#assign:props {trail}
don't want to alter the pad externally

## draw_bbox {doc}

    This is a debug function to draw a rectangle around the bounding
    box returned by
    :meth:`~matplotlib.artist.Artist.get_window_extent` of an artist,
    to test whether the artist is returning the correct bbox.
    

## _pprint_table {doc}

    Given the list of list of strings, return a string of REST table format.
    

## _pprint_styles {doc}

    A helper function for the _Style class.  Given the dictionary of
    {stylename: styleclass}, return a formatted string listing all the
    styles. Used to update the documentation.
    

## _pprint_styles#for:name, cls in sorted(_styles.items())/call:_table.append {lead}
adding ``quotes`` since - and | have special meaning in reST

## _simpleprint_styles {doc}

    A helper function for the _Style class.  Given the dictionary of
    {stylename: styleclass}, return a string rep of the list of keys.
    Used to update the documentation.
    

## _Style {doc}

    A base class for the Styles. It is meant to be a container class,
    where actual styles are declared as subclass of it, and it
    provides some helper functions.
    

## _Style.__new__ {doc}

        return the instance of the subclass with the given style name.
        

## _Style.__new__#assign:_list {lead}
The "class" should have the _style_list attribute, which is a mapping
of style names to style classes.

## _Style.get_styles {doc}

        A class method which returns a dictionary of available styles.
        

## _Style.pprint_styles {doc}

        A class method which returns a string of the available styles.
        

## _Style.register {doc}

        Register a new style.
        

## _register_style {doc}
Class decorator that stashes a class in a (style) dictionary.

## BoxStyle {doc}

    :class:`BoxStyle` is a container class which defines several
    boxstyle classes, which are used for :class:`FancyBboxPatch`.

    A style object can be created as::

           BoxStyle.Round(pad=0.2)

    or::

           BoxStyle("Round", pad=0.2)

    or::

           BoxStyle("Round, pad=0.2")

    Following boxstyle classes are defined.

    %(AvailableBoxstyles)s

    An instance of any boxstyle class is an callable object,
    whose call signature is::

       __call__(self, x0, y0, width, height, mutation_size, aspect_ratio=1.)

    and returns a :class:`Path` instance. *x0*, *y0*, *width* and
    *height* specify the location and size of the box to be
    drawn. *mutation_scale* determines the overall size of the
    mutation (by which I mean the transformation of the rectangle to
    the fancy box).  *mutation_aspect* determines the aspect-ratio of
    the mutation.
    

## BoxStyle._Base {doc}

        :class:`BBoxTransmuterBase` and its derivatives are used to make a
        fancy box around a given rectangle. The :meth:`__call__` method
        returns the :class:`~matplotlib.path.Path` of the fancy box. This
        class is not an artist and actual drawing of the fancy box is done
        by the :class:`FancyBboxPatch` class.
        

## BoxStyle._Base.transmute {lead}
The derived classes are required to be able to be initialized
w/o arguments, i.e., all its argument (except self) must have
the default values.

## BoxStyle._Base.transmute {doc}

            The transmute method is a very core of the
            :class:`BboxTransmuter` class and must be overridden in the
            subclasses. It receives the location and size of the
            rectangle, and the mutation_size, with which the amount of
            padding and etc. will be scaled. It returns a
            :class:`~matplotlib.path.Path` instance.
            

## BoxStyle._Base.__call__ {doc}

            Given the location and size of the box, return the path of
            the box around it.

              - *x0*, *y0*, *width*, *height* : location and size of the box
              - *mutation_size* : a reference scale for the mutation.
              - *aspect_ratio* : aspect-ration for the mutation.
            

## BoxStyle._Base.__call__#param:aspect_ratio {post}
The __call__ method is a thin wrapper around the transmute method
and takes care of the aspect.

## BoxStyle._Base.__call__#if:aspect_ratio is not None/assign:y0, height {lead}
Squeeze the given height by the aspect_ratio

## BoxStyle._Base.__call__#if:aspect_ratio is not None/assign:path {lead}
call transmute method with squeezed height.

## BoxStyle._Base.__call__#if:aspect_ratio is not None/assign:vertices[:, 1] {lead}
Restore the height

## BoxStyle.Square {doc}

        A simple square box.
        

## BoxStyle.Square.__init__ {doc}

             *pad*
                amount of padding
            

## BoxStyle.Square.transmute#assign:width, height {lead}
width and height with padding added.

## BoxStyle.Square.transmute#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.Circle {doc}
A simple circle box.

## BoxStyle.Circle.__init__ {doc}

            Parameters
            ----------
            pad : float
                The amount of padding around the original box.
            

## BoxStyle.Circle.transmute#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.LArrow {doc}

        (left) Arrow Box
        

## BoxStyle.LArrow.transmute#assign:pad {lead}
padding

## BoxStyle.LArrow.transmute#assign:width, height {lead}
width and height with padding added.

## BoxStyle.LArrow.transmute#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.LArrow.transmute#assign:x0 {lead}
adjust x0.  1.4 <- sqrt(2)

## BoxStyle.LArrow.transmute#assign:cp/item:(x0 + dxx, y0 - dxx)/item:x0 + dxx {trail}
arrow

## BoxStyle.RArrow {doc}

        (right) Arrow Box
        

## BoxStyle.DArrow {doc}

        (Double) Arrow Box
        

## BoxStyle.DArrow#decorator:_register_style {post}
This source is copied from LArrow,
modified to add a right arrow to the bbox.

## BoxStyle.DArrow.transmute#assign:pad {lead}
padding

## BoxStyle.DArrow.transmute#assign:height {lead}
width and height with padding added.
The width is padded by the arrows, so we don't need to pad it.

## BoxStyle.DArrow.transmute#assign:x0, y0 {lead}
boundary of the padded box

## BoxStyle.DArrow.transmute#assign:x0 {lead}
adjust x0.  1.4 <- sqrt(2)

## BoxStyle.DArrow.transmute#assign:cp/item:(x0 + dxx, y0)~1/item:x0 + dxx {trail}
bot-segment

## BoxStyle.DArrow.transmute#assign:cp/item:(x1, y1 + dxx)/item:x1 {trail}
right-arrow

## BoxStyle.DArrow.transmute#assign:cp/item:(x1, y1)/item:x1 {trail}
top-segment

## BoxStyle.DArrow.transmute#assign:cp/item:(x0 + dxx, y0 - dxx)/item:x0 + dxx {trail}
left-arrow

## BoxStyle.DArrow.transmute#assign:cp/item:(x0 + dxx, y0)~2/item:x0 + dxx {trail}
close-poly

## BoxStyle.Round {doc}

        A box with round corners.
        

## BoxStyle.Round.__init__ {doc}

            *pad*
              amount of padding

            *rounding_size*
              rounding radius of corners. *pad* if None
            

## BoxStyle.Round.transmute#assign:pad {lead}
padding

## BoxStyle.Round.transmute#if:self.rounding_size {lead}
size of the rounding corner

## BoxStyle.Round.transmute#assign:cp {lead}
Round corners are implemented as quadratic Bezier, e.g.,
[(x0, y0-dr), (x0, y0), (x0+dr, y0)] for lower left corner.

## BoxStyle.Round4 {doc}

        Another box with round edges.
        

## BoxStyle.Round4.__init__ {doc}

            *pad*
              amount of padding

            *rounding_size*
              rounding size of edges. *pad* if None
            

## BoxStyle.Round4.transmute#assign:pad {lead}
padding

## BoxStyle.Round4.transmute#if:self.rounding_size {lead}
Rounding size; defaults to half of the padding.

## BoxStyle.Sawtooth {doc}

        A sawtooth box.
        

## BoxStyle.Sawtooth.__init__ {doc}

            *pad*
              amount of padding

            *tooth_size*
              size of the sawtooth. pad* if None
            

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:pad {lead}
padding

## BoxStyle.Sawtooth._get_sawtooth_vertices#if:self.tooth_size is None {lead}
size of sawtooth

## BoxStyle.Sawtooth._get_sawtooth_vertices#assign:dsx_n {lead}
the sizes of the vertical and horizontal sawtooth are
separately adjusted to fit the given box size.

## BoxStyle.Roundtooth {doc}
A rounded tooth box.

## BoxStyle.Roundtooth.__init__ {doc}

            *pad*
              amount of padding

            *tooth_size*
              size of the sawtooth. pad* if None
            

## BoxStyle.Roundtooth.transmute#assign:saw_vertices~2 {lead}
Add a trailing vertex to allow us to close the polygon correctly

## BoxStyle#if:__doc__ {trail}
__doc__ could be None if -OO optimization is enabled

## FancyBboxPatch {doc}

    A fancy box around a rectangle with lower left at *xy* = (*x*, *y*)
    with specified width and height.

    `.FancyBboxPatch` is similar to `.Rectangle`, but it draws a fancy box
    around the rectangle. The transformation of the rectangle box to the
    fancy box is delegated to the `.BoxTransmuterBase` and its derived classes.
    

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
            seprarated attributes (e.g. "Round, pad=0.2"). This string is
            passed to `.BoxStyle` to construct a `.BoxStyle` object. See
            there for a full documentation.

            The following box styles are available:

            %(AvailableBoxstyles)s

        mutation_scale : float, optional, default: 1
            Scaling factor applied to the attributes of the box style
            (e.g. pad or rounding_size).

        mutation_aspect : float, optional
            The height of the rectangle will be squeezed by this value before
            the mutation and the mutated box will be stretched by the inverse
            of it. For example, this allows different horizontal and vertical
            padding.

        Other Parameters
        ----------------
        **kwargs : `.Patch` properties

        %(Patch)s
        

## FancyBboxPatch.set_boxstyle {doc}

        Set the box style.

        *boxstyle* can be a string with boxstyle name with optional
        comma-separated attributes. Alternatively, the attrs can
        be provided as keywords::

            set_boxstyle("round,pad=0.2")
            set_boxstyle("round", pad=0.2)

        Old attrs simply are forgotten.

        Without argument (or with *boxstyle* = None), it returns
        available box styles.

        The following boxstyles are available:
        %(AvailableBoxstyles)s

        ACCEPTS: %(ListBoxstyles)s
        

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

## FancyBboxPatch.get_boxstyle {doc}
Return the boxstyle object.

## FancyBboxPatch.get_path {doc}
Return the mutated path of the rectangle.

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
Return the `.Bbox` of the rectangle.

## ConnectionStyle {doc}

    :class:`ConnectionStyle` is a container class which defines
    several connectionstyle classes, which is used to create a path
    between two points. These are mainly used with
    :class:`FancyArrowPatch`.

    A connectionstyle object can be either created as::

           ConnectionStyle.Arc3(rad=0.2)

    or::

           ConnectionStyle("Arc3", rad=0.2)

    or::

           ConnectionStyle("Arc3, rad=0.2")

    The following classes are defined

    %(AvailableConnectorstyles)s


    An instance of any connection style class is an callable object,
    whose call signature is::

        __call__(self, posA, posB,
                 patchA=None, patchB=None,
                 shrinkA=2., shrinkB=2.)

    and it returns a :class:`Path` instance. *posA* and *posB* are
    tuples of x,y coordinates of the two points to be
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
        

## ConnectionStyle._Base._clip {doc}

            Clip the path to the boundary of the patchA and patchB.
            The starting point of the path needed to be inside of the
            patchA and the end point inside the patch B. The *contains*
            methods of each patch object is utilized to test if the point
            is inside the path.
            

## ConnectionStyle._Base._shrink {doc}

            Shrink the path by fixed size (in points) with shrinkA and shrinkB.
            

## ConnectionStyle._Base.__call__ {doc}

            Calls the *connect* method to create a path between *posA*
             and *posB*. The path is clipped and shrunken.
            

## ConnectionStyle.Arc3 {doc}

        Creates a simple quadratic Bezier curve between two
        points. The curve is created so that the middle control point
        (C1) is located at the same distance from the start (C0) and
        end points(C2) and the distance of the C1 to the line
        connecting C0-C2 is *rad* times the distance of C0-C2.
        

## ConnectionStyle.Arc3.__init__ {doc}

            *rad*
              curvature of the curve.
            

## ConnectionStyle.Angle3 {doc}

        Creates a simple quadratic Bezier curve between two
        points. The middle control points is placed at the
        intersecting point of two lines which cross the start and
        end point, and have a slope of angleA and angleB, respectively.
        

## ConnectionStyle.Angle3.__init__ {doc}

            *angleA*
              starting angle of the path

            *angleB*
              ending angle of the path
            

## ConnectionStyle.Angle {doc}

        Creates a piecewise continuous quadratic Bezier path between
        two points. The path has a one passing-through point placed at
        the intersecting point of two lines which cross the start
        and end point, and have a slope of angleA and angleB, respectively.
        The connecting edges are rounded with *rad*.
        

## ConnectionStyle.Angle.__init__ {doc}

            *angleA*
              starting angle of the path

            *angleB*
              ending angle of the path

            *rad*
              rounding radius of the edge
            

## ConnectionStyle.Arc {doc}

        Creates a piecewise continuous quadratic Bezier path between
        two points. The path can have two passing-through points, a
        point placed at the distance of armA and angle of angleA from
        point A, another point with respect to point B. The edges are
        rounded with *rad*.
        

## ConnectionStyle.Arc.__init__ {doc}

            *angleA* :
              starting angle of the path

            *angleB* :
              ending angle of the path

            *armA* :
              length of the starting arm

            *armB* :
              length of the ending arm

            *rad* :
              rounding radius of the edges
            

## ConnectionStyle.Arc.connect#if:self.armA/assign:d~1 {lead}
x_armA, y_armB

## ConnectionStyle.Bar {doc}

        A line with *angle* between A and B with *armA* and
        *armB*. One of the arms is extended so that they are connected in
        a right angle. The length of armA is determined by (*armA*
        + *fraction* x AB distance). Same for armB.
        

## ConnectionStyle.Bar.__init__ {doc}

            Parameters
            ----------
            armA : float
                minimum length of armA

            armB : float
                minimum length of armB

            fraction : float
                a fraction of the distance between two points that
                will be added to armA and armB.

            angle : float or None
                angle of the connecting line (if None, parallel
                to A and B)
            

## ConnectionStyle.Bar.connect#if:self.angle is not None/assign:dx, dy {lead}
update

## _point_along_a_line {doc}

    find a point along a line connecting (x0, y0) -- (x1, y1) whose
    distance from (x0, y0) is d.
    

## ArrowStyle {doc}

    :class:`ArrowStyle` is a container class which defines several
    arrowstyle classes, which is used to create an arrow path along a
    given path. These are mainly used with :class:`FancyArrowPatch`.

    A arrowstyle object can be either created as::

           ArrowStyle.Fancy(head_length=.4, head_width=.4, tail_width=.4)

    or::

           ArrowStyle("Fancy", head_length=.4, head_width=.4, tail_width=.4)

    or::

           ArrowStyle("Fancy, head_length=.4, head_width=.4, tail_width=.4")

    The following classes are defined

    %(AvailableArrowstyles)s


    An instance of any arrow style class is a callable object,
    whose call signature is::

        __call__(self, path, mutation_size, linewidth, aspect_ratio=1.)

    and it returns a tuple of a :class:`Path` instance and a boolean
    value. *path* is a :class:`Path` instance along which the arrow
    will be drawn. *mutation_size* and *aspect_ratio* have the same
    meaning as in :class:`BoxStyle`. *linewidth* is a line width to be
    stroked. This is meant to be used to correct the location of the
    head so that it does not overshoot the destination point, but not all
    classes support it.
    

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

            Some ArrowStyle class only works with a simple quadratic Bezier
            curve (created with Arc3Connection or Angle3Connector). This static
            method is to check if the provided path is a simple quadratic
            Bezier curve and returns its control points if true.
            

## ArrowStyle._Base.transmute {doc}

            The transmute method is the very core of the ArrowStyle class and
            must be overridden in the subclasses. It receives the path object
            along which the arrow will be drawn, and the mutation_size, with
            which the arrow head etc. will be scaled. The linewidth may be
            used to adjust the path so that it does not pass beyond the given
            points. It returns a tuple of a Path instance and a boolean. The
            boolean value indicate whether the path can be filled or not. The
            return value can also be a list of paths and list of booleans of a
            same length.
            

## ArrowStyle._Base.__call__ {doc}

            The __call__ method is a thin wrapper around the transmute method
            and takes care of the aspect ratio.
            

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/assign:vertices, codes {lead}
Squeeze the given height by the aspect_ratio

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/assign:vertices[:, 1] {lead}
Squeeze the height

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/assign:path_mutated, fillable {lead}
call transmute method with squeezed height.

## ArrowStyle._Base.__call__#if:aspect_ratio is not None/if:np.iterable(fillable)/for:p in zip(path_mutated)/assign:v[:, 1] {lead}
Restore the height

## ArrowStyle._Curve {doc}

        A simple arrow which will work with any path instance. The
        returned path is simply concatenation of the original path + at
        most two paths representing the arrow head at the begin point and the
        at the end point. The arrow heads can be either open or closed.
        

## ArrowStyle._Curve.__init__ {doc}

            The arrows are drawn if *beginarrow* and/or *endarrow* are
            true. *head_length* and *head_width* determines the size
            of the arrow relative to the *mutation scale*.  The
            arrowhead at the begin (or end) is closed if fillbegin (or
            fillend) is True.
            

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

## ArrowStyle._Curve.transmute#assign:x0, y0 {lead}
begin arrow

## ArrowStyle._Curve.transmute#assign:has_begin_arrow {lead}
If there is no room for an arrow and a line, then skip the arrow

## ArrowStyle._Curve.transmute#assign:x2, y2 {lead}
end arrow

## ArrowStyle._Curve.transmute#assign:has_end_arrow {lead}
If there is no room for an arrow and a line, then skip the arrow

## ArrowStyle._Curve.transmute#assign:_path {lead}
This simple code will not work if ddx, ddy is greater than the
separation between vertices.

## ArrowStyle.Curve {doc}

        A simple curve without any arrow head.
        

## ArrowStyle.CurveA {doc}

        An arrow with a head at its begin point.
        

## ArrowStyle.CurveA.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle.CurveB {doc}

        An arrow with a head at its end point.
        

## ArrowStyle.CurveB.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle.CurveAB {doc}

        An arrow with heads both at the begin and the end point.
        

## ArrowStyle.CurveAB.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle.CurveFilledA {doc}

        An arrow with filled triangle head at the begin.
        

## ArrowStyle.CurveFilledA.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle.CurveFilledB {doc}

        An arrow with filled triangle head at the end.
        

## ArrowStyle.CurveFilledB.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle.CurveFilledAB {doc}

        An arrow with filled triangle heads at both ends.
        

## ArrowStyle.CurveFilledAB.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.2
                Width of the arrow head
            

## ArrowStyle._Bracket._get_bracket#import:matplotlib.bezier {lead}
arrow from x0, y0 to x1, y1

## ArrowStyle.BracketAB {doc}

        An arrow with a bracket(]) at both ends.
        

## ArrowStyle.BracketAB.__init__ {doc}

            Parameters
            ----------
            widthA : float, optional, default : 1.0
                Width of the bracket

            lengthA : float, optional, default : 0.2
                Length of the bracket

            angleA : float, optional, default : None
                Angle between the bracket and the line

            widthB : float, optional, default : 1.0
                Width of the bracket

            lengthB : float, optional, default : 0.2
                Length of the bracket

            angleB : float, optional, default : None
                Angle between the bracket and the line
            

## ArrowStyle.BracketA {doc}

        An arrow with a bracket(])  at its end.
        

## ArrowStyle.BracketA.__init__ {doc}

            Parameters
            ----------
            widthA : float, optional, default : 1.0
                Width of the bracket

            lengthA : float, optional, default : 0.2
                Length of the bracket

            angleA : float, optional, default : None
                Angle between the bracket and the line
            

## ArrowStyle.BracketB {doc}

        An arrow with a bracket([)  at its end.
        

## ArrowStyle.BracketB.__init__ {doc}

            Parameters
            ----------
            widthB : float, optional, default : 1.0
                Width of the bracket

            lengthB : float, optional, default : 0.2
                Length of the bracket

            angleB : float, optional, default : None
                Angle between the bracket and the line
            

## ArrowStyle.BarAB {doc}

        An arrow with a bar(|) at both ends.
        

## ArrowStyle.BarAB.__init__ {doc}

            Parameters
            ----------
            widthA : float, optional, default : 1.0
                Width of the bracket

            angleA : float, optional, default : None
                Angle between the bracket and the line

            widthB : float, optional, default : 1.0
                Width of the bracket

            angleB : float, optional, default : None
                Angle between the bracket and the line
            

## ArrowStyle.Simple {doc}

        A simple arrow. Only works with a quadratic Bezier curve.
        

## ArrowStyle.Simple.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.5
                Length of the arrow head

            head_width : float, optional, default : 0.5
                Width of the arrow head

            tail_width : float, optional, default : 0.2
                Width of the arrow tail
            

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

        A fancy arrow. Only works with a quadratic Bezier curve.
        

## ArrowStyle.Fancy.__init__ {doc}

            Parameters
            ----------
            head_length : float, optional, default : 0.4
                Length of the arrow head

            head_width : float, optional, default : 0.4
                Width of the arrow head

            tail_width : float, optional, default : 0.4
                Width of the arrow tail
            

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

        Wedge(?) shape. Only works with a quadratic Bezier curve.  The
        begin point has a width of the tail_width and the end point has a
        width of 0. At the middle, the width is shrink_factor*tail_width.
        

## ArrowStyle.Wedge.__init__ {doc}

            Parameters
            ----------
            tail_width : float, optional, default : 0.3
                Width of the tail

            shrink_factor : float, optional, default : 0.5
                Fraction of the arrow width at the middle point
            

## FancyArrowPatch {doc}

    A fancy arrow patch. It draws an arrow using the :class:`ArrowStyle`.

    The head and tail positions are fixed at the specified start and end points
    of the arrow, but the size and shape (in display coordinates) of the arrow
    does not change when the axis is moved or zoomed.
    

## FancyArrowPatch.__init__ {doc}

        If *posA* and *posB* are given, a path connecting two points is
        created according to *connectionstyle*. The path will be
        clipped with *patchA* and *patchB* and further shrunken by
        *shrinkA* and *shrinkB*. An arrow is drawn along this
        resulting path using the *arrowstyle* parameter.

        Alternatively if *path* is provided, an arrow is drawn along this path
        and *patchA*, *patchB*, *shrinkA*, and *shrinkB* are ignored.

        Parameters
        ----------

        posA, posB : None, tuple, optional (default: None)
            (x,y) coordinates of arrow tail and arrow head respectively.

        path : None, Path (default: None)
            :class:`matplotlib.path.Path` instance. If provided, an arrow is
            drawn along this path and *patchA*, *patchB*, *shrinkA*, and
            *shrinkB* are ignored.

        arrowstyle : str or ArrowStyle, optional (default: 'simple')
            Describes how the fancy arrow will be
            drawn. It can be string of the available arrowstyle names,
            with optional comma-separated attributes, or an
            :class:`ArrowStyle` instance. The optional attributes are meant to
            be scaled with the *mutation_scale*. The following arrow styles are
            available:

            %(AvailableArrowstyles)s

        arrow_transmuter
            Ignored

        connectionstyle : str, ConnectionStyle, or None, optional
        (default: 'arc3')
            Describes how *posA* and *posB* are connected. It can be an
            instance of the :class:`ConnectionStyle` class or a string of the
            connectionstyle name, with optional comma-separated attributes. The
            following connection styles are available:

            %(AvailableConnectorstyles)s

        connector
            Ignored

        patchA, patchB : None, Patch, optional (default: None)
            Head and tail patch respectively. :class:`matplotlib.patch.Patch`
            instance.

        shrinkA, shrinkB : scalar, optional (default: 2)
            Shrinking factor of the tail and head of the arrow respectively

        mutation_scale : scalar, optional (default: 1)
            Value with which attributes of *arrowstyle* (e.g., *head_length*)
            will be scaled.

        mutation_aspect : None, scalar, optional (default: None)
            The height of the rectangle will be squeezed by this value before
            the mutation and the mutated box will be stretched by the inverse
            of it.

        dpi_cor : scalar, optional (default: 1)
            dpi_cor is currently used for linewidth-related things and shrink
            factor. Mutation scale is affected by this.

        Notes
        -----
        Valid kwargs are:
        %(Patch)s
        

## FancyArrowPatch.set_dpi_cor {doc}

        dpi_cor is currently used for linewidth-related things and
        shrink factor. Mutation scale is affected by this.

        Parameters
        ----------
        dpi_cor : scalar
        

## FancyArrowPatch.get_dpi_cor {doc}

        dpi_cor is currently used for linewidth-related things and
        shrink factor. Mutation scale is affected by this.

        Returns
        -------
        dpi_cor : scalar
        

## FancyArrowPatch.set_positions {doc}

        Set the begin and end positions of the connecting path.

        Parameters
        ----------
        posA, posB : None, tuple
            (x,y) coordinates of arrow tail and arrow head respectively. If
            `None` use current value.
        

## FancyArrowPatch.set_patchA {doc}

        Set the tail patch.

        Parameters
        ----------
        patchA : Patch
            :class:`matplotlib.patch.Patch` instance.
        

## FancyArrowPatch.set_patchB {doc}

        Set the head patch.

        Parameters
        ----------
        patchB : Patch
            :class:`matplotlib.patch.Patch` instance.
        

## FancyArrowPatch.set_connectionstyle {doc}

        Set the connection style. Old attributes are forgotten.

        Parameters
        ----------
        connectionstyle : None, ConnectionStyle instance, or string
            Can be a string with connectionstyle name with
            optional comma-separated attributes, e.g.::

                set_connectionstyle("arc,angleA=0,armA=30,rad=10")

            Alternatively, the attributes can be provided as keywords, e.g.::

                set_connectionstyle("arc", angleA=0,armA=30,rad=10)

            Without any arguments (or with ``connectionstyle=None``), return
            available styles as a list of strings.
        

## FancyArrowPatch.get_connectionstyle {doc}

        Return the :class:`ConnectionStyle` instance.
        

## FancyArrowPatch.set_arrowstyle {doc}

        Set the arrow style. Old attributes are forgotten. Without arguments
        (or with ``arrowstyle=None``) returns available box styles as a list of
        strings.

        Parameters
        ----------
        arrowstyle : None, ArrowStyle, str, optional (default: None)
            Can be a string with arrowstyle name with optional comma-separated
            attributes, e.g.::

                set_arrowstyle("Fancy,head_length=0.2")

            Alternatively attributes can be provided as keywords, e.g.::

                set_arrowstyle("fancy", head_length=0.2)

        

## FancyArrowPatch.get_arrowstyle {doc}

        Return the arrowstyle object.
        

## FancyArrowPatch.set_mutation_scale {doc}

        Set the mutation scale.

        Parameters
        ----------
        scale : scalar
        

## FancyArrowPatch.get_mutation_scale {doc}

        Return the mutation scale.

        Returns
        -------
        scale : scalar
        

## FancyArrowPatch.set_mutation_aspect {doc}

        Set the aspect ratio of the bbox mutation.

        Parameters
        ----------
        aspect : scalar
        

## FancyArrowPatch.get_mutation_aspect {doc}

        Return the aspect ratio of the bbox mutation.
        

## FancyArrowPatch.get_path {doc}

        Return the path of the arrow in the data coordinates. Use
        get_path_in_displaycoord() method to retrieve the arrow path
        in display coordinates.
        

## FancyArrowPatch.get_path_in_displaycoord {doc}

        Return the mutated path of the arrow in display coordinates.
        

## FancyArrowPatch.get_path_in_displaycoord#return {lead}
if not fillable:
   self._fill = False

## FancyArrowPatch.draw#with:cbook._setattr_cm(self, _capstyle='round', _joinstyle='round'), self._bind_draw_path_function(renderer) {lead}
FancyArrowPatch has traditionally forced the capstyle and joinstyle.

## FancyArrowPatch.draw#with:cbook._setattr_cm(self, _capstyle='round', _joinstyle='round'), self._bind_draw_path_function(renderer)/call:self.set_dpi_cor {lead}
FIXME : dpi_cor is for the dpi-dependency of the linewidth. There
could be room for improvement.

## ConnectionPatch {doc}

    A :class:`~matplotlib.patches.ConnectionPatch` class is to make
    connecting lines between two points (possibly in different axes).
    

## ConnectionPatch.__init__ {doc}

        Connect point *xyA* in *coordsA* with point *xyB* in *coordsB*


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
        ?                any key for :class:`matplotlib.patches.PathPatch`
        ===============  ======================================================


        *coordsA* and *coordsB* are strings that indicate the
        coordinates of *xyA* and *xyB*.

        =================   ===================================================
        Property            Description
        =================   ===================================================
        'figure points'     points from the lower left corner of the figure
        'figure pixels'     pixels from the lower left corner of the figure
        'figure fraction'   0,0 is lower left of figure and 1,1 is upper, right
        'axes points'       points from lower left corner of axes
        'axes pixels'       pixels from lower left corner of axes
        'axes fraction'     0,1 is lower left of axes and 1,1 is upper right
        'data'              use the coordinate system of the object being
                            annotated (default)
        'offset points'     Specify an offset (in points) from the *xy* value

        'polar'             you can specify *theta*, *r* for the annotation,
                            even in cartesian plots.  Note that if you
                            are using a polar axes, you do not need
                            to specify polar for the coordinate
                            system since that is the native "data" coordinate
                            system.
        =================   ===================================================

        Alternatively they can be set to any valid
        `~matplotlib.transforms.Transform`.
        

## ConnectionPatch.xy1 {lead}
we'll draw ourself after the artist we annotate by default

## ConnectionPatch._annotation_clip {lead}
if True, draw annotation only if self.xy is inside the axes

## ConnectionPatch._get_xy {doc}

        calculate the pixel position of given point
        

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/assign:dx, dy~1 {lead}
convert the data point

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/if:self.xycoords == 'offset points' {lead}
prevent recursion

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/assign:dpi {lead}
convert the offset

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'offset points'/assign:x~2 {lead}
add the offset to the data point

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'figure points'/assign:dpi {lead}
points from the lower left corner of the figure

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'figure pixels'/assign:l, b, w, h {lead}
pixels from the lower left corner of the figure

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'figure fraction'/assign:trans {lead}
(0,0) is lower left, (1,1) is upper right of figure

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'axes points'/assign:dpi {lead}
points from the lower left corner of the axes

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'axes points'/return/item:x {post}
pixels from the lower left corner of the axes

## ConnectionPatch._get_xy#if:s == 'data'/elif:s == 'axes fraction'/assign:trans {lead}
(0,0) is lower left, (1,1) is upper right of axes

## ConnectionPatch.set_annotation_clip {doc}

        set *annotation_clip* attribute.

          * True: the annotation will only be drawn when self.xy is inside the
                   axes.
          * False: the annotation will always be drawn regardless of its
                    position.
          * None: the self.xy will be checked only if *xycoords* is "data"
        

## ConnectionPatch.get_annotation_clip {doc}

        Return *annotation_clip* attribute.
        See :meth:`set_annotation_clip` for the meaning of return values.
        

## ConnectionPatch.get_path_in_displaycoord {doc}

        Return the mutated path of the arrow in the display coord
        

## ConnectionPatch._check_xy {doc}
Check whether the annotation needs to be drawn.
