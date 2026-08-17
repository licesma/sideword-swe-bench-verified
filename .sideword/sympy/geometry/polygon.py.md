---
style: plain
---

## Polygon.__new__#if:kwargs.get('n', 0)/if:len(args) == 2 {lead}
return a virtual polygon with n sides

## Polygon.__new__#if:kwargs.get('n', 0)/if:len(args) == 2 {trail}
center, radius

## Polygon.__new__#if:kwargs.get('n', 0)/if:len(args) == 2/elif:len(args) == 3 {trail}
center, radius, rotation

## Polygon.__new__#assign:nodup {lead}
remove consecutive duplicates

## Polygon.__new__#if:len(nodup) > 1 and nodup[-1] == nodup[0]/call:nodup.pop {trail}
last point was same as first

## Polygon.__new__#assign:got {lead}
remove collinear points unless they are shared points

## Polygon.__new__#try {lead}
reject polygons that have intersecting sides unless the
intersection is a shared point or a generalized intersection.
A self-intersecting polygon is easier to detect than a
random set of segments since only those sides that are not
part of the convex hull can possibly intersect with other
sides of the polygon...but for now we use the n**2 algorithm
and check if any side intersects with any preceding side,
excluding the ones it is connected to

## Polygon.__new__#if:not convex/for:i, si in enumerate(sides)/for:j in range(1 if i == len(sides) - 1 else 0, i - 1) {lead}
exclude the sides connected to si

## Polygon.__new__#if:not convex/for:i, si in enumerate(sides)/for:j in range(1 if i == len(sides) - 1 else 0, i - 1)/if:sj.p1 not in pts and sj.p2 not in pts/if:all(i.is_number for i in hit.args) {lead}
don't complain unless the intersection is definite;
if there are symbols present then the intersection
might not occur; this may not be necessary since if
the convex test passed, this will likely pass, too.
But we are about to raise an error anyway so it
won't matter too much.

## Polygon.angles#assign:args {lead}
Determine orientation of points

## Polygon.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## Polygon.is_convex#assign:args {lead}
Determine orientation of points

## Polygon.encloses_point#assign:lit {lead}
move to p, checking that the result is numeric

## Polygon.encloses_point#for:v in self.vertices/call:lit.append/arg:v - p {trail}
the difference is simplified

## Polygon.encloses_point#assign:args {lead}
polygon closure is assumed in the following test but Polygon removes duplicate pts so
the last point has to be added so all sides are computed. Using Polygon.sides is
not good since Segments are unordered.

## Polygon._svg {doc}
Returns SVG path element for the Polygon.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## Polygon.__eq__#assign:args {lead}
See if self can ever be traversed (cw or ccw) from any of its
vertices to match all points of o

## RegularPolygon.__new__#if:n.is_Number/call:as_int/arg:n {trail}
let an error raise if necessary

## RegularPolygon.encloses_point#if:d >= self.radius/else/return {lead}
now enumerate the RegularPolygon like a general polygon.

## RegularPolygon.rotate#assign:r/arg:self {trail}
need a copy or else changes are in-place

## RegularPolygon.reflect#assign:ang {lead}
see how much it must get spun at the new center

## Triangle.__new__#assign:nodup {lead}
remove consecutive duplicates

## Triangle.__new__#if:len(nodup) > 1 and nodup[-1] == nodup[0]/call:nodup.pop {trail}
last point was same as first

## Triangle.__new__#assign:i {lead}
remove collinear points

## Triangle.is_similar#return {lead}
There's only 6 permutations, so write them out

## rad {doc}
Return the radian value for the given degrees (pi = 180 degrees).

## deg {doc}
Return the degree value for the given radians (pi = 180 degrees).

## _asa {doc}
Return triangle having side with length l on the x-axis.

## _sss {doc}
Return triangle having side of length l1 on the x-axis.

## _sas {doc}
Return triangle having side with length l2 on the x-axis.
