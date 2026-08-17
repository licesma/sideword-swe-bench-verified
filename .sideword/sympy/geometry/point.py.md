---
style: plain
---

## Point.__new__#assign:coords~1 {lead}
unpack into coords

## Point.__new__#if:isinstance(coords, Point) {lead}
check args and handle quickly handle Point instances

## Point.__new__#if:isinstance(coords, Point)/assign:evaluate {lead}
even if we're mutating the dimension of a point, we
don't reevaluate its coordinates

## Point.__new__#if:len(coords) == 0 and kwargs.get('dim', None) {lead}
A point where only `dim` is specified is initialized
to zeros.

## Point.__new__#assign:coords~3 {lead}
pad with zeros appropriately

## Point.__new__#if:evaluate {lead}
Turn any Floats into rationals and simplify
any expressions before we instantiate

## Point.__new__#if:len(coords) == 2 {lead}
return 2D or 3D instances

## Point.__new__#return {lead}
the general Point

## Point.__abs__ {doc}
Returns the distance between this point and the origin.

## Point.__div__ {doc}
Divide point's coordinates by a factor.

## Point.__neg__ {doc}
Negate the point.

## Point.__sub__ {doc}
Subtract two points, or subtract a factor from this point's
        coordinates.

## Point._normalize_dimension {doc}
Ensure that points have the same dimension.
        By default `on_morph='warn'` is passed to the
        `Point` constructor.

## Point._normalize_dimension#assign:dim~1 {lead}
if we have a built-in ambient dimension, use it

## Point._normalize_dimension#assign:dim~2 {lead}
override if we specified it

## Point._normalize_dimension#if:dim is None {lead}
if no dim was given, use the highest dimensional point

## Point.affine_rank {doc}
The affine rank of a set of points is the dimension
        of the smallest affine space containing all the points.
        For example, if the points lie on a line (and are not all
        the same) their affine rank is 1.  If the points lie on a plane
        but not a line, their affine rank is 2.  By convention, the empty
        set has affine rank -1.

## Point.affine_rank#assign:points~1 {lead}
make sure we're genuinely points
and translate every point to the origin

## Point.ambient_dimension {doc}
Number of components this point has.

## Point.are_coplanar#if:points[0].ambient_dimension == 2 {lead}
quick exit if we are in 2D

## Point.dot {doc}
Return dot product of self with another Point.

## Point.dot#if:not is_sequence(p)/assign:p/arg:p {trail}
raise the error via Point

## Point.equals {doc}
Returns whether the coordinates of self and other agree.

## Point.equals#if:not isinstance(other, Point) or len(self) != len(other) {lead}
a point is equal to another point if all its components are equal

## Point.is_concyclic#assign:mat {lead}
points are concyclic if they are coplanar and
there is a point c so that ||p_i-c|| == ||p_j-c|| for all
i and j.  Rearranging this equation gives us the following
condition: the matrix `mat` must not a pivot in the last
column.

## Point.is_nonzero {doc}
True if any coordinate is nonzero, False if every coordinate is zero,
        and None if it cannot be determined.

## Point.is_scalar_multiple {doc}
Returns whether each coordinate of `self` is a scalar
        multiple of the corresponding coordinate in point p.
        

## Point.is_scalar_multiple#if:s.ambient_dimension == 2 {lead}
2d points happen a lot, so optimize this function call

## Point.is_scalar_multiple#assign:m {lead}
if the vectors p1 and p2 are linearly dependent, then they must
be scalar multiples of each other

## Point.is_zero {doc}
True if every coordinate is zero, False if any coordinate is not zero,
        and None if it cannot be determined.

## Point.origin {doc}
A point of all zeros of the same ambient dimension
        as the current point

## Point.orthogonal_direction#if:self[0] == S.Zero {lead}
if a coordinate is zero, we can put a 1 there and zeros elsewhere

## Point.orthogonal_direction#return {lead}
if the first two coordinates aren't zero, we can create a non-zero
orthogonal vector by swapping them, negating one, and padding with zeros

## Point.unit {doc}
Return the Point that is in the same direction as `self`
        and a distance of 1 from the origin

## Point2D.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## Point2D.transform {doc}
Return the point after applying the transformation described
        by the 3x3 Matrix, ``matrix``.

        See Also
        ========
        geometry.entity.rotate
        geometry.entity.scale
        geometry.entity.translate
        

## Point2D.transform#try/except:AttributeError/assign:valid_matrix {lead}
We hit this block if matrix argument is not actually a Matrix.

## Point3D.transform {doc}
Return the point after applying the transformation described
        by the 4x4 Matrix, ``matrix``.

        See Also
        ========
        geometry.entity.rotate
        geometry.entity.scale
        geometry.entity.translate
        

## Point3D.transform#try/except:AttributeError/assign:valid_matrix {lead}
We hit this block if matrix argument is not actually a Matrix.
