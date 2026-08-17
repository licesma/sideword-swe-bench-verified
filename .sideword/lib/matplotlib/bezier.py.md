---
style: plain
---

## <module> {doc}

A module providing some utility functions regarding bezier path manipulation.


## get_intersection {lead}
some functions

## get_intersection {doc}

    Return the intersection between the line through (*cx1*, *cy1*) at angle
    *t1* and the line through (*cx2, cy2) at angle *t2*.
    

## get_intersection#assign:line1_rhs {lead}
line1 => sin_t1 * (x - cx1) - cos_t1 * (y - cy1) = 0.
line1 => sin_t1 * x + cos_t1 * y = sin_t1*cx1 - cos_t1*cy1

## get_intersection#assign:a, b {lead}
rhs matrix

## get_intersection#assign:a_, b_ {lead}
rhs_inverse

## get_normal_points {doc}

    For a line passing through (*cx*, *cy*) and having a angle *t*, return
    locations of the two points located along its perpendicular line at the
    distance of *length*.
    

## _de_casteljau1 {lead~1}
BEZIER routines

## _de_casteljau1 {lead~2}
subdividing bezier curve
http://www.cs.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/Bezier/bezier-sub.html

## split_de_casteljau {doc}

    Split a bezier segment defined by its control points *beta* into two
    separate segments divided at *t* and return their control points.
    

## find_bezier_t_intersecting_with_closedpath {doc}
 Find a parameter t0 and t1 of the given bezier path which
    bounds the intersecting points with a provided closed
    path(*inside_closedpath*). Search starts from *t0* and *t1* and it
    uses a simple bisecting algorithm therefore one of the end point
    must be inside the path while the other doesn't. The search stop
    when |t0-t1| gets smaller than the given tolerance.
    value for

    - bezier_point_at_t : a function which returns x, y coordinates at *t*

    - inside_closedpath : return True if the point is inside the path

    

## find_bezier_t_intersecting_with_closedpath#param:bezier_point_at_t {post}
inside_closedpath : function

## find_bezier_t_intersecting_with_closedpath#while:True/if:np.hypot(start[0] - end[0], start[1] - end[1]) < tolerance {lead}
return if the distance is smaller than the tolerance

## find_bezier_t_intersecting_with_closedpath#while:True/assign:middle_t {lead}
calculate the middle point

## BezierSegment {doc}

    A simple class of a 2-dimensional bezier segment
    

## BezierSegment._binom_coeff {lead}
Higher order bezier lines can be supported by simplying adding
corresponding values.

## BezierSegment.__init__ {doc}

        *control_points* : location of contol points. It needs have a
         shape of n * 2, where n is the order of the bezier line. 1<=
         n <= 3 is supported.
        

## BezierSegment.point_at_t {doc}
evaluate a point at t

## split_bezier_intersecting_with_closedpath {doc}

    bezier : control points of the bezier segment
    inside_closedpath : a function which returns true if the point is inside
                        the path
    

## find_r_to_boundary_of_closedpath {doc}

    Find a radius r (centered at *xy*) between *rmin* and *rmax* at
    which it intersect with the path.

    inside_closedpath : function
    cx, cy : center
    cos_t, sin_t : cosine and sine for the angle
    rmin, rmax :
    

## split_path_inout#decorator:cbook._rename_parameter {lead}
matplotlib specific

## split_path_inout {doc}
 divide a path into two segment at the point where inside(x, y)
    becomes False.
    

## split_path_inout#assign:begin_inside/arg:ctl_points[-2:] {trail}
true if begin point is inside

## get_cos_sin {lead}
quadratic bezier lines

## get_cos_sin#if:d == 0 {lead}
Account for divide by zero

## check_if_parallel {doc}
 returns
       * 1 if two lines are parallel in same direction
       * -1 if two lines are parallel in opposite direction
       * 0 otherwise
    

## get_parallels {doc}

    Given the quadratic bezier control points *bezier2*, returns
    control points of quadratic bezier lines roughly parallel to given
    one separated by *width*.
    

## get_parallels#assign:c1x, c1y {lead}
The parallel bezier lines are constructed by following ways.
 c1 and c2 are control points representing the begin and end of the
 bezier line.
 cm is the middle point

## get_parallels#if:parallel_test == -1/else/assign:cos_t1, sin_t1 {lead}
t1 and t2 is the angle between c1 and cm, cm, c2.  They are
also a angle of the tangential line of the path at c1 and c2

## get_parallels#assign:c1x_left, c1y_left, c1x_right, c1y_right {lead}
find c1_left, c1_right which are located along the lines
through c1 and perpendicular to the tangential lines of the
bezier path at a distance of width. Same thing for c2_left and
c2_right with respect to c2.

## get_parallels#if:parallel_test != 0 {lead}
find cm_left which is the intersecting point of a line through
c1_left with angle t1 and a line through c2_left with angle
t2. Same with cm_right.

## get_parallels#if:parallel_test != 0/assign:cmx_left, cmy_left {lead}
a special case for a straight line, i.e., angle between two
lines are smaller than some (arbitrary) value.

## get_parallels#assign:path_left {lead}
the parallel bezier lines are created with control points of
[c1_left, cm_left, c2_left] and [c1_right, cm_right, c2_right]

## find_control_points {doc}

    Find control points of the Bezier curve passing through (*c1x*, *c1y*),
    (*mmx*, *mmy*), and (*c2x*, *c2y*), at parametric values 0, 0.5, and 1.
    

## make_wedged_bezier2 {doc}

    Being similar to get_parallels, returns control points of two quadratic
    bezier lines having a width roughly parallel to given one separated by
    *width*.
    

## make_wedged_bezier2#assign:c1x, c1y {lead}
c1, cm, c2

## make_wedged_bezier2#assign:cos_t1, sin_t1 {lead}
t1 and t2 is the angle between c1 and cm, cm, c3.
They are also a angle of the tangential line of the path at c1 and c3

## make_wedged_bezier2#assign:c1x_left, c1y_left, c1x_right, c1y_right {lead}
find c1_left, c1_right which are located along the lines
through c1 and perpendicular to the tangential lines of the
bezier path at a distance of width. Same thing for c3_left and
c3_right with respect to c3.

## make_wedged_bezier2#assign:c12x, c12y {lead}
find c12, c23 and c123 which are middle points of c1-cm, cm-c3 and
c12-c23

## make_wedged_bezier2#assign:cos_t123, sin_t123 {lead}
tangential angle of c123 (angle between c12 and c23)

## make_path_regular {doc}

    If the :attr:`codes` attribute of `Path` *p* is None, return a copy of *p*
    with the :attr:`codes` set to (MOVETO, LINETO, LINETO, ..., LINETO);
    otherwise return *p* itself.
    

## concatenate_paths {doc}
Concatenate a list of paths into a single path.
