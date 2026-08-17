---
style: plain
---

## rubik_cube_generators {doc}
Return the permutations of the 3x3 Rubik's cube, see
    http://www.gap-system.org/Doc/Examples/rubik.html
    

## rubik {doc}
Return permutations for an nxn Rubik's cube.

    Permutations returned are for rotation of each of the slice
    from the face up to the last face for each of the 3 sides (in this order):
    front, right and bottom. Hence, the first n - 1 permutations are for the
    slices from the front.
    

## rubik.getr {lead}
1-based reference to rows and columns in Matrix

## rubik.cw {lead}
motion of a single face

## rubik.fcw {lead}
motion of plane i from the F side;
fcw(0) moves the F face, fcw(1) moves the plane
just behind the front face, etc...

## rubik.FCW {lead}
motion of the entire cube from the F side

## rubik.UCW {lead}
motion of the entire cube from the U side

## rubik#assign:U, F, R, B, L, D {lead}
defining the permutations for the cube

## rubik#assign:faces {lead}
the faces are represented by nxn matrices

## rubik.perm {lead}
this will either return the value of the current permutation
(show != 1) or else append the permutation to the group, g

## rubik.perm#assign:p {lead}
add perm to the list of perms

## rubik#assign:g {trail}
container for the group's permutations

## rubik#assign:I/arg:range(6*n**2)/arg:6*n**2 {trail}
the identity permutation used for checking

## rubik#for:i in range(n - 1)~1 {lead~1}
define permutations corresponding to cw rotations of the planes
up TO the last plane from that direction; by not including the
last plane, the orientation of the cube is maintained.

## rubik#for:i in range(n - 1)~1 {lead~2}
F slices

## rubik#for:i in range(n - 1)~1/call:fccw/arg:i {trail}
restore

## rubik#call:UCW~1 {lead}
R slices
bring R to front

## rubik#for:i in range(n - 1)~2/call:UCCW {lead}
put it back in place

## rubik#for:i in range(n - 1)~2/call:perm {lead}
record

## rubik#for:i in range(n - 1)~2/call:UCW {lead}
restore
bring face to front

## rubik#call:UCCW~1 {lead}
restore

## rubik#call:FCW~1 {lead}
D slices
bring up bottom

## rubik#for:i in range(n - 1)~3/call:fcw {lead}
turn strip

## rubik#for:i in range(n - 1)~3/call:FCW~1 {lead}
put bottom back on the bottom

## rubik#for:i in range(n - 1)~3/call:perm {lead}
record

## rubik#for:i in range(n - 1)~3/call:FCW~2 {lead}
restore
bring up bottom

## rubik#for:i in range(n - 1)~3/call:fccw {lead}
turn strip

## rubik#call:FCW~2 {lead}
put bottom back on the bottom
