---
style: plain
---

## Polyhedron {doc}

    Represents the polyhedral symmetry group (PSG).

    Explanation
    ===========

    The PSG is one of the symmetry groups of the Platonic solids.
    There are three polyhedral groups: the tetrahedral group
    of order 12, the octahedral group of order 24, and the
    icosahedral group of order 60.

    All doctests have been given in the docstring of the
    constructor of the object.

    References
    ==========

    .. [1] http://mathworld.wolfram.com/PolyhedralGroup.html

    

## Polyhedron.__new__#assign:obj._corners/arg:corners {trail}
in order given

## Polyhedron.__new__#assign:obj._pgroup {lead}
use the identity permutation if none are given

## Polyhedron.cyclic_form {doc}
Return the indices of the corners in cyclic notation.

        The indices are given relative to the original position of corners.

        See Also
        ========

        corners, array_form
        

## Polyhedron.size {doc}

        Get the number of corners of the Polyhedron.
        

## Polyhedron.faces {doc}

        Get the faces of the Polyhedron.
        

## Polyhedron.pgroup {doc}

        Get the permutations of the Polyhedron.
        

## Polyhedron.rotate#if:not isinstance(perm, Perm)/assign:perm {post}
and we know it's valid

## _pgroup_calcs._pgroup_of_double#assign:fmap {lead}
the vertices of the double which sits inside a give polyhedron
can be found by tracking the faces of the outer polyhedron.
A map between face and the vertex of the double is made so that
after rotation the position of the vertices can be located

## _pgroup_calcs._pgroup_of_double#for:i, p in enumerate(pgroup)/assign:reorder~1 {lead}
reorder corners in the order they should appear when
enumerating the faces

## _pgroup_calcs._pgroup_of_double#for:i, p in enumerate(pgroup)/assign:reorder~2 {lead}
make them canonical

## _pgroup_calcs._pgroup_of_double#for:i, p in enumerate(pgroup)/call:new_pgroup.append {lead}
map face to vertex: the resulting list of vertices are the
permutation that we seek for the double

## _pgroup_calcs#assign:tetrahedron_faces/item:(0, 1, 2)/item:0 {trail}
upper 3

## _pgroup_calcs#assign:tetrahedron_faces/item:(1, 2, 3)/item:1 {trail}
bottom

## _pgroup_calcs#assign:_t_pgroup {lead}
cw from top


## _pgroup_calcs#assign:_t_pgroup/item:Perm([[1, 2, 3], [0]])/arg:[[1, 2, 3], [0]]/item:[1, 2, 3]/item:1 {trail}
cw from top

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 1, 2], [3]])/arg:[[0, 1, 2], [3]]/item:[0, 1, 2]/item:0 {trail}
cw from front face

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 3, 2], [1]])/arg:[[0, 3, 2], [1]]/item:[0, 3, 2]/item:0 {trail}
cw from back right face

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 3, 1], [2]])/arg:[[0, 3, 1], [2]]/item:[0, 3, 1]/item:0 {trail}
cw from back left face

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 1], [2, 3]])/arg:[[0, 1], [2, 3]]/item:[0, 1]/item:0 {trail}
through front left edge

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 2], [1, 3]])/arg:[[0, 2], [1, 3]]/item:[0, 2]/item:0 {trail}
through front right edge

## _pgroup_calcs#assign:_t_pgroup/item:Perm([[0, 3], [1, 2]])/arg:[[0, 3], [1, 2]]/item:[0, 3]/item:0 {trail}
through back edge

## _pgroup_calcs#assign:cube_faces/item:(0, 1, 2, 3)/item:0 {trail}
upper

## _pgroup_calcs#assign:cube_faces/item:(0, 1, 5, 4)/item:0 {trail}
middle 4

## _pgroup_calcs#assign:cube_faces/item:(4, 5, 6, 7)/item:4 {trail}
lower

## _pgroup_calcs#assign:_c_pgroup {lead~1}
U, D, F, B, L, R = up, down, front, back, left, right

## _pgroup_calcs#assign:_c_pgroup {lead~2}
cw from top, U

## _pgroup_calcs#assign:_c_pgroup {lead~3}
cw from F face

## _pgroup_calcs#assign:_c_pgroup {lead~4}
cw from R face

## _pgroup_calcs#assign:_c_pgroup {lead~5}
cw through UF edge

## _pgroup_calcs#assign:_c_pgroup {lead~6}
cw through UR edge

## _pgroup_calcs#assign:_c_pgroup {lead~7}
cw through UB edge

## _pgroup_calcs#assign:_c_pgroup {lead~8}
cw through UL edge

## _pgroup_calcs#assign:_c_pgroup {lead~9}
cw through FL edge

## _pgroup_calcs#assign:_c_pgroup {lead~10}
cw through FR edge

## _pgroup_calcs#assign:_c_pgroup {lead~11}
cw through UFL vertex

## _pgroup_calcs#assign:_c_pgroup {lead~12}
cw through UFR vertex

## _pgroup_calcs#assign:_c_pgroup {lead~13}
cw through UBR vertex

## _pgroup_calcs#assign:_c_pgroup {lead~14}
cw through UBL

## _pgroup_calcs#assign:octahedron_faces/item:(0, 1, 2)/item:0 {trail}
top 4

## _pgroup_calcs#assign:octahedron_faces/item:(1, 2, 5)/item:1 {trail}
bottom 4

## _pgroup_calcs#assign:dodecahedron_faces/item:(0, 1, 2, 3, 4)/item:0 {trail}
top

## _pgroup_calcs#assign:dodecahedron_faces/item:(0, 1, 6, 10, 5)/item:0 {trail}
upper 5

## _pgroup_calcs#assign:dodecahedron_faces/item:(7, 11, 17, 18, 12)/item:12 {trail}
lower 5

## _pgroup_calcs#assign:dodecahedron_faces/item:(15, 16, 17, 18, 19)/item:15 {trail}
bottom

## _pgroup_calcs#assign:_f0 {lead}
top face cw

## _pgroup_calcs#assign:_f1 {lead}
front face cw

## _pgroup_calcs#assign:_dodeca_pgroup {lead}
the strings below, like 0104 are shorthand for F0*F1*F0**4 and are
the remaining 4 face rotations, 15 edge permutations, and the
10 vertex rotations.

## tetrahedron {lead}
-----------------------------------------------------------------------
  Standard Polyhedron groups

  These are generated using _pgroup_calcs() above. However to save
  import time we encode them explicitly here.
-----------------------------------------------------------------------
