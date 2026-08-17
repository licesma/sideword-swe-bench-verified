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

## QuiverKey.__init__#assign:weak_self {lead}
try to prevent closure over the real self

## QuiverKey.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._initialized {trail}
simple brute force update

## QuiverKey.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._initialized {post}
works because _init is
called at the start of
draw.

## QuiverKey.text {lead}
boxprops = dict(facecolor='red')

## QuiverKey.text#arg:text {trail}
bbox=boxprops,

## QuiverKey.remove {doc}

        Overload the remove method
        

## QuiverKey.remove#call:martist.Artist.remove {lead}
pass the remove call up the stack

## QuiverKey._init#if:True {trail}
not self._initialized:

## QuiverKey._init#if:True/assign:_mask {lead}
Hack: save and restore the Umask

## QuiverKey.contains#if:self.text.contains(mouseevent)[0] or self.vector.contains(mouseevent)[0] {lead}
Maybe the dictionary should allow one to
distinguish between a text hit and a vector hit.

## _parse_args {lead}
This is a helper function that parses out the various combination of
arguments for doing colored vector plots.  Pulling it out here
allows both Quiver and Barbs to use it

## _parse_args#if:len(args) == 3 or len(args) == 5 {lead}
The use of atleast_1d allows for handling scalar arguments while also
keeping masked arrays

## _parse_args#if:len(args) == 2 {trail}
remaining after removing U,V,C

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
        

## Quiver.__init__#assign:weak_self {lead}
try to prevent closure over the real self

## Quiver.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._new_UV {trail}
vertices depend on width, span

## Quiver.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._new_UV {post}
which in turn depend on dpi

## Quiver.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._initialized {trail}
simple brute force update

## Quiver.__init__.on_dpi_change#if:self_weakref is not None/assign:self_weakref._initialized {post}
works because _init is
called at the start of
draw.

## Quiver.remove {doc}

        Overload the remove method
        

## Quiver.remove#call:self.ax.figure.callbacks.disconnect {lead}
disconnect the call back

## Quiver.remove#call:mcollections.PolyCollection.remove {lead}
pass the remove call up the stack

## Quiver._init {doc}

        Initialization delayed until first draw;
        allow time for axes setup.
        

## Quiver._init#if:True {lead}
It seems that there are not enough event notifications
available to have this work on an as-needed basis at present.

## Quiver._init#if:True {trail}
not self._initialized:

## Quiver._init#if:True/if:not self._initialized and self.scale is None {lead}
_make_verts sets self.scale if not already specified

## Quiver.set_UVC#assign:U {lead}
We need to ensure we have a copy, not a reference
to an array that might change before draw().

## Quiver._dots_per_unit {doc}

        Return a scale factor for converting from units to pixels
        

## Quiver._dots_per_unit#if:units in ('x', 'y', 'xy')/if:units == 'x'/else {trail}
'xy' is assumed

## Quiver._set_transform {doc}

        Sets the PolygonCollection transform to go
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
 length is in arrow width units 

## Quiver._h_arrows#assign:minsh {lead}
It might be possible to streamline the code
and speed it up a bit by using complex (x,y)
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

## Quiver._h_arrows#if:self.pivot == 'middle'/elif:self.pivot == 'tip'/assign:X {trail}
numpy bug? using -= does not

## Quiver._h_arrows#if:self.pivot == 'middle'/elif:self.pivot == 'tip'/assign:X {post}
work here unless we multiply
by a float first, as with 'mid'.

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
    

## Barbs.__init__#decorator:docstring.interpd {lead}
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

## Barbs.__init__#if:None in (barbcolor, flagcolor)/if:flagcolor/else/call:kw.setdefault {lead}
Set to facecolor passed in or default to black

## Barbs.__init__#if:'linewidth' not in kw and 'lw' not in kw {lead}
Explicitly set a line width if we're not given one, otherwise
polygons are not outlined and we get no barbs

## Barbs.__init__#assign:x, y, u, v, c {lead}
Parse out the data arrays from the various configurations supported

## Barbs.__init__#assign:barb_size {lead}
Make a collection

## Barbs.__init__#assign:barb_size {trail}
Empirically determined

## Barbs._find_tails {doc}

        Find how many of each of the tail pieces is necessary.  Flag
        specifies the increment for a flag, barb for a full barb, and half for
        half a barb. Mag should be the magnitude of a vector (i.e., >= 0).

        This returns a tuple of:

            (*number of flags*, *number of barbs*, *half_flag*, *empty_flag*)

        *half_flag* is a boolean whether half of a barb is needed,
        since there should only ever be one half on a given
        barb. *empty_flag* flag is an array of flags to easily tell if
        a barb is empty (too low to plot any barbs/flags.
        

## Barbs._find_tails#if:rounding {lead}
If rounding, round to the nearest multiple of half, the smallest
increment

## Barbs._make_barbs {doc}

        This function actually creates the wind barbs.  *u* and *v*
        are components of the vector in the *x* and *y* directions,
        respectively.

        *nflags*, *nbarbs*, and *half_barb*, empty_flag* are,
        *respectively, the number of flags, number of barbs, flag for
        *half a barb, and flag for empty barb, ostensibly obtained
        *from :meth:`_find_tails`.

        *length* is the length of the barb staff in points.

        *pivot* specifies the point on the barb around which the
        entire barb should be rotated.  Right now, valid options are
        'tip' and 'middle'. Can also be a number, which shifts the start
        of the barb that many points from the origin.

        *sizes* is a dictionary of coefficients specifying the ratio
        of a given feature to the length of the barb. These features
        include:

            - *spacing*: space between features (flags, full/half
               barbs)

            - *height*: distance from shaft of top of a flag or full
               barb

            - *width* - width of a flag, twice the width of a full barb

            - *emptybarb* - radius of the circle used for low
               magnitudes

        *fill_empty* specifies whether the circle representing an
        empty barb should be filled or not (this changes the drawing
        of the polygon).

        *flip* is a flag indicating whether the features should be flipped to
        the other side of the barb (useful for winds in the southern
        hemisphere).

        This function returns list of arrays of vertices, defining a polygon
        for each of the wind barbs.  These polygons have been rotated to
        properly align with the vector direction.
        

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
        
