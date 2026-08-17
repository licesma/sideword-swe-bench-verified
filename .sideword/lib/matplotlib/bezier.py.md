---
style: numpy
---

## <module> {doc}

A module providing some utility functions regarding Bézier path manipulation.


## _comb#decorator:np.vectorize {lead}
same algorithm as 3.8's math.comb

## get_intersection {lead}
some functions

## get_intersection {doc}

    Return the intersection between the line through (*cx1*, *cy1*) at angle
    *t1* and the line through (*cx2*, *cy2*) at angle *t2*.
    

## get_intersection#assign:line1_rhs {lead}
line1 => sin_t1 * (x - cx1) - cos_t1 * (y - cy1) = 0.
line1 => sin_t1 * x + cos_t1 * y = sin_t1*cx1 - cos_t1*cy1

## get_intersection#assign:a, b {lead}
rhs matrix

## get_intersection#assign:a_, b_ {lead}
rhs_inverse

## get_normal_points {doc}

    For a line passing through (*cx*, *cy*) and having an angle *t*, return
    locations of the two points located along its perpendicular line at the
    distance of *length*.
    

## _de_casteljau1 {lead~1}
BEZIER routines

## _de_casteljau1 {lead~2}
subdividing bezier curve
http://www.cs.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/Bezier/bezier-sub.html

## split_de_casteljau {doc}

    Split a Bézier segment defined by its control points *beta* into two
    separate segments divided at *t* and return their control points.
    

## find_bezier_t_intersecting_with_closedpath {doc}

    Find the intersection of the Bézier curve with a closed path.

    The intersection point *t* is approximated by two parameters *t0*, *t1*
    such that *t0* <= *t* <= *t1*.

    Search starts from *t0* and *t1* and uses a simple bisecting algorithm
    therefore one of the end points must be inside the path while the other
    doesn't. The search stops when the distance of the points parametrized by
    *t0* and *t1* gets smaller than the given *tolerance*.

    Parameters
    ----------
    bezier_point_at_t : callable
        A function returning x, y coordinates of the Bézier at parameter *t*.
        It must have the signature::

            bezier_point_at_t(t: float) -> tuple[float, float]

    inside_closedpath : callable
        A function returning True if a given point (x, y) is inside the
        closed path. It must have the signature::

            inside_closedpath(point: tuple[float, float]) -> bool

    t0, t1 : float
        Start parameters for the search.

    tolerance : float
        Maximal allowed distance between the final points.

    Returns
    -------
    t0, t1 : float
        The Bézier path parameters.
    

## find_bezier_t_intersecting_with_closedpath#while:True/if:np.hypot(start[0] - end[0], start[1] - end[1]) < tolerance {lead}
return if the distance is smaller than the tolerance

## find_bezier_t_intersecting_with_closedpath#while:True/assign:middle_t {lead}
calculate the middle point

## BezierSegment {doc}

    A d-dimensional Bézier segment.

    Parameters
    ----------
    control_points : (N, d) array
        Location of the *N* control points.
    

## BezierSegment.__call__ {doc}

        Evaluate the Bézier curve at point(s) *t* in [0, 1].

        Parameters
        ----------
        t : (k,) array-like
            Points at which to evaluate the curve.

        Returns
        -------
        (k, d) array
            Value of the curve for each point in *t*.
        

## BezierSegment.point_at_t {doc}

        Evaluate the curve at a single point, returning a tuple of *d* floats.
        

## BezierSegment.control_points {doc}
The control points of the curve.

## BezierSegment.dimension {doc}
The dimension of the curve.

## BezierSegment.degree {doc}
Degree of the polynomial. One less the number of control points.

## BezierSegment.polynomial_coefficients {doc}

        The polynomial coefficients of the Bézier curve.

        .. warning:: Follows opposite convention from `numpy.polyval`.

        Returns
        -------
        (n+1, d) array
            Coefficients after expanding in polynomial basis, where :math:`n`
            is the degree of the Bézier curve and :math:`d` its dimension.
            These are the numbers (:math:`C_j`) such that the curve can be
            written :math:`\sum_{j=0}^n C_j t^j`.

        Notes
        -----
        The coefficients are calculated as

        .. math::

            {n \choose j} \sum_{i=0}^j (-1)^{i+j} {j \choose i} P_i

        where :math:`P_i` are the control points of the curve.
        

## BezierSegment.polynomial_coefficients#if:n > 10 {lead}
matplotlib uses n <= 4. overflow plausible starting around n = 15.

## BezierSegment.polynomial_coefficients#assign:i/arg:n+1 {trail}
_comb is non-zero for i <= j

## BezierSegment.polynomial_coefficients#assign:prefactor {trail}
j on axis 0, i on axis 1

## BezierSegment.polynomial_coefficients#return {trail}
j on axis 0, self.dimension on 1

