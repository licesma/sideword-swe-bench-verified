---
style: plain
---

## <module> {doc}

Boolean algebra module for SymPy


## Boolean {doc}
A boolean object is an object for which logic operations make sense.

## Boolean.__invert__ {doc}
Overloading for ~

## Boolean.to_nnf#return {lead}
override where necessary

## BooleanAtom {doc}

    Base class of BooleanTrue and BooleanFalse.
    

## BooleanAtom._op_priority {trail}
higher than Expr

## BooleanAtom.__lt__ {lead}
/// drop when Py2 is no longer supported

## BooleanAtom.__ge__ {post}
\\\

## <module>#assign:S.true {lead}
We want S.true and S.false to work, rather than S.BooleanTrue and
S.BooleanFalse, but making the class and instance names the same causes some
major issues (like the inability to import the class directly from this
file).

## BooleanFunction {doc}
Boolean function is a function that lives in a boolean space
    It is used as base class for And, Or, Not, etc.
    

## BooleanFunction.diff {lead}
the diff method below is copied from Expr class

## BooleanFunction._eval_derivative#if:x in self.binary_symbols/elif:x in self.free_symbols/pass {lead}
not implemented, see https://www.encyclopediaofmath.org/
index.php/Boolean_differential_calculus

## BooleanFunction._apply_patternbased_simplification {doc}

        Replace patterns of Relational

        Parameters
        ==========

        rv : Expr
            Boolean expression

        patterns : tuple
            Tuple of tuples, with (pattern to simplify, simplified pattern)

        measure : function
            Simplification measure

        dominatingvalue : boolean or None
            The dominating value for the function of consideration.
            For example, for And S.false is dominating. As soon as one
            expression is S.false in And, the whole expression is S.false.

        replacementvalue : boolean or None, optional
            The resulting value for the whole expression if one argument
            evaluates to dominatingvalue.
            For example, for Nand S.false is dominating, but in this case
            the resulting value is S.true. Default is None. If replacementvalue
            is None and dominatingvalue is not None,
            replacementvalue = dominatingvalue

        

## BooleanFunction._apply_patternbased_simplification#assign:changed {lead}
Use replacement patterns for Relationals

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/assign:Rel {lead}
Sort based on ordered

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/assign:results {lead}
Create a list of possible replacements

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2) {lead}
Try all combinations

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/assign:oldexpr~1 {lead}
use SymPy matching

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/assign:oldexpr~2 {lead}
Try reversing first relational
This and the rest should not be required with a better
canonical

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/assign:oldexpr~3 {lead}
Try reversing second relational

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/assign:oldexpr~4 {lead}
Try reversing both relationals

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/if:res/for:tmpres, oldexpr in res/assign:np {lead}
we have a matching, compute replacement

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/if:res/for:tmpres, oldexpr in res/if:np == dominatingvalue/return {lead}
if dominatingvalue, the whole expression
will be replacementvalue

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE) {lead}
add replacement

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(Rel), 2)/for:k, (pattern, simp) in enumerate(patterns)/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE)/assign:costsaving {lead}
We only want to use ITE replacements if
they simplify to a relational

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/if:results/assign:results {lead}
Sort results based on complexity

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/if:results/assign:cost, replacement {lead}
Replace the one providing most simplification

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/if:results/del:Rel[j] {lead}
Remove the old relationals

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/if:results/if:dominatingvalue is None or newrel != ~dominatingvalue/call:Rel.append {lead}
Insert the new one (no need to insert a value that will
not affect the result)

## BooleanFunction._apply_patternbased_simplification#while:changed and len(Rel) >= 2/if:results/assign:changed {lead}
We did change something so try again

## And._eval_subs#for:i in self.args/try/except:TypeError/if:bad is None {lead}
store TypeError

## And._eval_subs#if:bad is not None/call:bad.subs {lead}
let it raise

## And._eval_simplify#assign:rv~1 {lead}
standard simplify

## And._eval_simplify#assign:Rel, nonRel {lead}
simplify args that are equalities involving
symbols so x == 0 & x == y -> x==0 & y == 0

## And._eval_simplify#if:eqs/assign:sifted {lead}
group by length of free symbols

## Or._eval_subs#for:i in self.args/try/except:TypeError/if:bad is None {lead}
store TypeError

## Or._eval_subs#if:bad is not None/call:bad.subs {lead}
let it raise

## Or._eval_simplify#assign:rv {lead}
standard simplify

## Or.to_anf#assign:args~3/arg:args {trail}
powerset

## Not.eval#if:isinstance(arg, Equality) {lead}
Simplify Relational objects.

## Xor.__new__#assign:odd {trail}
is number of complimentary pairs odd? start 0 -> False

