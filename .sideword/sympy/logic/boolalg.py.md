---
style: plain
---

## <module> {doc}

Boolean algebra module for SymPy


## Boolean {doc}
A Boolean object is an object for which logic operations make sense.

## Boolean.__invert__ {doc}
Overloading for ~

## Boolean.to_nnf#return {lead}
override where necessary

## Boolean.as_set#if:len(free) == 1/if:x.kind is NumberKind/if:new.func != self.func/return {trail}
restart with new obj

## BooleanAtom {doc}

    Base class of :py:class:`~.BooleanTrue` and :py:class:`~.BooleanFalse`.
    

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
    It is used as base class for :py:class:`~.And`, :py:class:`~.Or`,
    :py:class:`~.Not`, etc.
    

## BooleanFunction.diff {lead}
the diff method below is copied from Expr class

## BooleanFunction._eval_derivative#if:x in self.binary_symbols/elif:x in self.free_symbols/pass {lead}
not implemented, see https://www.encyclopediaofmath.org/
index.php/Boolean_differential_calculus

## And._eval_subs#for:i in self.args/try/except:TypeError/if:bad is None {lead}
store TypeError

## And._eval_subs#if:bad is not None/call:bad.subs {lead}
let it raise

## And._eval_subs#if:isinstance(old, And) {lead}
If old is And, replace the parts of the arguments with new if all
are there

## And._eval_simplify#assign:rv {lead}
standard simplify

## And._eval_simplify#assign:Rel, nonRel {lead}
simplify args that are equalities involving
symbols so x == 0 & x == y -> x==0 & y == 0

## And._eval_simplify#if:eqs/assign:sifted~2 {lead}
group by length of free symbols

## And._eval_simplify#if:eqs/while:1 in sifted/for:free, e in sifted.pop(1)/if:x in reps/else/call:nonlineqs.append {lead}
x is not yet identified, but may be later

## Or._eval_subs#for:i in self.args/try/except:TypeError/if:bad is None {lead}
store TypeError

## Or._eval_subs#if:bad is not None/call:bad.subs {lead}
let it raise

## Or._eval_subs#if:isinstance(old, Or) {lead}
If old is Or, replace the parts of the arguments with new if all
are there

## Or._eval_simplify#assign:rv {lead}
standard simplify

## Or.to_anf#assign:args~3/arg:args {trail}
powerset

## Not.eval#if:arg.is_Relational {lead}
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

## Xor._eval_subs#if:isinstance(old, Xor) {lead}
If old is Xor, replace the parts of the arguments with new if all
are there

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

## ITE.__new__#if:isinstance(a, (Eq, Ne))/if:len(set(a.args) - bin_syms) == 1/assign:_a {lead}
one arg is a binary_symbols

## ITE.__new__#if:isinstance(a, (Eq, Ne))/if:len(set(a.args) - bin_syms) == 1/if:a.lhs is S.true/else/assign:a {lead}
binary can only equal True or False

## ITE.eval#assign:a, b, c {lead}
do the args give a singular result?

## ITE.eval#if:b == c/else/if:b is S.true and c is S.false {lead}
or maybe the results allow the answer to be expressed
in terms of the condition

## conjuncts {lead}
end class definitions. Some useful methods

## _distribute {doc}

    Distributes ``info[1]`` over ``info[2]`` with respect to ``info[0]``.
    

## to_cnf#if:is_cnf(expr) {lead}
Don't convert unless we have to

## to_dnf#if:is_dnf(expr) {lead}
Don't convert unless we have to

## _is_form {doc}

    Test whether or not an expression is of the required form.

    

## to_int_repr#assign:symbols {lead}
Convert the symbol list into a dict

## integer_to_term {trail}
XXX could delete?

## _check_pair {doc}

    Checks if a pair of minterms differs by only one bit. If yes, returns
    index, else returns `-1`.
    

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

    Converts a term in the expansion of a function from binary to its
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
    

## _simplified_pairs#assign:termdict {lead}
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

