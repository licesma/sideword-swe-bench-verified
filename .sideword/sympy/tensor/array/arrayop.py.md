---
style: plain
---

## tensorproduct#assign:a, b {lead}
length of args is 2:

## tensorcontraction#assign:taken_dims {lead}
Verify contraction_axes:

## tensorcontraction#assign:remaining_indices {lead~1}
DEFINITION: by absolute position it is meant the position along the one
dimensional array containing all the tensor components.

## tensorcontraction#assign:remaining_indices {lead~2}
Possible future work on this module: move computation of absolute
positions to a class method.

## tensorcontraction#assign:remaining_indices {lead~3}
Determine absolute positions of the uncontracted indices:

## tensorcontraction#assign:summed_deltas {lead}
Determine absolute positions of the contracted indices:

## tensorcontraction#assign:contracted_array {lead}
Compute the contracted array:

1. external for loops on all uncontracted indices.
   Uncontracted indices are determined by the combinatorial product of
   the absolute positions of the remaining indices.
2. internal loop on all contracted indices.
   It sum the values of the absolute contracted index and the absolute
   uncontracted index for the external loop.

## permutedims#assign:iperm {lead}
Get the inverse permutation:
