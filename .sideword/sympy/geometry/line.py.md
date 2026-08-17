---
style: plain
---

## <module> {doc}
Line-like geometrical entities.

Contains
========
LinearEntity
Line
Ray
Segment
LinearEntity2D
Line2D
Ray2D
Segment2D
LinearEntity3D
Line3D
Ray3D
Segment3D



## LinearEntity {doc}
A base class for all linear entities (Line, Ray and Segment)
    in n-dimensional Euclidean space.

    Attributes
    ==========

    ambient_dimension
    direction
    length
    p1
    p2
    points

    Notes
    =====

    This is an abstract class and is not meant to be instantiated.

    See Also
    ========

    sympy.geometry.entity.GeometryEntity

    

## LinearEntity.__new__#if:p1 == p2/raise:ValueError {lead}
sometimes we return a single point if we are not given two unique
points. This is done in the specific subclass

## LinearEntity.__contains__ {doc}
Return a definitive answer or else raise an error if it cannot
        be determined that other is on the boundaries of self.

## LinearEntity._span_test {doc}
Test whether the point `other` lies in the positive span of `self`.
        A point x is 'in front' of a point y if x.dot(y) >= 0.  Return
        -1 if `other` is behind `self.p1`, 0 if `other` is `self.p1` and
        and 1 if `other` is in front of `self.p1`.

## LinearEntity.arbitrary_point#return {lead}
multiply on the right so the variable gets
combined with the coordinates of the point

## LinearEntity.contains {doc}
Subclasses should implement this method and should return
            True if other is on the boundaries of self;
            False if not on the boundaries of self;
            None if a determination cannot be made.

## LinearEntity.intersection.intersect_parallel_rays#if:ray1.direction.dot(ray2.direction) > 0/return {lead}
rays point in the same direction
so return the one that is "in front"

## LinearEntity.intersection.intersect_parallel_rays#if:ray1.direction.dot(ray2.direction) > 0/else/assign:st {lead}
rays point in opposite directions

## LinearEntity.intersection.intersect_parallel_ray_and_segment#if:st1 < 0 and st2 < 0/elif:st1 >= 0 {trail}
st2 < 0:

## LinearEntity.intersection.intersect_parallel_ray_and_segment#if:st1 < 0 and st2 < 0/else {trail}
st1 < 0 and st2 >= 0:

## LinearEntity.intersection.intersect_parallel_segments#if:seg1.direction.dot(seg2.direction) < 0 {lead}
direct the segments so they're oriented the same way

## LinearEntity.intersection.intersect_parallel_segments#if:seg1._span_test(seg2.p1) < 0 {lead}
order the segments so seg1 is "behind" seg2

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/assign:pts {lead}
break into cases based on whether
the lines are parallel, non-parallel intersecting, or skew

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/if:isinstance(self, Line) {lead}
we're collinear

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/assign:l1 {lead}
we're in the same plane

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/if:l1.direction.is_scalar_multiple(l2.direction) {lead}
check to see if we're parallel.  If we are, we can't
be intersecting, since the collinear case was already
handled

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/assign:m {lead}
find the intersection as if everything were lines
by solving the equation t*d + p1 == s*d' + p1'

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/assign:m_rref, pivots {lead}
we cannot use m.solve(v) because that only works for square matrices

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/if:len(pivots) != 2 {lead}
rank == 2 ensures we have 2 pivots, but let's check anyway

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/if:isinstance(self, Line) and isinstance(other, Line) {lead}
if both are lines, skip a containment check

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/if:not self.atoms(Float) and not other.atoms(Float)/return {lead}
if it can fail when there are no Floats then
maybe the following parametric check should be
done

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/elif:rank == 2/assign:t, u {lead}
floats may fail exact containment so check that the
arbitrary points, when  equal, both give a
non-negative parameter when the arbitrary point
coordinates are equated

## LinearEntity.intersection.ok#if:isinstance(l, Line)/return {lead}
p > -oo

## LinearEntity.intersection.ok#if:isinstance(l, Ray)/return {lead}
p >= 0

## LinearEntity.intersection.ok#if:isinstance(l, Segment)/return {lead}
0 <= p <= 1

## LinearEntity.intersection#if:other.is_Point/elif:isinstance(other, LinearEntity)/if:rank == 1/else/return {lead}
we're skew

## LinearEntity.perpendicular_segment#assign:p2, {lead}
The intersection should be unique, so unpack the singleton

## LinearEntity.projection#if:isinstance(other, Point)/elif:isinstance(other, LinearEntity)/if:p1 == p2 {lead}
test to see if we're degenerate

## LinearEntity.projection#if:isinstance(other, Point)/elif:isinstance(other, LinearEntity)/if:projected.is_FiniteSet and len(projected) == 1 {lead}
if we happen to have intersected in only a point, return that