## Xor.args#decorator:property {lead}
XXX: This should be cached on the object rather than using cacheit
Maybe it can be computed in __new__?

## Xor._eval_simplify#assign:rv {lead}
as standard simplify uses simplify_logic which writes things as
And and Or, we only simplify the partial expressions before using
patterns

## Xor._eval_simplify#if:not isinstance(rv, Xor) {trail}
This shouldn't really happen here

## Equivalent.__new__#for:x in args/if:isinstance(x, Number) or x in [True, False] {trail}
Includes 0, 1

## Equivalent.args#decorator:property {lead}
XXX: This should be cached on the object rather than using cacheit
Maybe it can be computed in __new__?

## ITE.__new__#if:isinstance(a, (Eq, Ne)) {lead}
check use of binary symbols

## ITE.__new__#if:isinstance(a, (Eq, Ne))/assign:b, c {lead}
in this context, we can evaluate the Eq/Ne
if one arg is a binary symbol and the other
is true/false

## ITE.__new__#if:isinstance(a, (Eq, Ne))/if:len(set(a.args) - bin) == 1/assign:_a {lead}
one arg is a binary_symbols

## ITE.__new__#if:isinstance(a, (Eq, Ne))/if:len(set(a.args) - bin) == 1/if:a.lhs is S.true/else/assign:a {lead}
binary can only equal True or False

## ITE.eval#assign:a, b, c {lead}
do the args give a singular result?

## ITE.eval#if:b == c/else/if:b is S.true and c is S.false {lead}
or maybe the results allow the answer to be expressed
in terms of the condition

## conjuncts {lead}
end class definitions. Some useful methods

## _distribute {doc}

    Distributes info[1] over info[2] with respect to info[0].
    

## to_cnf#if:is_cnf(expr) {lead}
Don't convert unless we have to

## to_dnf#if:is_dnf(expr) {lead}
Don't convert unless we have to

## _is_form {doc}

    Test whether or not an expression is of the required form.

    

## to_int_repr#assign:symbols {lead}
Convert the symbol list into a dict

## _check_pair {doc}

    Checks if a pair of minterms differs by only one bit. If yes, returns
    index, else returns -1.
    

## _check_pair#assign:index {lead}
Early termination seems to be faster than list comprehension,
at least for large examples.

## _check_pair#for:x, i in enumerate(minterm1) {trail}
zip(minterm1, minterm2) is slower

## _convert_to_varsSOP {doc}

    Converts a term in the expansion of a function from binary to its
    variable form (for SOP).
    

## _convert_to_varsPOS {doc}

    Converts a term in the expansion of a function from binary to its
    variable form (for POS).
    

## _convert_to_varsANF {doc}

    Converts a term in the expansion of a function from binary to it's
    variable form (for ANF).

    Parameters
    ==========

    term : list of 1's and 0's (complementation patter)
    variables : list of variables

    

## _get_odd_parity_terms {doc}

    Returns a list of lists, with all possible combinations of n zeros and ones
    with an odd number of ones.
    

## _get_even_parity_terms {doc}

    Returns a list of lists, with all possible combinations of n zeros and ones
    with an even number of ones.
    

## _simplified_pairs {doc}

    Reduces a set of minterms, if possible, to a simplified set of minterms
    with one less variable in the terms using QM method.
    

## _simplified_pairs.ones_count {lead}
Count number of ones as _check_pair can only potentially match if there
is at most a difference of a single one

## _simplified_pairs#for:k in range(variables)/for:i in termdict[k]/for:j in termdict[k+1]/if:index != -1/assign:todo[i] {lead}
Mark terms handled

## _simplified_pairs#for:k in range(variables)/for:i in termdict[k]/for:j in termdict[k+1]/if:index != -1/assign:newterm {lead}
Copy old term

## _simplified_pairs#for:k in range(variables)/for:i in termdict[k]/for:j in termdict[k+1]/if:index != -1/assign:newterm[index] {lead}
Set differing position to don't care

## _simplified_pairs#for:k in range(variables)/for:i in termdict[k]/for:j in termdict[k+1]/if:index != -1/if:newterm not in simplified_terms {lead}
Add if not already there

## _simplified_pairs#if:simplified_terms/assign:simplified_terms {lead}
Further simplifications only among the new terms

## _simplified_pairs#call:simplified_terms.extend {lead}
Add remaining, non-simplified, terms

## _compare_term {doc}

    Return True if a binary term is satisfied by the given term. Used
    for recognizing prime implicants.
    

## _rem_redundancy {doc}

    After the truth table has been sufficiently simplified, use the prime
    implicant table method to recognize and eliminate redundant pairs,
    and return the essential arguments.
    

## _rem_redundancy#assign:dommatrix {lead}
Create dominating matrix