## _rem_redundancy {doc}

    After the truth table has been sufficiently simplified, use the prime
    implicant table method to recognize and eliminate redundant pairs,
    and return the essential arguments.
    

## _rem_redundancy#assign:dommatrix {lead}
Create dominating matrix

## _rem_redundancy#for:primei, prime in enumerate(l1)/for:termi, term in enumerate(terms)/if:all(t == 3 or t == mt for t, mt in zip(prime, term)) {lead}
Check prime implicant covering term

## _rem_redundancy#assign:anythingchanged {lead}
Keep track if anything changed

## _rem_redundancy#while:anythingchanged {lead}
Then, go again

## _rem_redundancy#while:anythingchanged/for:rowi in range(nterms)/if:rowcount[rowi] {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:rowi in range(nterms)/if:rowcount[rowi]/for:row2i in range(nterms)/if:rowi != row2i and rowcount[rowi] and (rowcount[rowi] <= rowcount[row2i]) {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:rowi in range(nterms)/if:rowcount[rowi]/for:row2i in range(nterms)/if:rowi != row2i and rowcount[rowi] and (rowcount[rowi] <= rowcount[row2i])/if:all(row2[n] >= row[n] for n in range(nl1))/assign:rowcount[row2i] {lead}
row2 dominating row, remove row2

## _rem_redundancy#while:anythingchanged/for:rowi in range(nterms)/if:rowcount[rowi]/for:row2i in range(nterms)/if:rowi != row2i and rowcount[rowi] and (rowcount[rowi] <= rowcount[row2i])/if:all(row2[n] >= row[n] for n in range(nl1))/for:primei, prime in enumerate(row2)/if:prime/assign:dommatrix[row2i][primei] {lead}
Make corresponding entry 0

## _rem_redundancy#while:anythingchanged/for:coli in range(nl1)/if:colcount[coli] {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:coli in range(nl1)/if:colcount[coli]/for:col2i in range(nl1)/if:coli != col2i and colcount[col2i] and (colcount[coli] >= colcount[col2i]) {lead}
Still non-dominated?

## _rem_redundancy#while:anythingchanged/for:coli in range(nl1)/if:colcount[coli]/for:col2i in range(nl1)/if:coli != col2i and colcount[col2i] and (colcount[coli] >= colcount[col2i])/if:all(col[n] >= col2[n] for n in range(nterms))/assign:colcount[col2i] {lead}
col dominating col2, remove col2

## _rem_redundancy#while:anythingchanged/for:coli in range(nl1)/if:colcount[coli]/for:col2i in range(nl1)/if:coli != col2i and colcount[col2i] and (colcount[coli] >= colcount[col2i])/if:all(col[n] >= col2[n] for n in range(nterms))/for:termi, term in enumerate(col2)/if:term and dommatrix[termi][col2i]/assign:dommatrix[termi][col2i] {lead}
Make corresponding entry 0

## _rem_redundancy#while:anythingchanged/if:not anythingchanged/assign:maxterms {lead}
Heuristically select the prime implicant covering most terms

## _rem_redundancy#while:anythingchanged/if:not anythingchanged/if:bestcolidx != -1 and maxterms > 1 {lead}
In case we found a prime implicant covering at least two terms

## _rem_redundancy#while:anythingchanged/if:not anythingchanged/if:bestcolidx != -1 and maxterms > 1/for:primei, prime in enumerate(l1)/if:primei != bestcolidx/for:termi, term in enumerate(colcache[bestcolidx])/if:term and dommatrix[termi][primei]/assign:dommatrix[termi][primei] {lead}
Make corresponding entry 0

## _find_predicates {doc}
Helper to find logical predicates in BooleanFunctions.

    A logical predicate is defined here as anything within a BooleanFunction
    that is not a BooleanFunction itself.

    

## simplify_logic#if:form {lead}
check for quick exit if form is given: right form and all args are
literal and do not involve Not

## simplify_logic#assign:repl {lead}
Replace Relationals with Dummys to possibly
reduce the number of variables

## simplify_logic#assign:variables~2 {lead}
Get new variables after replacing

## simplify_logic#assign:c, v {lead}
group into constants and variable values