## LinearEntity.projection#if:isinstance(other, Point)/elif:isinstance(other, LinearEntity)/if:projected.is_FiniteSet and len(projected) == 1/assign:a, {lead}
projected is a set of size 1, so unpack it in `a`

## LinearEntity.projection#if:isinstance(other, Point)/elif:isinstance(other, LinearEntity)/if:self.direction.dot(projected.direction) < 0 {lead}
order args so projection is in the same direction as self

## LinearEntity.bisectors#if:l1.p1.ambient_dimension != l2.p1.ambient_dimension {lead}
make sure dimensions match or else a warning will rise from
intersection calculation

## LinearEntity.bisectors#if:not point {lead}
Three cases: Lines may intersect in a point, may be equal or may not intersect.

## LinearEntity.bisectors#if:not point/else/if:isinstance(pt, Line)/return {lead}
Intersection is a line because both lines are coincident

## Line.equals {doc}
Returns True if self and other are the same mathematical entities

## Ray._svg {doc}
Returns SVG path element for the LinearEntity.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## Ray.contains#if:isinstance(other, Point)/if:Point.is_collinear(self.p1, self.p2, other)/return {lead}
if we're in the direction of the ray, our
direction vector dot the ray's direction vector
should be non-negative

## Ray.contains#return {lead}
No other known entity can be contained in a Ray

## Ray.equals {doc}
Returns True if self and other are the same mathematical entities

## Segment.contains#if:isinstance(other, Point)/if:Point.is_collinear(other, self.p1, self.p2)/if:isinstance(self, Segment2D)/assign:vert {lead}
if it is collinear and is in the bounding box of the
segment then it must be on the segment

## Segment.contains#if:isinstance(other, Point)/if:Point.is_collinear(other, self.p1, self.p2)/assign:d1, d2 {lead}
use the triangle inequality

## Segment.contains#if:isinstance(other, Point)/if:Point.is_collinear(other, self.p1, self.p2)/try {lead}
without the call to simplify, SymPy cannot tell that an expression
like (a+b)*(a/2+b/2) is always non-negative.  If it cannot be
determined, raise an Undecidable error

## Segment.contains#if:isinstance(other, Point)/if:Point.is_collinear(other, self.p1, self.p2)/try/return {lead}
the triangle inequality says that |d1|+|d2| >= |d| and is strict
only if other lies in the line segment

## Segment.equals {doc}
Returns True if self and other are the same mathematical entities

## LinearEntity2D {doc}
A base class for all linear entities (line, ray and segment)
    in a 2-dimensional Euclidean space.

    Attributes
    ==========

    p1
    p2
    coefficients
    slope
    points

    Notes
    =====

    This is an abstract class and is not meant to be instantiated.

    See Also
    ========

    sympy.geometry.entity.GeometryEntity

    

## LinearEntity2D.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## LinearEntity2D.perpendicular_line#return {lead}
any two lines in R^2 intersect, so blindly making
a line through p in an orthogonal direction will work
and is faster than finding the projection point as in 3D

## Line2D.__new__#if:pt is not None and slope is None/elif:slope is not None and pt is None/if:slope.is_finite is False/assign:dx {lead}
when infinite slope, don't change x

## Line2D.__new__#if:pt is not None and slope is None/elif:slope is not None and pt is None/if:slope.is_finite is False/else/assign:dx {lead}
go over 1 up slope

## Line2D.__new__#if:pt is not None and slope is None/elif:slope is not None and pt is None/assign:p2 {lead}
XXX avoiding simplification by adding to coords directly

## Line2D._svg {doc}
Returns SVG path element for the LinearEntity.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## Ray2D.__new__#if:pt is not None and angle is None/elif:angle is not None and pt is None/assign:angle {lead}
we need to know if the angle is an odd multiple of pi/2

## Ray2D.__new__#if:pt is not None and angle is None/elif:angle is not None and pt is None/if:not p2/assign:left/arg:1 < m {trail}
is it in quadrant 2 or 3?

## Ray2D.closing_angle#if:not all(isinstance(r, Ray2D) for r in (r1, r2))/raise:TypeError {lead}
although the direction property is defined for
all linear entities, only the Ray is truly a
directed object

## Segment2D._svg {doc}
Returns SVG path element for the LinearEntity.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## LinearEntity3D {doc}
An base class for all linear entities (line, ray and segment)
    in a 3-dimensional Euclidean space.

    Attributes
    ==========

    p1
    p2
    direction_ratio
    direction_cosine
    points

    Notes
    =====

    This is a base class and is not meant to be instantiated.
    

## LinearEntity3D.__new__#if:p1 == p2/raise:ValueError {lead}
if it makes sense to return a Point, handle in subclass

## Line3D.equation#for:i, e in enumerate(eqs) {lead}
eliminate k from equations by solving first eq with k for k
