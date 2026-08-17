---
style: plain
---

## <module> {doc}
Geometrical Planes.

Contains
========
Plane



## Plane.arbitrary_point#if:x.is_zero and y.is_zero {lead}
x1, y1, z1 is a nonzero vector parallel to the plane

## Plane.arbitrary_point#assign:x2, y2, z2 {lead}
x2, y2, z2 is also parallel to the plane, and orthogonal to x1, y1, z1

## Plane.distance#assign:a {lead}
following code handles `Point3D`, `LinearEntity3D`, `Plane`

## Plane.intersection#if:isinstance(o, (LinearEntity, LinearEntity3D))/assign:p1, p2 {lead}
recast to 3D

## Plane.intersection#if:isinstance(o, (LinearEntity, LinearEntity3D))/if:o in self/else/assign:t {trail}
unnamed else it may clash with a symbol in o

## Plane.intersection#if:isinstance(o, (LinearEntity, LinearEntity3D))/if:o in self/else/assign:c {lead}
TODO: Replace solve with solveset, when this line is tested

## Plane.intersection#if:isinstance(o, (LinearEntity, LinearEntity3D))/if:o in self/else/if:not c/else/if:p not in o/return {trail}
e.g. a segment might not intersect a plane

## Plane.is_coplanar#if:isinstance(o, Point3D)/elif:isinstance(o, GeometryEntity) {trail}
XXX should only be handling 2D objects now

## Plane.perpendicular_plane#if:l in n {trail}
XXX should an error be raised instead?

## Plane.perpendicular_plane#if:l in n/assign:x, y, z {lead}
there are infinitely many perpendicular planes;

## Plane.perpendicular_plane#if:l in n/if:x == y == 0/assign:p3 {lead}
the z axis is the normal so pick a pt on the y-axis

## Plane.perpendicular_plane#if:l in n/if:x == y == 0/assign:p3/arg:0~1 {trail}
case 1

## Plane.perpendicular_plane#if:l in n/if:x == y == 0/else/assign:p3 {lead}
else pick a pt on the z axis

## Plane.perpendicular_plane#if:l in n/if:x == y == 0/else/assign:p3/arg:0~1 {trail}
case 2

## Plane.perpendicular_plane#if:l in n/if:p3 in l {lead}
in case that point is already given, move it a bit

## Plane.perpendicular_plane#if:l in n/if:p3 in l/assign:p3 {trail}
case 3

## Plane.perpendicular_plane#if:l in n/else/assign:p3 {trail}
case 4

## Plane.projection_line#if:a == b/return {lead}
projection does not imply intersection so for
this case (line parallel to plane's normal) we
return the projection point

## Plane.parameter_value#return {trail}
{t: tval} or {u: uval, v: vval}
