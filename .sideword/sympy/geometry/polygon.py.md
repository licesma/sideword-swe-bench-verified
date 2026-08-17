---
style: plain
---

## Polygon.__new__#if:n/if:len(args) == 2 {lead}
return a virtual polygon with n sides

## Polygon.__new__#if:n/if:len(args) == 2 {trail}
center, radius

## Polygon.__new__#if:n/if:len(args) == 2/elif:len(args) == 3 {trail}
center, radius, rotation

## Polygon.__new__#assign:nodup {lead}
remove consecutive duplicates

## Polygon.__new__#if:len(nodup) > 1 and nodup[-1] == nodup[0]/call:nodup.pop {trail}
last point was same as first

## Polygon.__new__#assign:i {lead}
remove collinear points

## Polygon.angles#assign:args {lead}
Determine orientation of points

## Polygon.second_moment_of_area#assign:I_xx_c {lead}
parallel axis theorem

## Polygon.section_modulus#if:point is None/assign:x_min, y_min, x_max, y_max {lead}
taking x and y as maximum distances from centroid

## Polygon.section_modulus#if:point is None/else/assign:y {lead}
taking x and y as distances of the given point from the centroid

## Polygon.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## Polygon.is_convex#assign:args {lead}
Determine orientation of points

## Polygon.is_convex#assign:sides {lead}
check for intersecting sides

## Polygon.is_convex#for:i, si in enumerate(sides)/for:j in range(1 if i == len(sides) - 1 else 0, i - 1) {lead}
exclude the sides connected to si

## Polygon.encloses_point#assign:lit {lead}
move to p, checking that the result is numeric

## Polygon.encloses_point#for:v in self.vertices/call:lit.append/arg:v - p {trail}
the difference is simplified

## Polygon.encloses_point#assign:args {lead}
polygon closure is assumed in the following test but Polygon removes duplicate pts so
the last point has to be added so all sides are computed. Using Polygon.sides is
not good since Segments are unordered.

## Polygon.cut_section#assign:a {lead}
considering equation of line to be `ax +by + c`

## Polygon.cut_section#assign:prev {lead}
prev is true when previous point is above the line

## Polygon.cut_section#for:point in points/assign:compare {lead}
when coefficient of y is 0, right side of the line is
considered

## Polygon.cut_section#for:point in points/if:compare > 0 {lead}
if point lies above line

## Polygon.cut_section#for:point in points/if:compare > 0/if:not prev/assign:edge {lead}
if previous point lies below the line, the intersection
point of the polygon egde and the line has to be included

## Polygon._svg {doc}
Returns SVG path element for the Polygon.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## Polygon.bisectors#call:pts.append/arg:pts[0] {trail}
close it

## RegularPolygon.__new__#if:n.is_Number/call:as_int/arg:n {trail}
let an error raise if necessary

## RegularPolygon.encloses_point#if:d >= self.radius/else/return {lead}
now enumerate the RegularPolygon like a general polygon.

## RegularPolygon.rotate#assign:r/arg:self {trail}
need a copy or else changes are in-place

## RegularPolygon.reflect#assign:l1 {lead}
calculate rotation about the new center
which will align the vertices

## RegularPolygon.reflect#return {lead}
change sign of radius as point traversal is reversed

## Triangle.__new__#assign:nodup {lead}
remove consecutive duplicates

## Triangle.__new__#if:len(nodup) > 1 and nodup[-1] == nodup[0]/call:nodup.pop {trail}
last point was same as first

## Triangle.__new__#assign:i {lead}
remove collinear points

## Triangle.is_similar#return {lead}
There's only 6 permutations, so write them out

## Triangle.bisectors#assign:s {lead}
use lines containing sides so containment check during
intersection calculation can be avoided, thus reducing
the processing time for calculating the bisectors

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
