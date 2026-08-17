---
style: plain
---

## dummy_sgs#if:sym is not None {lead}
exchange of contravariant and covariant indices

## dummy_sgs#for:j in dummies[:-3:2] {lead}
rename dummy indices

## _trace_S {doc}

    Return the representative h satisfying s[h[b]] == j

    If there is not such a representative return None
    

## _trace_D {doc}

    Return the representative h satisfying h[gj] == p_i

    If there is not such a representative return None
    

## _dumx_remove {doc}

    remove p0 from dumx
    

## double_coset_can_rep#assign:dsgsx {lead}
strong generating set for D

## double_coset_can_rep#assign:TAB {lead}
TAB = list of entries (s, d, h) where h = _af_rmuln(d,g,s)
for short, in the following d*g*s means _af_rmuln(d,g,s)

## double_coset_can_rep#for:i in range(size - 2)/if:all_metrics_with_sym {lead}
p1 = min(IMAGES) = min(Union D_p*h*deltab for h in TAB)

## double_coset_can_rep#for:i in range(size - 2)/for:ii in range(num_types) {lead}
compute the orbit of p_i

## double_coset_can_rep#for:i in range(size - 2)/for:ii in range(num_types)/if:p_i in dumx[ii]/if:sym[ii] is not None {lead}
the orbit is made by all the indices in dum[ii]

## double_coset_can_rep#for:i in range(size - 2)/for:ii in range(num_types)/if:p_i in dumx[ii]/if:sym[ii] is not None/else/assign:p_i_index {lead}
the orbit is made by all the even indices if p_i
is even, by all the odd indices if p_i is odd

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/assign:dg {lead}
NEXT = s*deltab1 intersection (d*g)**-1*deltap

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/for:j in NEXT {lead}
d, s satisfy
d*g*s*base[i-1] = p_{i-1}; using the stabilizers
d*g*s*S_{base[0],...,base[i-1]}*base[i-1] =
D_{p_0,...,p_{i-1}}*p_{i-1}
so that to find d1, s1 satisfying d1*g*s1*b = p_i
one can look for dx in D_{p_0,...,p_{i-1}} and
sx in S_{base[0],...,base[i-1]}
d1 = dx*d; s1 = s*sx
d1*g*s1*b = dx*d*g*s*sx*b = p_i

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/for:j in NEXT/if:testb/assign:s1 {lead}
solve s1*b = j with s1 = s*sx for some element sx
of the stabilizer of ..., base[i-1]
sx*b = s**-1*j; sx = _trace_S(s, j,...)
s1 = s*trace_S(s**-1*j,...)

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/for:j in NEXT/if:Dxtrav {lead}
assert s1[b] == j  # invariant
solve d1*g*j = p_i with d1 = dx*d for some element dg
of the stabilizer of ..., p_{i-1}
dx**-1*p_i = d*g*j; dx**-1 = trace_D(d*g*j,...)
d1 = trace_D(d*g*j,...)**-1*d
to save an inversion in the inner loop; notice we did
Dxtrav = [perm_af_invert(x) for x in Dxtrav] out of the loop

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/for:j in NEXT/assert:d1[dg[j]] == p_i {trail}
invariant

## double_coset_can_rep#for:i in range(size - 2)/while:TAB/for:j in NEXT/call:TAB1.append {lead}
assert h1[b] == p_i  # invariant

## double_coset_can_rep#for:i in range(size - 2)/call:TAB1.sort {lead}
if TAB contains equal permutations, keep only one of them;
if TAB contains equal permutations up to the sign, return 0

## double_coset_can_rep#for:i in range(size - 2)/assign:sgensx {lead}
stabilize the SGS

## canonical_free#for:i, transv in enumerate(transversals)/assign:s {lead}
find the element s in transversals[i] such that
_af_rmul(h, s) has its free elements with the lowest position in h

## canonicalize#for:base_i, gens_i, n_i, sym_i in v/if:not _is_minimal_bsgs(base_i, gens_i) {lead}
check that the BSGS is minimal;
this property is used in double_coset_can_rep;
if it is not minimal use canonicalize_naive

## canonicalize#assign:size1, sbase, sgens {lead}
slot symmetry of the tensor

## canonicalize#assign:g1 {lead}
g1 minimal tensor under slot symmetry

## canonicalize#assign:sign {lead}
save the sign of g1

## canonicalize#assign:start {lead}
the free indices are kept fixed.
Determine free_i, the list of slots of tensors which are fixed
since they are occupied by free indices, which are fixed.

## canonicalize#for:i, (base_i, gens_i, n_i, sym_i) in enumerate(v)/for:j in range(n_i) {lead}
for each component tensor get a list od fixed islots

## canonicalize#for:i, (base_i, gens_i, n_i, sym_i) in enumerate(v)/for:j in range(n_i)/assign:h {lead}
get the elements corresponding to the component tensor

## canonicalize#for:i, (base_i, gens_i, n_i, sym_i) in enumerate(v)/for:j in range(n_i)/for:k in free {lead}
get the positions of the fixed elements in h

## canonicalize#assign:size, sbase, sgens {lead}
BSGS of the tensor with fixed free indices
if tensor_gens fails in gens_product, use canonicalize_naive

## canonicalize#assign:pos_free {lead}
reduce the permutations getting rid of the free indices

## canonicalize#assign:g3 {lead}
lift to the case with the free indices

## get_transversals {doc}

    Return transversals for the group with BSGS base, gens
    

## tensor_gens._get_bsgs {doc}

        return the BSGS for G.pointwise_stabilizer(free_indices)
        

## tensor_gens#if:not base and list_free_indices.count([]) < 2 {lead}
if not base there is no slot symmetry for the component tensors
if list_free_indices.count([]) < 2 there is no commutation symmetry
so there is no resulting slot symmetry

## tensor_gens#if:any(list_free_indices) {lead}
if any(list_free_indices) one needs to compute the pointwise
stabilizer, so G is needed

## tensor_gens#assign:no_free {lead}
no_free list of lists of indices for component tensors without fixed
indices

## tensor_gens#if:sym is None or not no_free {lead}
if sym there are no commuting tensors stop here

## tensor_gens#assign:base_comm {lead}
if the component tensors have moinimal BSGS, so is their direct
product P; the slot symmetry group is S = P*C, where C is the group
to (anti)commute the component tensors with no free indices
a stabilizer has the property S_i = P_i*C_i;
the BSGS of P*C has SGS_P + SGS_C and the base is
the ordered union of the bases of P and C.
If P has minimal BSGS, so has S with this base.

## tensor_gens#for:i in base_comm {lead}
each base is ordered; order the union of the two bases
