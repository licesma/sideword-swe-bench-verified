---
style: plain
---

## <module> {doc}

Second quantization operators and states for bosons.

This follow the formulation of Fetter and Welecka, "Quantum Theory
of Many-Particle Systems."


## AntiSymmetricTensor._sortkey {doc}
Key for sorting of indices.

        particle < hole < general

        FIXME: This is a bottle-neck, can we do it faster?
        

## SqOperator {doc}

    Base class for Second Quantization operators.
    

## SqOperator.doit {doc}

        FIXME: hack to prevent crash further up...
        

## SqOperator.apply_operator {doc}

        Applies an operator to itself.
        

## CreateBoson {doc}

    Bosonic creation operator.
    

## AnnihilateFermion {doc}

    Fermionic annihilation operator.
    

## CreateFermion {doc}

    Fermionic creation operator.
    

## FockState {doc}

    Many particle Fock state with a sequence of occupation numbers.

    Anywhere you can have a FockState, you can also have S.Zero.
    All code must check for this!

    Base class to represent FockStates.
    

## FockState.__new__ {doc}

        occupations is a list with two possible meanings:

        - For bosons it is a list of occupation numbers.
          Element i is the number of particles in state i.

        - For fermions it is a list of occupied orbits.
          Element 0 is the state that was occupied first, element i
          is the i'th occupied state.
        

## BosonState {doc}

    Base class for FockStateBoson(Ket/Bra).
    

## FermionState {doc}

    Base class for FockStateFermion(Ket/Bra).
    

## FermionState._only_below_fermi {doc}

        Tests if given orbit is only below fermi surface.

        If nothing can be concluded we return a conservative False.
        

## FermionState._only_above_fermi {doc}

        Tests if given orbit is only above fermi surface.

        If fermi level has not been set we return True.
        If nothing can be concluded we return a conservative False.
        

## FermionState._remove_orbit {doc}

        Removes particle/fills hole in orbit i. No input tests performed here.
        

## FermionState._add_orbit {doc}

        Adds particle/creates hole in orbit i. No input tests performed here.
        

## FermionState._count_holes {doc}

        Returns the number of identified hole states in list.
        

## FockStateKet {doc}

    Representation of a ket.
    

## FockStateBra {doc}

    Representation of a bra.
    

## _apply_Mul {doc}

    Take a Mul instance with operators and apply them to states.

    Explanation
    ===========

    This method applies all operators with integer state labels
    to the actual states.  For symbolic state labels, nothing is done.
    When inner products of FockStates are encountered (like <a|b>),
    they are converted to instances of InnerProduct.

    This does not currently work on double inner products like,
    <a|b><c|d>.

    If the argument is not a Mul, it is simply returned as is.
    

## InnerProduct {doc}

    An unevaluated inner product between a bra and ket.

    Explanation
    ===========

    Currently this class just reduces things to a product of
    Kronecker Deltas.  In the future, we could introduce abstract
    states like ``|a>`` and ``|b>``, and leave the inner product unevaluated as
    ``<a|b>``.

    

## InnerProduct.bra {doc}
Returns the bra part of the state

## InnerProduct.ket {doc}
Returns the ket part of the state

## BosonicBasis {doc}

    Base class for a basis set of bosonic Fock states.
    

## Commutator.eval#assign:a {lead}

[A+B,C]  ->  [A,C] + [B,C]


## Commutator.eval#assign:ca, nca {lead}

[xA,yB]  ->  xy*[A,B]


## Commutator.eval#if:isinstance(a, BosonicOperator) and isinstance(b, BosonicOperator) {lead}

single second quantization operators


## Commutator.eval#if:a.sort_key() > b.sort_key() {lead}

Canonical ordering of arguments


## NO.__new__ {doc}

        Use anticommutation to get canonical form of operators.

        Explanation
        ===========

        Employ associativity of normal ordered product: {ab{cd}} = {abcd}
        but note that {ab}{cd} /= {abcd}.

        We also employ distributivity: {ab + cd} = {ab} + {cd}.

        Canonical form also implies expand() {ab(c+d)} = {abc} + {abd}.

        

