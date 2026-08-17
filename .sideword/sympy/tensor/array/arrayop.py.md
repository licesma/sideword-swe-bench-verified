---
style: plain
---

## tensorproduct#assign:a, b {lead}
length of args is 2:

## _util_contraction_diagonal#assign:taken_dims {lead}
Verify contraction_axes:

## _util_contraction_diagonal#assign:remaining_indices {lead~1}
DEFINITION: by absolute position it is meant the position along the one
dimensional array containing all the tensor components.

## _util_contraction_diagonal#assign:remaining_indices {lead~2}
Possible future work on this module: move computation of absolute
positions to a class method.

## _util_contraction_diagonal#assign:remaining_indices {lead~3}
Determine absolute positions of the uncontracted indices:

## _util_contraction_diagonal#assign:summed_deltas {lead}
Determine absolute positions of the contracted indices:

## tensorcontraction#assign:contracted_array {lead}
Compute the contracted array:

1. external for loops on all uncontracted indices.
   Uncontracted indices are determined by the combinatorial product of
   the absolute positions of the remaining indices.
2. internal loop on all contracted indices.
   It sums the values of the absolute contracted index and the absolute
   uncontracted index for the external loop.

## tensordiagonal#assign:diagonalized_array {lead}
Compute the diagonalized array:

1. external for loops on all undiagonalized indices.
   Undiagonalized indices are determined by the combinatorial product of
   the absolute positions of the remaining indices.
2. internal loop on all diagonal indices.
   It appends the values of the absolute diagonalized index and the absolute
   undiagonalized index for the external loop.

## permutedims#assign:iperm {lead}
Get the inverse permutation:
