---
style: plain
---

## <module> {doc}

======================
Triangular 3D surfaces
======================

Plot a 3D surface with a triangular mesh.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## radii {lead}
Make radii and angles spaces (radius r=0 omitted to eliminate duplication).

## x {lead}
Convert polar (radii, angles) coords to cartesian (x, y) coords.
(0, 0) is manually added at this stage,  so there will be no duplicate
points in the (x, y) plane.

## z {lead}
Compute z to make the pringle surface.
