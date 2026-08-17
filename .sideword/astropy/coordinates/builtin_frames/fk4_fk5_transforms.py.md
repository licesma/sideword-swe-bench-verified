---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _B1950_TO_J2000_M {lead}
FK5 to/from FK4 ------------------->
B1950->J2000 matrix from Murray 1989 A&A 218,325 eqn 28

## _fk4_B_matrix {doc}

    This is a correction term in the FK4 transformations because FK4 is a
    rotating system - see Murray 89 eqn 29.
    

## _fk4_B_matrix#assign:T {lead}
Note this is *julian century*, not besselian

## _fk4_B_matrix#if:getattr(T, "shape", ())/assign:T.shape {lead}
Ensure we broadcast possibly arrays of times properly.

## fk4_no_e_to_fk5#decorator:frame_transform_graph.transform {lead}
This transformation can't be static because the observation date is needed.

## fk4_no_e_to_fk5#assign:B {lead}
Correction terms for FK4 being a rotating system

## fk4_no_e_to_fk5#assign:pmat1 {lead}
construct both precession matricies - if the equinoxes are B1950 and
J2000, these are just identity matricies

## fk5_to_fk4_no_e#decorator:frame_transform_graph.transform {lead}
This transformation can't be static because the observation date is needed.

## fk5_to_fk4_no_e#assign:B {lead}
Get transposed version of the rotating correction terms... so with the
transpose this takes us from FK5/J200 to FK4/B1950

## fk5_to_fk4_no_e#assign:pmat1 {lead}
construct both precession matricies - if the equinoxes are B1950 and
J2000, these are just identity matricies
