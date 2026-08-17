---
style: numpy
---

## <module> {doc}

Support for plotting vector fields.

Presently this contains Quiver and Barb. Quiver plots an arrow in the
direction of the vector, with the size of the arrow related to the
magnitude of the vector.

Barbs are like quiver in that they point along a vector, but
the magnitude of the vector is given schematically by the presence of barbs
or flags on the barb.

This will also become a home for things such as standard
deviation ellipses, which can and will be derived very easily from
the Quiver code.


## QuiverKey {doc}
Labelled arrow for use as a quiver plot scale key.

## QuiverKey.__init__ {doc}

        Add a key to a quiver plot.

        The positioning of the key depends on *X*, *Y*, *coordinates*, and
        *labelpos*.  If *labelpos* is 'N' or 'S', *X*, *Y* give the position of
        the middle of the key arrow.  If *labelpos* is 'E', *X*, *Y* positions
        the head, and if *labelpos* is 'W', *X*, *Y* positions the tail; in
        either of these two cases, *X*, *Y* is somewhere in the middle of the
        arrow+label key object.

        Parameters
        ----------
        Q : `matplotlib.quiver.Quiver`
            A `.Quiver` object as returned by a call to `~.Axes.quiver()`.
        X, Y : float
            The location of the key.
        U : float
            The length of the key.
        label : str
            The key label (e.g., length and units of the key).
        angle : float, default: 0
            The angle of the key arrow, in degrees anti-clockwise from the
            x-axis.
        coordinates : {'axes', 'figure', 'data', 'inches'}, default: 'axes'
            Coordinate system and units for *X*, *Y*: 'axes' and 'figure' are
            normalized coordinate systems with (0, 0) in the lower left and
            (1, 1) in the upper right; 'data' are the axes data coordinates
            (used for the locations of the vectors in the quiver plot itself);
            'inches' is position in the figure in inches, with (0, 0) at the
            lower left corner.
        color : color
            Overrides face and edge colors from *Q*.
        labelpos : {'N', 'S', 'E', 'W'}
            Position the label above, below, to the right, to the left of the
            arrow, respectively.
        labelsep : float, default: 0.1
            Distance in inches between the arrow and the label.
        labelcolor : color, default: :rc:`text.color`
            Label color.
        fontproperties : dict, optional
            A dictionary with keyword arguments accepted by the
            `~matplotlib.font_manager.FontProperties` initializer:
            *family*, *style*, *variant*, *size*, *weight*.
        **kwargs
            Any additional keyword arguments are used to override vector
            properties taken from *Q*.
        

## QuiverKey._init#if:True {trail}
self._dpi_at_last_init != self.axes.figure.dpi

## QuiverKey._init#if:True/call:self._set_transform {post}
Hack: save and restore the Umask

## QuiverKey.contains#if:self.text.contains(mouseevent)[0] or self.vector.contains(mouseevent)[0] {lead}
Maybe the dictionary should allow one to
distinguish between a text hit and a vector hit.

## _parse_args {doc}

    Helper function to parse positional parameters for colored vector plots.

    This is currently used for Quiver and Barbs.

    Parameters
    ----------
    *args : list
        list of 2-5 arguments. Depending on their number they are parsed to::

            U, V
            U, V, C
            X, Y, U, V
            X, Y, U, V, C

    caller_name : str
        Name of the calling method (used in error messages).
    

## _parse_args#if:nargs == 2/assign:U, V {lead}
The use of atleast_1d allows for handling scalar arguments while also
keeping masked arrays

## _parse_args#return {lead}
Size validation for U, V, C is left to the set_UVC method.

## Quiver {doc}

    Specialized PolyCollection for arrows.

    The only API method is set_UVC(), which can be used
    to change the size, orientation, and color of the
    arrows; their locations are fixed when the class is
    instantiated.  Possibly this method will be useful
    in animations.

    Much of the work in this class is done in the draw()
    method so that as much information as possible is available
    about the plot.  In subsequent draw() calls, recalculation
    is limited to things that might have changed, so there
    should be no performance penalty from putting the calculations
    in the draw() method.
    

## Quiver.__init__ {doc}

        The constructor takes one required argument, an Axes
        instance, followed by the args and kwargs described
        by the following pyplot interface documentation:
        %s
        

## Quiver._axes {trail}
The attr actually set by the Artist.axes property.

## Quiver._init {doc}

        Initialization delayed until first draw;
        allow time for axes setup.
        

## Quiver._init#if:True {lead}
It seems that there are not enough event notifications
available to have this work on an as-needed basis at present.

## Quiver._init#if:True {trail}
self._dpi_at_last_init != self.axes.figure.dpi

## Quiver._init#if:True/if:self._dpi_at_last_init != self.axes.figure.dpi and self.scale is None {lead}
_make_verts sets self.scale if not already specified