## _rem_redundancy#assign:ndprimeimplicants {lead}
Non-dominated prime implicants, dominated to be removed

## _rem_redundancy#assign:ndterms {lead}
Non-dominated terms, dominated to be removed

## _rem_redundancy#assign:anythingchanged {lead}
Keep track if anything changed

## _rem_redundancy#while:anythingchanged {lead}
Then, go again

## _rem_redundancy#while:anythingchanged/assign:oldndterms {lead}
Make copy for iteration

## _rem_redundancy#while:anythingchanged/assign:filteredrows {lead}
Filter matrix to only get non-dominated items

## _rem_redundancy#while:anythingchanged/for:n, rowi in enumerate(oldndterms)/if:rowi in ndterms {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:n, rowi in enumerate(oldndterms)/if:rowi in ndterms/for:n2, row2i in enumerate(oldndterms)/if:n != n2 and row2i in ndterms {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:n, rowi in enumerate(oldndterms)/if:rowi in ndterms/for:n2, row2i in enumerate(oldndterms)/if:n != n2 and row2i in ndterms/if:all(a >= b for (a, b) in zip(filteredrows[n2], row))/call:ndterms.remove {lead}
row2 dominating row, remove row2

## _rem_redundancy#while:anythingchanged/assign:oldndprimeimplicants {lead}
Make copy for iteration

## _rem_redundancy#while:anythingchanged/assign:filteredcols {lead}
Filter matrix to only get non-dominated items

## _rem_redundancy#while:anythingchanged/for:n, coli in enumerate(oldndprimeimplicants)/if:coli in ndprimeimplicants {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:n, coli in enumerate(oldndprimeimplicants)/if:coli in ndprimeimplicants/for:n2, col2i in enumerate(oldndprimeimplicants)/if:coli != col2i and col2i in ndprimeimplicants {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:n, coli in enumerate(oldndprimeimplicants)/if:coli in ndprimeimplicants/for:n2, col2i in enumerate(oldndprimeimplicants)/if:coli != col2i and col2i in ndprimeimplicants/if:all(a >= b for (a, b) in zip(col, filteredcols[n2]))/call:ndprimeimplicants.remove {lead}
col dominating col2, remove col2

## _find_predicates {doc}
Helper to find logical predicates in BooleanFunctions.

    A logical predicate is defined here as anything within a BooleanFunction
    that is not a BooleanFunction itself.

    

## simplify_logic#assign:isc {lead}
check for quick exit: right form and all args are
literal and do not involve Not

## simplify_logic#assign:variables~1 {lead}
get variables in case not deep or after doing
deep simplification since they may have changed

## simplify_logic#assign:c, v {lead}
group into constants and variable values

## simplify_logic#assign:c {lead}
standardize constants to be 1 or 0 in keeping with truthtable

## bool_map.match {doc}
Return the mapping that equates variables between two
        simplified boolean expressions if possible.

        By "simplified" we mean that a function has been denested
        and is either an And (or an Or) whose arguments are either
        symbols (x), negated symbols (Not(x)), or Or (or an And) whose
        arguments are only symbols or negated symbols. For example,
        And(x, Not(y), Or(w, Not(z))).

        Basic.match is not robust enough (see issue 4835) so this is
        a workaround that is valid for simplified boolean expressions
        

## bool_map.match#if:function1.__class__ != function2.__class__ {lead}
do some quick checks

## bool_map.match#if:function1.__class__ != function2.__class__/return {trail}
maybe simplification makes them the same?

## bool_map.match#if:len(function1.args) != len(function2.args)/return {trail}
maybe simplification makes them the same?

## bool_map.match#assign:f1 {lead}
get the fingerprint dictionaries

## bool_map.match#if:len(f1) != len(f2) {lead}
more quick checks

## bool_map.match#assign:matchdict {lead}
assemble the match dictionary if possible

## simplify_patterns_and#assign:_matchers_and {lead}
With a better canonical fewer results are required

## simplify_patterns_and#assign:_matchers_and/item:(And(Ge(a, b), Ge(a, c)), Ge(a, Max(b, c))) {lead}
Min/max

## simplify_patterns_and#assign:_matchers_and/item:(And(Eq(a, b), Eq(a, -b)), And(Eq(a, S.Zero), Eq(b, S.Zero))) {lead}
Sign

## simplify_patterns_or#assign:_matchers_or/item:(Or(Ge(a, b), Ge(a, c)), Ge(a, Min(b, c))) {lead}
Min/max

## simplify_patterns_xor#assign:_matchers_xor/item:(Xor(Ge(a, b), Ge(a, c)), And(Ge(a, Min(b, c)), Lt(a, Max(b, c)))) {lead}
Min/max