## NO.__new__#assign:arg~1 {lead}
{ab + cd} = {ab} + {cd}

## NO.__new__#if:arg.is_Mul/assign:c_part, seq {lead}
take coefficient outside of normal ordering brackets

## NO.__new__#if:arg.is_Mul/assign:newseq {lead}
{ab{cd}} = {abcd}

## NO.__new__#if:arg.is_Mul/if:isinstance(seq[0], BosonicOperator) {lead}
We assume that the user don't mix B and F operators

## NO.__new__#if:arg.is_Mul/if:sign % 2/else/pass {trail}
since sign==0, no permutations was necessary

## NO.__new__#if:arg.is_Mul/if:coeff != S.One {lead}
if we couldn't do anything with Mul object, we just
mark it as normal ordered

## NO.__new__#return {lead}
if object was not Mul or Add, normal ordering does not apply

## NO._remove_brackets {doc}

        Returns the sorted string without normal order brackets.

        The returned string have the property that no nonzero
        contractions exist.
        

## NO._remove_brackets#assign:subslist {lead}
check if any creator is also an annihilator

## NO._remove_brackets#for:i in self.iter_q_creators()/if:self[i].is_q_annihilator/if:isinstance(self[i].state, Dummy) {lead}
only operators with a dummy index can be split in two terms

## NO._remove_brackets#for:i in self.iter_q_creators()/if:self[i].is_q_annihilator/if:isinstance(self[i].state, Dummy)/call:assume.pop~1 {lead}
create indices with fermi restriction

## NO._expand_operators {doc}

        Returns a sum of NO objects that contain no ambiguous q-operators.

        Explanation
        ===========

        If an index q has range both above and below fermi, the operator F(q)
        is ambiguous in the sense that it can be both a q-creator and a q-annihilator.
        If q is dummy, it is assumed to be a summation variable and this method
        rewrites it into a sum of NO terms with unambiguous operators:

        {Fd(p)*F(q)} = {Fd(a)*F(b)} + {Fd(a)*F(i)} + {Fd(j)*F(b)} -{F(i)*Fd(j)}

        where a,b are above and i,j are below fermi level.
        

## NO.get_subNO#assign:arg0 {trail}
it's a Mul by definition of how it's created

## contraction#if:isinstance(b, FermionicOperator) and isinstance(a, FermionicOperator)/return {lead}
vanish if 2xAnnihilator or 2xCreator

## contraction#if:isinstance(b, FermionicOperator) and isinstance(a, FermionicOperator)/else/assign:t {lead}
not fermion operators

## _sqkey {doc}
Generates key for canonical sorting of SQ operators.

## _sort_anticommuting_fermions {doc}
Sort fermionic operators to canonical order, assuming all pairs anticommute.

    Explanation
    ===========

    Uses a bidirectional bubble sort.  Items in string1 are not referenced
    so in principle they may be any comparable objects.   The sorting depends on the
    operators '>' and '=='.

    If the Pauli principle is violated, an exception is raised.

    Returns
    =======

    tuple (sorted_str, sign)

    sorted_str: list containing the sorted operators
    sign: int telling how many times the sign should be changed
          (if sign==0 the string was already sorted)
    

## evaluate_deltas#assign:accepted_functions {lead}
We treat Deltas only in mul objects
for general function objects we don't evaluate KroneckerDeltas in arguments,
but here we hard code exceptions to this rule

## evaluate_deltas#if:isinstance(e, accepted_functions)/elif:isinstance(e, Mul)/assign:deltas {lead}
find all occurrences of delta function and count each index present in
expression.

## evaluate_deltas#if:isinstance(e, accepted_functions)/elif:isinstance(e, Mul)/for:i in e.args/for:s in i.free_symbols/if:s in indices/else/assign:indices[s] {trail}
geek counting simplifies logic below

## evaluate_deltas#if:isinstance(e, accepted_functions)/elif:isinstance(e, Mul)/for:d in deltas/if:d.killable_index.is_Symbol and indices[d.killable_index] {lead}
If we do something, and there are more deltas, we should recurse
to treat the resulting expression properly

## evaluate_deltas#if:isinstance(e, accepted_functions)/else {lead}
nothing to do, maybe we hit a Symbol or a number