## Quiver.set_UVC#assign:U {lead}
We need to ensure we have a copy, not a reference
to an array that might change before draw().

## Quiver._dots_per_unit {doc}
Return a scale factor for converting from units to pixels.

## Quiver._set_transform {doc}

        Set the PolyCollection transform to go
        from arrow width units to pixels.
        

## Quiver._trans_scale {trail}
pixels per arrow width unit

## Quiver._make_verts#if:str_angles == 'xy' and self.scale_units == 'xy'/assign:angles, lengths {lead}
Here eps is 1 so that if we get U, V by diffing
the X, Y arrays, the vectors will connect the
points, regardless of the axis scaling (including log).

## Quiver._make_verts#if:str_angles == 'xy' and self.scale_units == 'xy'/elif:str_angles == 'xy' or self.scale_units == 'xy'/assign:eps {lead}
Calculate eps based on the extents of the plot
so that we don't end up with roundoff error from
adding a small number to a large.

## Quiver._make_verts#if:self.scale is None/assign:scale {lead}
crude auto-scaling
scale is typical arrow length as a multiple of the arrow width

## Quiver._make_verts#assign:theta/arg:(-1, 1)/item:-1 {trail}
for broadcasting

## Quiver._make_verts#if:self.Umask is not ma.nomask/assign:XY[self.Umask] {post}
This might be handled more efficiently with nans, given
that nans will end up in the paths anyway.

## Quiver._h_arrows {doc}
Length is in arrow width units.

## Quiver._h_arrows#assign:minsh {lead}
It might be possible to streamline the code
and speed it up a bit by using complex (x, y)
instead of separate arrays; but any gain would be slight.

## Quiver._h_arrows#call:np.clip {lead}
This number is chosen based on when pixel values overflow in Agg
causing rendering errors
length = np.minimum(length, 2 ** 16)

## Quiver._h_arrows#assign:x~1 {lead}
x, y: normal horizontal arrow

## Quiver._h_arrows#assign:x0 {lead}
x0, y0: arrow without shaft, for short vectors

## Quiver._h_arrows#call:np.copyto~1 {lead}
Now select X0, Y0 if short, otherwise X, Y

## Quiver._h_arrows#if:self.pivot == 'middle'/elif:self.pivot == 'tip'/assign:X {lead}
numpy bug? using -= does not work here unless we multiply by a
float first, as with 'mid'.

## Quiver._h_arrows#if:tooshort.any()/assign:th {lead}
Use a heptagonal dot:

## Quiver._h_arrows#return {lead}
Mask handling is deferred to the caller, _make_verts.

## Barbs {doc}

    Specialized PolyCollection for barbs.

    The only API method is :meth:`set_UVC`, which can be used to
    change the size, orientation, and color of the arrows.  Locations
    are changed using the :meth:`set_offsets` collection method.
    Possibly this method will be useful in animations.

    There is one internal function :meth:`_find_tails` which finds
    exactly what should be put on the barb given the vector magnitude.
    From there :meth:`_make_barbs` is used to find the vertices of the
    polygon to represent the barb based on this information.
    

## Barbs.__init__#decorator:_docstring.interpd {lead}
This may be an abuse of polygons here to render what is essentially maybe
1 triangle and a series of lines.  It works fine as far as I can tell
however.

## Barbs.__init__ {doc}

        The constructor takes one required argument, an Axes
        instance, followed by the args and kwargs described
        by the following pyplot interface documentation:
        %(barbs_doc)s
        

## Barbs.__init__#if:None in (barbcolor, flagcolor) {lead}
Flagcolor and barbcolor provide convenience parameters for
setting the facecolor and edgecolor, respectively, of the barb
polygon.  We also work here to make the flag the same color as the
rest of the barb by default

## Barbs.__init__#if:None in (barbcolor, flagcolor)/if:flagcolor/else/call:kwargs.setdefault {lead}
Set to facecolor passed in or default to black

## Barbs.__init__#if:'linewidth' not in kwargs and 'lw' not in kwargs {lead}
Explicitly set a line width if we're not given one, otherwise
polygons are not outlined and we get no barbs

## Barbs.__init__#assign:x, y, u, v, c {lead}
Parse out the data arrays from the various configurations supported

## Barbs.__init__#assign:barb_size {lead}
Make a collection

## Barbs.__init__#assign:barb_size {trail}
Empirically determined

