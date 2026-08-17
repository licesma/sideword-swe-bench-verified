---
style: plain
---

## <module> {doc}
Predefined R^n manifolds together with common coord. systems.

Coordinate systems are predefined as well as the transformation laws between
them.

Coordinate functions can be accessed as attributes of the manifold (eg `R2.x`),
as attributes of the coordinate systems (eg `R2_r.x` and `R2_p.theta`), or by
using the usual `coord_sys.coord_function(index, name)` interface.


## R2 {lead}
\##############################################################################
R2
\##############################################################################

## R2_origin {lead}
Patch and coordinate systems.

## <module>#assign:x, y, r, theta {lead}
Connecting the coordinate charts.

## <module>#assign:R2.x, R2.y {lead}
Defining the basis coordinate functions and adding shortcuts for them to the
manifold and the patch.

## <module>#assign:R2.e_x, R2.e_y {lead}
Defining the basis vector fields and adding shortcuts for them to the
manifold and the patch.

## <module>#assign:R2.dx, R2.dy {lead}
Defining the basis oneform fields and adding shortcuts for them to the
manifold and the patch.

## R3 {lead}
\##############################################################################
R3
\##############################################################################

## R3_origin {lead}
Patch and coordinate systems.

## <module>#assign:x, y, z, rho, psi, r, theta, phi {lead}
Connecting the coordinate charts.

## <module>#call:R3_r.connect_to~1 {lead}
\# rectangular <-> cylindrical

## <module>#call:R3_r.connect_to~2 {lead}
\# rectangular <-> spherical

## <module>#call:R3_c.connect_to~2 {lead}
\# cylindrical <-> spherical

## <module>#assign:R3_r.x, R3_r.y, R3_r.z {lead}
Defining the basis coordinate functions.

## <module>#assign:R3_r.e_x, R3_r.e_y, R3_r.e_z {lead}
Defining the basis vector fields.

## <module>#assign:R3_r.dx, R3_r.dy, R3_r.dz {lead}
Defining the basis oneform fields.