## simplify_logic#assign:c {lead}
standardize constants to be 1 or 0 in keeping with truthtable

## _get_truthtable {doc}
 Return a list of all combinations leading to a True result for ``expr``.
    

## bool_map.match {doc}
Return the mapping that equates variables between two
        simplified boolean expressions if possible.

        By "simplified" we mean that a function has been denested
        and is either an And (or an Or) whose arguments are either
        symbols (x), negated symbols (Not(x)), or Or (or an And) whose
        arguments are only symbols or negated symbols. For example,
        ``And(x, Not(y), Or(w, Not(z)))``.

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

## _apply_patternbased_simplification {doc}

    Replace patterns of Relational

    Parameters
    ==========

    rv : Expr
        Boolean expression

    patterns : tuple
        Tuple of tuples, with (pattern to simplify, simplified pattern).

    measure : function
        Simplification measure.

    dominatingvalue : Boolean or ``None``
        The dominating value for the function of consideration.
        For example, for :py:class:`~.And` ``S.false`` is dominating.
        As soon as one expression is ``S.false`` in :py:class:`~.And`,
        the whole expression is ``S.false``.

    replacementvalue : Boolean or ``None``, optional
        The resulting value for the whole expression if one argument
        evaluates to ``dominatingvalue``.
        For example, for :py:class:`~.Nand` ``S.false`` is dominating, but
        in this case the resulting value is ``S.true``. Default is ``None``.
        If ``replacementvalue`` is ``None`` and ``dominatingvalue`` is not
        ``None``, ``replacementvalue = dominatingvalue``.

    

## _apply_patternbased_simplification#assign:Rel, nonRel {lead}
Use replacement patterns for Relationals

## _apply_patternbased_twoterm_simplification {doc}
 Apply pattern-based two-term simplification.

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/assign:Rel~1 {lead}
Use only < or <=

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/assign:Rel~2 {lead}
Sort based on ordered

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/assign:rtmp {lead}
Eq and Ne must be tested reversed as well

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/assign:results {lead}
Create a list of possible replacements

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2) {lead}
Try all combinations of possibly reversed relational

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2)/for:pattern, simp in patterns/for:p1, p2 in product(pi, pj)/assign:oldexpr {lead}
use SymPy matching

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/assign:np {lead}
we have a matching, compute replacement

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:np == dominatingvalue/return {lead}
if dominatingvalue, the whole expression
will be replacementvalue

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE) and not np.has(Min, Max) {lead}
add replacement

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/for:((i, pi), (j, pj)) in combinations(enumerate(rtmp), 2)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE) and not np.has(Min, Max)/assign:costsaving {lead}
We only want to use ITE and Min/Max replacements if
they simplify to a relational

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/if:results/assign:results {lead}
Sort results based on complexity

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/if:results/assign:replacement {lead}
Replace the one providing most simplification

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/if:results/for:index in reversed(idx) {lead}
Remove the old relationals

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/if:results/if:dominatingvalue is None or newrel != Not(dominatingvalue)/if:newrel.func == func {lead}
Insert the new one (no need to insert a value that will
not affect the result)

## _apply_patternbased_twoterm_simplification#while:changed and len(Rel) >= 2/if:results/assign:changed {lead}
We did change something so try again

## _apply_patternbased_threeterm_simplification {doc}
 Apply pattern-based three-term simplification.

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/assign:Rel~1 {lead}
Use only > or >=

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/assign:Rel~2 {lead}
Sort based on ordered

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/assign:results {lead}
Create a list of possible replacements

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/assign:rtmp {lead}
Eq and Ne must be tested reversed as well

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3) {lead}
Try all combinations of possibly reversed relational

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3)/for:pattern, simp in patterns/for:p1, p2, p3 in product(pi, pj, pk)/assign:oldexpr {lead}
use SymPy matching

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/assign:np {lead}
we have a matching, compute replacement

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:np == dominatingvalue/return {lead}
if dominatingvalue, the whole expression
will be replacementvalue

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE) and not np.has(Min, Max) {lead}
add replacement

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/for:((i, pi), (j, pj), (k, pk)) in permutations(enumerate(rtmp), 3)/for:pattern, simp in patterns/if:res/for:tmpres, oldexpr in res/if:not isinstance(np, ITE) and not np.has(Min, Max)/assign:costsaving {lead}
We only want to use ITE and Min/Max replacements if
they simplify to a relational

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/if:results/assign:results {lead}
Sort results based on complexity

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/if:results/assign:replacement {lead}
Replace the one providing most simplification

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/if:results/for:index in reversed(idx) {lead}
Remove the old relationals

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/if:results/if:dominatingvalue is None or newrel != Not(dominatingvalue)/if:newrel.func == func {lead}
Insert the new one (no need to insert a value that will
not affect the result)