## Barbs._find_tails {doc}

        Find how many of each of the tail pieces is necessary.

        Parameters
        ----------
        mag : `~numpy.ndarray`
            Vector magnitudes; must be non-negative (and an actual ndarray).
        rounding : bool, default: True
            Whether to round or to truncate to the nearest half-barb.
        half, full, flag : float, defaults: 5, 10, 50
            Increments for a half-barb, a barb, and a flag.

        Returns
        -------
        n_flags, n_barbs : int array
            For each entry in *mag*, the number of flags and barbs.
        half_flag : bool array
            For each entry in *mag*, whether a half-barb is needed.
        empty_flag : bool array
            For each entry in *mag*, whether nothing is drawn.
        

## Barbs._find_tails#if:rounding {lead}
If rounding, round to the nearest multiple of half, the smallest
increment

## Barbs._make_barbs {doc}

        Create the wind barbs.

        Parameters
        ----------
        u, v
            Components of the vector in the x and y directions, respectively.

        nflags, nbarbs, half_barb, empty_flag
            Respectively, the number of flags, number of barbs, flag for
            half a barb, and flag for empty barb, ostensibly obtained from
            :meth:`_find_tails`.

        length
            The length of the barb staff in points.

        pivot : {"tip", "middle"} or number
            The point on the barb around which the entire barb should be
            rotated.  If a number, the start of the barb is shifted by that
            many points from the origin.

        sizes : dict
            Coefficients specifying the ratio of a given feature to the length
            of the barb. These features include:

            - *spacing*: space between features (flags, full/half barbs).
            - *height*: distance from shaft of top of a flag or full barb.
            - *width*: width of a flag, twice the width of a full barb.
            - *emptybarb*: radius of the circle used for low magnitudes.

        fill_empty : bool
            Whether the circle representing an empty barb should be filled or
            not (this changes the drawing of the polygon).

        flip : list of bool
            Whether the features should be flipped to the other side of the
            barb (useful for winds in the southern hemisphere).

        Returns
        -------
        list of arrays of vertices
            Polygon vertices for each of the wind barbs.  These polygons have
            been rotated to properly align with the vector direction.
        

## Barbs._make_barbs#assign:spacing {lead}
These control the spacing and size of barb elements relative to the
length of the shaft

## Barbs._make_barbs#assign:pivot_points {lead}
Controls y point where to pivot the barb.

## Barbs._make_barbs#assign:angles {lead}
Get the appropriate angle for the vector components.  The offset is
due to the way the barb is initially drawn, going down the y-axis.
This makes sense in a meteorological mode of thinking since there 0
degrees corresponds to north (the y-axis traditionally)

## Barbs._make_barbs#assign:circ {lead}
Used for low magnitude.  We just get the vertices, so if we make it
out here, it can be reused.  The center set here should put the
center of the circle at the location(offset), rather than at the
same point as the barb pivot; this seems more sensible.

## Barbs._make_barbs#if:fill_empty/else/assign:empty_barb {lead}
If we don't want the empty one filled, we make a degenerate
polygon that wraps back over itself

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/if:empty_flag[index] {lead}
If the vector magnitude is too weak to draw anything, plot an
empty circle instead

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/if:empty_flag[index]/call:barb_list.append {lead}
We can skip the transform since the circle has no preferred
orientation

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/assign:barb_height {lead}
Handle if this barb should be flipped

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/for:i in range(nflags[index]) {lead}
Add vertices for each flag

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/for:i in range(nflags[index])/if:offset != length {lead}
The spacing that works for the barbs is a little to much for
the flags, but this only occurs when we have more than 1
flag.

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/for:i in range(nbarbs[index]) {lead}
Add vertices for each barb.  These really are lines, but works
great adding 3 vertices that basically pull the polygon out and
back down the line

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/if:half_barb[index] {lead}
Add the vertices for half a barb, if needed

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/if:half_barb[index]/if:offset == length {lead}
If the half barb is the first on the staff, traditionally it
is offset from the end to make it easy to distinguish from a
barb with a full one

## Barbs._make_barbs#for:index, angle in np.ndenumerate(angles)/assign:poly_verts~2 {lead}
Rotate the barb according the angle. Making the barb first and
then rotating it made the math for drawing the barb really easy.
Also, the transform framework makes doing the rotation simple.

## Barbs.u {lead}
We need to ensure we have a copy, not a reference to an array that
might change before draw().

## Barbs.set_UVC#if:len(self.flip) == 1 {lead}
Flip needs to have the same number of entries as everything else.
Use broadcast_to to avoid a bloated array of identical values.
(can't rely on actual broadcasting)

## Barbs.set_UVC#assign:plot_barbs {lead}
Get the vertices for each of the barbs

## Barbs.set_UVC#if:C is not None~2 {lead}
Set the color array

## Barbs.set_UVC#assign:xy {lead}
Update the offsets in case the masked data changed

## Barbs.set_offsets {doc}

        Set the offsets for the barb polygons.  This saves the offsets passed
        in and masks them as appropriate for the existing U/V data.

        Parameters
        ----------
        xy : sequence of pairs of floats
        
