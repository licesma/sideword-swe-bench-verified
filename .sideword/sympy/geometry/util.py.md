---
style: plain
---

## <module> {doc}
Utility functions for geometrical entities.

Contains
========
intersection
convex_hull
closest_points
farthest_points
are_coplanar
are_similar



## find {doc}

    Checks whether the parameter 'x' is present in 'equation' or not.
    If it is present then it returns the passed parameter 'x' as a free
    symbol, else, it returns a ValueError.
    

## _ordered_points {doc}
Return the tuple of points sorted numerically according to args

## are_coplanar#import:sympy.geometry.plane/item:Plane {post}
XXX update tests for coverage

## are_coplanar#for:i in list(e) {lead}
first work with a Plane if present

## are_coplanar#if:all(isinstance(i, Point3D) for i in e)/assign:a, b {lead}
remove pts that are collinear with 2 pts

## are_coplanar#if:all(isinstance(i, Point3D) for i in e)/if:not e/else/assign:p {lead}
define a plane

## are_coplanar#if:all(isinstance(i, Point3D) for i in e)/else/for:i in e/if:isinstance(i, Point3D)/elif:isinstance(i, GeometryEntity) {trail}
XXX we should have a GeometryEntity3D class so we can tell the difference between 2D and 3D -- here we just want to deal with 2D objects; if new 3D objects are encountered that we didn't handle above, an error should be raised

## are_coplanar#if:all(isinstance(i, Point3D) for i in e)/else/for:i in e/if:isinstance(i, Point3D)/elif:isinstance(i, GeometryEntity)/for:p in i.args {lead}
all 2D objects have some Point that defines them; so convert those points to 3D pts by making z=0

## convex_hull#if:any(len(x) != 2 for x in p) {lead}
make sure all our points are of the same dimension

## convex_hull._orientation {doc}
Return positive if p-q-r are clockwise, neg if ccw, zero if
        collinear.

## convex_hull#assign:U {lead}
scan to find upper and lower convex hulls of a set of 2d points.

## farthest_points.rotatingCalipers#if:L is None/else/while:i < len(U) - 1 or j > 0/if:i == len(U) - 1 {lead}
if all the way through one side of hull, advance the other side

## farthest_points.rotatingCalipers#if:L is None/else/while:i < len(U) - 1 or j > 0/if:i == len(U) - 1/elif:(U[i+1].y - U[i].y) * (L[j].x - L[j-1].x) > (L[j].y - L[j-1].y) * (U[i+1].x - U[i].x) {lead}
still points left on both lists, compare slopes of next hull edges
being careful to avoid divide-by-zero in slope calculation

## intersection#assign:entities {lead}
entities may be an immutable tuple

## intersection#if:not pairwise/assign:res {lead}
find the intersection common to all objects

## intersection#assign:ans {lead}
find all pairwise intersections