## _apply_patternbased_threeterm_simplification#while:changed and len(Rel) >= 3/if:results/assign:changed {lead}
We did change something so try again

## _simplify_patterns_and {doc}
 Two-term patterns for And.

## _simplify_patterns_and#assign:_matchers_and {lead}
Relationals patterns should be in alphabetical order
(pattern1, pattern2, simplified)
Do not use Ge, Gt

## _simplify_patterns_and#assign:_matchers_and/item:(Tuple(Lt(b, a), Lt(a, b)), S.false) {lead}
(Tuple(Eq(a, b), Lt(b, a)), S.false),
(Tuple(Le(b, a), Lt(a, b)), S.false),
(Tuple(Lt(b, a), Le(a, b)), S.false),

## _simplify_patterns_and#assign:_matchers_and/item:(Tuple(Le(b, a), Le(a, b)), Eq(a, b)) {lead}
(Tuple(Eq(a, b), Le(a, b)), Eq(a, b)),
(Tuple(Le(b, a), Lt(b, a)), Gt(a, b)),

## _simplify_patterns_and#assign:_matchers_and/item:(Tuple(Le(a, b), Lt(a, b)), Lt(a, b)) {lead}
(Tuple(Le(b, a), Ne(a, b)), Gt(a, b)),
(Tuple(Lt(b, a), Ne(a, b)), Gt(a, b)),

## _simplify_patterns_and#assign:_matchers_and/item:(Tuple(Eq(a, b), Eq(a, -b)), And(Eq(a, S.Zero), Eq(b, S.Zero))) {lead}
Sign

## _simplify_patterns_and#assign:_matchers_and/item:(Tuple(Le(b, a), Le(c, a)), Ge(a, Max(b, c))) {lead}
Min/Max/ITE

## _simplify_patterns_and3 {doc}
 Three-term patterns for And.

## _simplify_patterns_and3#assign:_matchers_and {lead}
Relationals patterns should be in alphabetical order
(pattern1, pattern2, pattern3, simplified)
Do not use Le, Lt

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(a, b), Ge(a, c), Ge(b, c)), And(Ge(a, b), Ge(b, c))) {lead}
(Tuple(Ge(c, a), Gt(a, b), Gt(b, c)), S.false),
Lower bound relations
Commented out combinations that does not simplify

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(a, b), Gt(a, c), Gt(b, c)), And(Ge(a, b), Gt(b, c))) {lead}
(Tuple(Ge(a, b), Gt(a, c), Ge(b, c)), And(Ge(a, b), Ge(b, c))),

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(a, c), Gt(a, b), Gt(b, c)), And(Gt(a, b), Gt(b, c))) {lead}
(Tuple(Gt(a, b), Ge(a, c), Ge(b, c)), And(Gt(a, b), Ge(b, c))),

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(b, a), Ge(c, a), Ge(b, c)), And(Ge(c, a), Ge(b, c))) {lead}
Upper bound relations
Commented out combinations that does not simplify

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(b, a), Gt(c, a), Gt(b, c)), And(Gt(c, a), Gt(b, c))) {lead}
(Tuple(Ge(b, a), Gt(c, a), Ge(b, c)), And(Gt(c, a), Ge(b, c))),

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(c, a), Gt(b, a), Gt(b, c)), And(Ge(c, a), Gt(b, c))) {lead}
(Tuple(Gt(b, a), Ge(c, a), Ge(b, c)), And(Ge(c, a), Ge(b, c))),