## substitute_dummies#if:new_indices {lead}
setup the replacing dummies

## substitute_dummies#assign:a {lead}
generate lists with the dummies we will insert

## substitute_dummies#for:term in terms/for:k, v in subsdict.items()/if:v in subsdict/if:subsdict[v] in subsdict {lead}
We check if the sequence of substitutions end quickly.  In
that case, we can avoid temporary symbols if we ensure the
correct substitution order.

## substitute_dummies#for:term in terms/for:k, v in subsdict.items()/if:v in subsdict/if:subsdict[v] in subsdict/assign:x {lead}
(x, y) -> (y, x),  we need a temporary variable

## substitute_dummies#for:term in terms/for:k, v in subsdict.items()/if:v in subsdict/if:subsdict[v] in subsdict/else/call:final_subs.insert {lead}
(x, y) -> (y, a),  x->y must be done last
but before temporary variables are resolved

## KeyPrinter {doc}
Printer for which only equal objects are equal in print

## _get_ordered_dummies {doc}
Returns all dummies in the mul sorted in canonical order.

    Explanation
    ===========

    The purpose of the canonical ordering is that dummies can be substituted
    consistently across terms with the result that equivalent terms can be
    simplified.

    It is not possible to determine if two terms are equivalent based solely on
    the dummy order.  However, a consistent substitution guided by the ordered
    dummies should lead to trivially (non-)equivalent terms, thereby revealing
    the equivalence.  This also means that if two terms have identical sequences of
    dummies, the (non-)equivalence should already be apparent.

    Strategy
    --------

    The canoncial order is given by an arbitrary sorting rule.  A sort key
    is determined for each dummy as a tuple that depends on all factors where
    the index is present.  The dummies are thereby sorted according to the
    contraction structure of the term, instead of sorting based solely on the
    dummy symbol itself.

    After all dummies in the term has been assigned a key, we check for identical
    keys, i.e. unorderable dummies.  If any are found, we call a specialized
    method, _determine_ambiguous(), that will determine a unique order based
    on recursive calls to _get_ordered_dummies().

    Key description
    ---------------

    A high level description of the sort key:

        1. Range of the dummy index
        2. Relation to external (non-dummy) indices
        3. Position of the index in the first factor
        4. Position of the index in the second factor

    The sort key is a tuple with the following components:

        1. A single character indicating the range of the dummy (above, below
           or general.)
        2. A list of strings with fully masked string representations of all
           factors where the dummy is present.  By masked, we mean that dummies
           are represented by a symbol to indicate either below fermi, above or
           general.  No other information is displayed about the dummies at
           this point.  The list is sorted stringwise.
        3. An integer number indicating the position of the index, in the first
           factor as sorted in 2.
        4. An integer number indicating the position of the index, in the second
           factor as sorted in 2.

    If a factor is either of type AntiSymmetricTensor or SqOperator, the index
    position in items 3 and 4 is indicated as 'upper' or 'lower' only.
    (Creation operators are considered upper and annihilation operators lower.)

    If the masked factors are identical, the two factors cannot be ordered
    unambiguously in item 2.  In this case, items 3, 4 are left out.  If several
    indices are contracted between the unorderable factors, it will be handled by
    _determine_ambiguous()


    

## _get_ordered_dummies#assign:args {lead}
setup dicts to avoid repeated calculations in key()

## _get_ordered_dummies._key#if:has_dups(all_masked) {lead}
dummies for which the ordering cannot be determined

## _get_ordered_dummies._key#if:has_dups(all_masked)/return/item:tuple(all_masked)/arg:all_masked {trail}
positions are ambiguous

## _get_ordered_dummies._key#assign:keydict {lead}
sort factors according to fully masked strings

## _get_ordered_dummies._key#for:fac in dumstruct/if:isinstance(fac, AntiSymmetricTensor)/else/assign:facpos {lead}
fallback to position in string representation

## _get_ordered_dummies#if:has_dups(iter(dumkey.values()))/assign:unordered~1 {lead}
We have ambiguities