## BezierSegment.axis_aligned_extrema {doc}

        Return the dimension and location of the curve's interior extrema.

        The extrema are the points along the curve where one of its partial
        derivatives is zero.

        Returns
        -------
        dims : array of int
            Index :math:`i` of the partial derivative which is zero at each
            interior extrema.
        dzeros : array of float
            Of same size as dims. The :math:`t` such that :math:`d/dx_i B(t) =
            0`
        

## split_bezier_intersecting_with_closedpath {doc}

    Split a Bézier curve into two at the intersection with a closed path.

    Parameters
    ----------
    bezier : (N, 2) array-like
        Control points of the Bézier segment. See `.BezierSegment`.
    inside_closedpath : callable
        A function returning True if a given point (x, y) is inside the
        closed path. See also `.find_bezier_t_intersecting_with_closedpath`.
    tolerance : float
        The tolerance for the intersection. See also
        `.find_bezier_t_intersecting_with_closedpath`.

    Returns
    -------
    left, right
        Lists of control points for the two Bézier segments.
    

## split_path_inout {lead}
matplotlib specific

## split_path_inout {doc}

    Divide a path into two segments at the point where ``inside(x, y)`` becomes
    False.
    

## split_path_inout#assign:begin_inside/arg:ctl_points[-2:] {trail}
true if begin point is inside

## inside_circle {doc}

    Return a function that checks whether a point is in a circle with center
    (*cx*, *cy*) and radius *r*.

    The returned function has the signature::

        f(xy: tuple[float, float]) -> bool
    

## get_cos_sin {lead}
quadratic Bezier lines

## get_cos_sin#if:d == 0 {lead}
Account for divide by zero

## check_if_parallel {doc}

    Check if two lines are parallel.

    Parameters
    ----------
    dx1, dy1, dx2, dy2 : float
        The gradients *dy*/*dx* of the two lines.
    tolerance : float
        The angular tolerance in radians up to which the lines are considered
        parallel.

    Returns
    -------
    is_parallel
        - 1 if two lines are parallel in same direction.
        - -1 if two lines are parallel in opposite direction.
        - False otherwise.
    

## get_parallels {doc}

    Given the quadratic Bézier control points *bezier2*, returns
    control points of quadratic Bézier lines roughly parallel to given
    one separated by *width*.
    

## get_parallels#assign:c1x, c1y {lead}
The parallel Bezier lines are constructed by following ways.
 c1 and c2 are control points representing the start and end of the
 Bezier line.
 cm is the middle point

## get_parallels#if:parallel_test == -1/else/assign:cos_t1, sin_t1 {lead}
t1 and t2 is the angle between c1 and cm, cm, c2.  They are
also an angle of the tangential line of the path at c1 and c2

## get_parallels#assign:c1x_left, c1y_left, c1x_right, c1y_right {lead}
find c1_left, c1_right which are located along the lines
through c1 and perpendicular to the tangential lines of the
Bezier path at a distance of width. Same thing for c2_left and
c2_right with respect to c2.

## get_parallels#try {lead}
find cm_left which is the intersecting point of a line through
c1_left with angle t1 and a line through c2_left with angle
t2. Same with cm_right.

## get_parallels#try/except:ValueError/assign:cmx_left, cmy_left {lead}
Special case straight lines, i.e., angle between two lines is
less than the threshold used by get_intersection (we don't use
check_if_parallel as the threshold is not the same).

## get_parallels#assign:path_left {lead}
the parallel Bezier lines are created with control points of
[c1_left, cm_left, c2_left] and [c1_right, cm_right, c2_right]

## find_control_points {doc}

    Find control points of the Bézier curve passing through (*c1x*, *c1y*),
    (*mmx*, *mmy*), and (*c2x*, *c2y*), at parametric values 0, 0.5, and 1.
    

## make_wedged_bezier2 {doc}

    Being similar to `get_parallels`, returns control points of two quadratic
    Bézier lines having a width roughly parallel to given one separated by
    *width*.
    

## make_wedged_bezier2#assign:c1x, c1y {lead}
c1, cm, c2

## make_wedged_bezier2#assign:cos_t1, sin_t1 {lead}
t1 and t2 is the angle between c1 and cm, cm, c3.
They are also an angle of the tangential line of the path at c1 and c3

## make_wedged_bezier2#assign:c1x_left, c1y_left, c1x_right, c1y_right {lead}
find c1_left, c1_right which are located along the lines
through c1 and perpendicular to the tangential lines of the
Bezier path at a distance of width. Same thing for c3_left and
c3_right with respect to c3.

## make_wedged_bezier2#assign:c12x, c12y {lead}
find c12, c23 and c123 which are middle points of c1-cm, cm-c3 and
c12-c23

## make_wedged_bezier2#assign:cos_t123, sin_t123 {lead}
tangential angle of c123 (angle between c12 and c23)