## _simplify_patterns_and3#assign:_matchers_and/item:(Tuple(Ge(a, b), Ge(b, c), Ge(c, a)), And(Eq(a, b), Eq(b, c))) {lead}
Circular relation

## _simplify_patterns_or {doc}
 Two-term patterns for Or.

## _simplify_patterns_or#assign:_matchers_or {lead}
Relationals patterns should be in alphabetical order
(pattern1, pattern2, simplified)
Do not use Ge, Gt

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(b, a), Ne(a, b)), S.true) {lead}
(Tuple(Le(b, a), Lt(a, b)), S.true),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Eq(a, b), Le(a, b)), Le(a, b)) {lead}
(Tuple(Le(a, b), Lt(b, a)), S.true),
(Tuple(Le(a, b), Ne(a, b)), S.true),
(Tuple(Eq(a, b), Le(b, a)), Ge(a, b)),
(Tuple(Eq(a, b), Lt(b, a)), Ge(a, b)),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Lt(b, a), Lt(a, b)), Ne(a, b)) {lead}
(Tuple(Le(b, a), Lt(b, a)), Ge(a, b)),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(b, a), Le(c, a)), Ge(a, Min(b, c))) {lead}
(Tuple(Lt(a, b), Ne(a, b)), Ne(a, b)),
Min/Max/ITE

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(b, a), Lt(c, a)), ITE(b > c, Gt(a, c), Ge(a, b))) {lead}
(Tuple(Ge(b, a), Ge(c, a)), Ge(Min(b, c), a)),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(a, b), Le(a, c)), Le(a, Max(b, c))) {lead}
(Tuple(Gt(b, a), Gt(c, a)), Gt(Min(b, c), a)),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(a, b), Lt(a, c)), ITE(b >= c, Le(a, b), Lt(a, c))) {lead}
(Tuple(Le(b, a), Le(c, a)), Le(Max(b, c), a)),

## _simplify_patterns_or#assign:_matchers_or/item:(Tuple(Le(a, b), Le(c, a)), ITE(b >= c, S.true, Or(Le(a, b), Ge(a, c)))) {lead}
(Tuple(Lt(b, a), Lt(c, a)), Lt(Max(b, c), a)),

## _simplify_patterns_xor {doc}
 Two-term patterns for Xor.

## _simplify_patterns_xor#assign:_matchers_xor {lead~1}
Relationals patterns should be in alphabetical order
(pattern1, pattern2, simplified)
Do not use Ge, Gt

## _simplify_patterns_xor#assign:_matchers_xor {lead~2}
(Tuple(Le(b, a), Lt(a, b)), S.true),

## _simplify_patterns_xor#assign:_matchers_xor/item:(Tuple(Eq(a, b), Le(a, b)), Lt(a, b)) {lead}
(Tuple(Lt(b, a), Le(a, b)), S.true),
(Tuple(Eq(a, b), Le(b, a)), Gt(a, b)),
(Tuple(Eq(a, b), Lt(b, a)), Ge(a, b)),

## _simplify_patterns_xor#assign:_matchers_xor/item:(Tuple(Lt(b, a), Ne(a, b)), Lt(a, b)) {lead}
(Tuple(Lt(b, a), Lt(a, b)), Ne(a, b)),

## _simplify_patterns_xor#assign:_matchers_xor/item:(Tuple(Le(b, a), Le(c, a)), And(Ge(a, Min(b, c)), Lt(a, Max(b, c)))) {lead}
(Tuple(Le(a, b), Lt(a, b)), Eq(a, b)),
(Tuple(Le(a, b), Ne(a, b)), Ge(a, b)),
(Tuple(Lt(a, b), Ne(a, b)), Gt(a, b)),
Min/Max/ITE

## simplify_univariate {doc}
return a simplified version of univariate boolean expression, else ``expr``

## BooleanGates {lead}
Classes corresponding to logic gates
Used in gateinputcount method