## _determine_ambiguous#param:term {post}
We encountered a term for which the dummy substitution is ambiguous.
This happens for terms with 2 or more contractions between factors that
cannot be uniquely ordered independent of summation indices.  For
example:

Sum(p, q) v^{p, .}_{q, .}v^{q, .}_{p, .}

Assuming that the indices represented by . are dummies with the
same range, the factors cannot be ordered, and there is no
way to determine a consistent ordering of p and q.

The strategy employed here, is to relabel all unambiguous dummies with
non-dummy symbols and call _get_ordered_dummies again.  This procedure is
applied to the entire term so there is a possibility that
_determine_ambiguous() is called again from a deeper recursion level.

## _determine_ambiguous#assign:all_ambiguous {lead}
break recursion if there are no ordered dummies

## _determine_ambiguous#if:not all_ordered/assign:group {lead}
FIXME: If we arrive here, there are no ordered dummies. A method to
handle this needs to be implemented.  In order to return something
useful nevertheless, we choose arbitrarily the first dummy and
determine the rest from this one.  This method is dependent on the
actual dummy labels which violates an assumption for the
canonicalization procedure.  A better implementation is needed.

## _determine_ambiguous#for:group in ambiguous_groups {lead}
update ordered list with new information

## _SymbolFactory._set_counter {doc}

        Sets counter to value.
        

## _SymbolFactory._counter {doc}

        What counter is currently at.
        

## _SymbolFactory._next {doc}

        Generates the next symbols and increments counter by 1.
        

## _symbol_factory#arg:'_]"]_' {trail}
most certainly a unique label

## _get_contractions {doc}

    Returns Add-object with contracted terms.

    Uses recursion to find all contractions. -- Internal helper function --

    Will find nonzero contractions in string1 between indices given in
    leftrange and rightrange.

    

## _get_contractions#if:keep_only_fully_contracted and string1 {lead}
Should we store current level of contraction?

## _get_contractions#for:i in range(len(string1) - 1)/for:j in range(i + 1, len(string1))/if:c/assign:oplist {lead}

 Call next level of recursion
 ============================

We now need to find more contractions among operators

oplist = string1[:i]+ string1[i+1:j] + string1[j+1:]

To prevent overcounting, we don't allow contractions
we have already encountered. i.e. contractions between
      string1[:i] <---> string1[i+1:j]
and   string1[:i] <---> string1[j+1:].

This leaves the case:

## _get_contractions#for:i in range(len(string1) - 1)/if:keep_only_fully_contracted/break {trail}
next iteration over i leaves leftmost operator string1[0] uncontracted

## wicks#if:isinstance(e, NO) {lead}
check if we are already normally ordered

## wicks#assign:e~1 {lead}
break up any NO-objects, and evaluate commutators

## wicks#assign:e~2 {lead}
make sure we have only one term to consider

## wicks#if:isinstance(e, Mul) {lead}
For Mul-objects we can actually do something

## wicks#if:isinstance(e, Mul)/assign:c_part {lead}
we don't want to mess around with commuting part of Mul
so we factorize it out before starting recursion

## wicks#if:isinstance(e, Mul)/if:n == 0 {lead}
catch trivial cases

## wicks#if:isinstance(e, Mul)/if:n == 0/else {trail}
non-trivial

## wicks#if:isinstance(e, Mul)/if:n == 0/else/assign:result~1 {lead}
recursion over higher order contractions

## wicks#return {lead}
there was nothing to do

## PermutationOperator {doc}

    Represents the index permutation operator P(ij).

    P(ij)*f(i)*g(j) = f(i)*g(j) - f(j)*g(i)
    

## simplify_index_permutations._get_indices {doc}

        Collects indices recursively in predictable order.
        

## simplify_index_permutations._choose_one_to_keep#return {lead}
we keep the one where indices in ind are in order ind[0] < ind[1]

## simplify_index_permutations#if:isinstance(expr, Add)/for:P in permutation_operators/while:terms/if:permuted in terms | on_hold/else/assign:permuted1 {lead}
Some terms must get a second chance because the permuted
term may already have canonical dummy ordering.  Then
substitute_dummies() does nothing.  However, the other
term, if it exists, will be able to match with us.
