---
style: plain
---

## trigsimp_groebner.parse_hints {lead~1}
TODO
 - preprocess by replacing everything by funcs we can handle
- optionally use cot instead of tan
- more intelligent hinting.
    For example, if the ideal is small, and we have sin(x), sin(y),
    add sin(x + y) automatically... ?
- algebraic numbers ...
- expressions of lowest degree are not distinguished properly
  e.g. 1 - sin(x)**2
- we could try to order the generators intelligently, so as to influence
  which monomials appear in the quotient basis

## trigsimp_groebner.parse_hints {lead~2}
THEORY
------
Ratsimpmodprime above can be used to "simplify" a rational function
modulo a prime ideal. "Simplify" mainly means finding an equivalent
expression of lower total degree.

We intend to use this to simplify trigonometric functions. To do that,
we need to decide (a) which ring to use, and (b) modulo which ideal to
simplify. In practice, (a) means settling on a list of "generators"
a, b, c, ..., such that the fraction we want to simplify is a rational
function in a, b, c, ..., with coefficients in ZZ (integers).
(2) means that we have to decide what relations to impose on the
generators. There are two practical problems:
  (1) The ideal has to be *prime* (a technical term).
  (2) The relations have to be polynomials in the generators.

We typically have two kinds of generators:
- trigonometric expressions, like sin(x), cos(5*x), etc
- "everything else", like gamma(x), pi, etc.

Since this function is trigsimp, we will concentrate on what to do with
trigonometric expressions. We can also simplify hyperbolic expressions,
but the extensions should be clear.

One crucial point is that all *other* generators really should behave
like indeterminates. In particular if (say) "I" is one of them, then
in fact I**2 + 1 = 0 and we may and will compute non-sensical
expressions. However, we can work with a dummy and add the relation
I**2 + 1 = 0 to our ideal, then substitute back in the end.

Now regarding trigonometric generators. We split them into groups,
according to the argument of the trigonometric functions. We want to
organise this in such a way that most trigonometric identities apply in
the same group. For example, given sin(x), cos(2*x) and cos(y), we would
group as [sin(x), cos(2*x)] and [cos(y)].

Our prime ideal will be built in three steps:
(1) For each group, compute a "geometrically prime" ideal of relations.
    Geometrically prime means that it generates a prime ideal in
    CC[gens], not just ZZ[gens].
(2) Take the union of all the generators of the ideals for all groups.
    By the geometric primality condition, this is still prime.
(3) Add further inter-group relations which preserve primality.

Step (1) works as follows. We will isolate common factors in the
argument, so that all our generators are of the form sin(n*x), cos(n*x)
or tan(n*x), with n an integer. Suppose first there are no tan terms.
The ideal [sin(x)**2 + cos(x)**2 - 1] is geometrically prime, since
X**2 + Y**2 - 1 is irreducible over CC.
Now, if we have a generator sin(n*x), than we can, using trig identities,
express sin(n*x) as a polynomial in sin(x) and cos(x). We can add this
relation to the ideal, preserving geometric primality, since the quotient
ring is unchanged.
Thus we have treated all sin and cos terms.
For tan(n*x), we add a relation tan(n*x)*cos(n*x) - sin(n*x) = 0.
(This requires of course that we already have relations for cos(n*x) and
sin(n*x).) It is not obvious, but it seems that this preserves geometric
primality.
XXX A real proof would be nice. HELP!
    Sketch that <S**2 + C**2 - 1, C*T - S> is a prime ideal of
    CC[S, C, T]:
    - it suffices to show that the projective closure in CP**3 is
      irreducible
    - using the half-angle substitutions, we can express sin(x), tan(x),
      cos(x) as rational functions in tan(x/2)
    - from this, we get a rational map from CP**1 to our curve
    - this is a morphism, hence the curve is prime

Step (2) is trivial.

Step (3) works by adding selected relations of the form
sin(x + y) - sin(x)*cos(y) - sin(y)*cos(x), etc. Geometric primality is
preserved by the same argument as before.

## trigsimp_groebner.parse_hints {doc}
Split hints into (n, funcs, iterables, gens).

## trigsimp_groebner.parse_hints#for:e in hints/if:isinstance(e, (SYMPY_INTS, Integer))/elif:iterable(e)/call:gens.extend {lead}
XXX sin(x+2y)?
Note: we go through polys so e.g.
sin(-x) -> -sin(x) -> sin(x)

## trigsimp_groebner.build_ideal {doc}

        Build generators for our ideal. ``Terms`` is an iterable with elements of
        the form (fn, coeff), indicating that we have a generator fn(coeff*x).

        If any of the terms is trigonometric, sin(x) and cos(x) are guaranteed
        to appear in terms. Similarly for hyperbolic functions. For tan(n*x),
        sin(n*x) and cos(n*x) are guaranteed.
        

## trigsimp_groebner.analyse_gens {doc}

        Analyse the generators ``gens``, using the hints ``hints``.

        The meaning of ``hints`` is described in the main docstring.
        Return a new list of generators, and also the ideal we should
        work with.
        

## trigsimp_groebner.analyse_gens#assign:n, funcs, iterables, extragens {lead}
First parse the hints

## trigsimp_groebner.analyse_gens#assign:gens~1 {lead}
We just add the extragens to gens and analyse them as before

## trigsimp_groebner.analyse_gens#assign:funcs {lead}
remove duplicates

## trigsimp_groebner.analyse_gens#assign:allfuncs {lead}
all the functions we can do anything with

## trigsimp_groebner.analyse_gens#assign:trigterms {lead}
sin(3*x) -> ((3, x), sin)

## trigsimp_groebner.analyse_gens#assign:freegens {lead}
Our list of new generators - start with anything that we cannot
work with (i.e. is not a trigonometric term)

## trigsimp_groebner.analyse_gens#assign:res {trail}
the ideal

## trigsimp_groebner.analyse_gens#for:key, val in trigdict.items()/assign:fns {lead}
We have now assembeled a dictionary. Its keys are common
arguments in trigonometric expressions, and values are lists of
pairs (fn, coeff). x0, (fn, coeff) in trigdict means that we
need to deal with fn(coeff*x0). We take the rational gcd of the
coeffs, call it ``gcd``. We then use x = x0/gcd as "base symbol",
all other arguments are integral multiples thereof.
We will build an ideal which works with sin(x), cos(x).
If hint tan is provided, also work with tan(x). Moreover, if
n > 1, also work with sin(k*x) for k <= n, and similarly for cos
(and tan if the hint is provided). Finally, any generators which
the ideal does not work with but we need to accommodate (either
because it was in expr or because it was provided as a hint)
we also build into the ideal.
This selection process is expressed in the list ``terms``.
build_ideal then generates the actual relations in our ideal,
from this list.

## trigsimp_groebner.analyse_gens#for:fn, args in iterables {lead}
Add generators for compound expressions from iterables

## trigsimp_groebner.analyse_gens#for:fn, args in iterables/if:fn == tan/call:iterables.extend {lead}
Tan expressions are recovered from sin and cos.

## trigsimp_groebner.analyse_gens#for:fn, args in iterables/if:fn == tan/elif:fn == tanh/call:iterables.extend {lead}
Tanh expressions are recovered from sihn and cosh.

## trigsimp_groebner#if:not gens {lead}
NOTE we force the domain to be ZZ to stop polys from injecting generators
     (which is usually a sign of a bug in the way we build the ideal)

## trigsimp_groebner#import:sympy.simplify.ratsimp {lead}
If our fraction is a polynomial in the free generators, simplify all
coefficients separately:

## trigsimp_groebner#if:freegens and pdenom.has_only_gens(*set(gens).intersection(pdenom.gens))/for:monom, coeff in num.terms()/assign:changed {lead}
We compute the transitive closure of all generators that can
be reached from our generators through relations in the ideal.

## trigsimp_groebner#if:freegens and pdenom.has_only_gens(*set(gens).intersection(pdenom.gens))/for:monom, coeff in num.terms()/assign:realgens {lead}
NOTE preserve order!

## trigsimp_groebner#if:freegens and pdenom.has_only_gens(*set(gens).intersection(pdenom.gens))/for:monom, coeff in num.terms()/assign:ourG {lead}
The generators of the ideal have now been (implicitly) split
into two groups: those involving ourgens and those that don't.
Since we took the transitive closure above, these two groups
live in subgrings generated by a *disjoint* set of variables.
Any sensible groebner basis algorithm will preserve this disjoint
structure (i.e. the elements of the groebner basis can be split
similarly), and and the two subsets of the groebner basis then
form groebner bases by themselves. (For the smaller generating
sets, of course.)

## trigsimp_groebner#if:freegens and pdenom.has_only_gens(*set(gens).intersection(pdenom.gens))/return~2 {lead}
NOTE The following is simpler and has less assumptions on the
     groebner basis algorithm. If the above turns out to be broken,
     use this.

## exptrigsimp.exp_trig#assign:choices {lead}
select the better of e, and e rewritten in terms of exp or trig
functions

## exptrigsimp.f#if:len(noncommutative_part) > 1 {lead}
Since as_powers_dict loses order information,
if there is more than one noncommutative factor,
it should only be used to simplify the commutative part.

## exptrigsimp.f#for:k in rvd/if:k.is_Add and len(k.args) == 2/assign:c {lead}
k == c*(1 + sign*E**x)

## exptrigsimp.f#for:k in rvd/if:k.is_Add and len(k.args) == 2/if:ee == -x*m/2/assign:newd[S.Exp1] {lead}
sinh and cosh

## exptrigsimp.f#for:k in rvd/if:k.is_Add and len(k.args) == 2/if:ee == -x*m/2/elif:newd[1 - sign*S.Exp1**x] == -m/del:newd[1 - sign*S.Exp1**x] {lead}
tanh

## exptrigsimp#if:newexpr.has(HyperbolicFunction) {lead}
sin/cos and sinh/cosh ratios to tan and tanh, respectively

## exptrigsimp#if:not (newexpr.has(I) and not expr.has(I)) {lead}
can we ever generate an I where there was none previously?

## trigsimp_old {lead}
-------------------- the old trigsimp routines ---------------------

## trigsimp_old#if:first/if:len(trigsyms) > 1/if:isinstance(d, dict)/for:k, v in d.items()/assign:was {lead}
remove hollow factoring

## _dotrig {doc}
Helper to tell whether ``a`` and ``b`` have the same sorts
    of symbols in them -- no need to test hyperbolic patterns against
    expressions that have no hyperbolics in them.

## _trigpats#assign:matchers_division {lead}
for the simplifications like sinh/cosh -> tanh:
DO NOT REORDER THE FIRST 14 since these are assumed to be in this
order in _match_div_rewrite.

## _trigpats#assign:matchers_identity {lead}
for cos(x)**2 + sin(x)**2 -> 1

## _trigpats#assign:artifacts {lead}
Reduce any lingering artifacts, such as sin(x)**2 changing
to 1-cos(x)**2 when sin(x)**2 was "simpler"

## _trigpats#assign:artifacts/item:(a*d - a*d*cos(b)**2 + c, a*d*sin(b)**2 + c, cos) {lead}
same as above but with noncommutative prefactor

## _replace_mul_fpowxgpow {doc}
Helper for _match_div_rewrite.

    Replace f(b_)**c_*g(b_)**(rexp(c_)) with h(b)**rexph(c) if f(b_)
    and g(b_) are both positive or if c_ is an integer.
    

## _replace_mul_fpowxgpow#assign:fargs {lead}
assert expr.is_Mul and expr.is_commutative and f != g

## _match_div_rewrite {doc}
helper for __trigsimp

## _match_div_rewrite#if:i == 0/elif:i == 8 {lead}
i in (6, 7) is skipped

## _trigsimp#if:expr.has(*_trigs) {lead}
protect the cache from non-trig patterns; we only allow
trig patterns to enter the cache

## __trigsimp {doc}
recursive helper for trigsimp

## __trigsimp#if:expr.is_Mul/if:not expr.is_commutative {lead}
do some simplifications like sin/cos -> tan:

## __trigsimp#if:expr.is_Mul/if:not expr.is_commutative/else/for:i, (pattern, simp, ok1, ok2) in enumerate(matchers_division)/assign:res {lead}
use SymPy matching instead

## __trigsimp#if:expr.is_Mul/if:not expr.is_commutative/else/for:i, (pattern, simp, ok1, ok2) in enumerate(matchers_division)/if:res and res.get(c, 0)/if:any(w.args[0] == res[b] for w in res[a].atoms( TrigonometricFunction, HyperbolicFunction)) {lead}
if "a" contains any of trig or hyperbolic funcs with
argument "b" then skip the simplification

## __trigsimp#if:expr.is_Mul/if:not expr.is_commutative/else/for:i, (pattern, simp, ok1, ok2) in enumerate(matchers_division)/if:res and res.get(c, 0)/assign:expr {lead}
simplify and finish:

## __trigsimp#if:expr.is_Mul/if:not expr.is_commutative/else/for:i, (pattern, simp, ok1, ok2) in enumerate(matchers_division)/if:res and res.get(c, 0)/break {trail}
process below

## __trigsimp#if:expr.is_Add/if:expr.is_Add/for:pattern, result in matchers_add/if:expr.has(HyperbolicFunction)/if:res is None or not (a in res and b in res) or any( w.args[0] in (res[a], res[b]) for w in res[d].atoms( TrigonometricFunction, HyperbolicFunction)) {lead}
if "d" contains any trig or hyperbolic funcs with
argument "a" or "b" then skip the simplification;
this isn't perfect -- see tests

## __trigsimp#if:expr.is_Add/for:pattern, result, ex in artifacts {lead}
Reduce any lingering artifacts, such as sin(x)**2 changing
to 1 - cos(x)**2 when sin(x)**2 was "simpler"

## __trigsimp#if:expr.is_Add/for:pattern, result, ex in artifacts/assign:a_t {lead}
Substitute a new wild that excludes some function(s)
to help influence a better match. This is because
sometimes, for example, 'a' would match sec(x)**2

## __trigsimp#try/if:not (new.atoms(exp) - e) {lead}
if all exp that were introduced disappeared then accept it

## __trigsimp {post}
------------------- end of old trigsimp routines --------------------

## futrig#if:e != old and e.is_Mul and e.args[0].is_Rational/assign:e {lead}
redistribute leading coeff on 2-arg Add

## _futrig {doc}
Helper for futrig.

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR3 {trail}
canonical angles

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR1~1 {trail}
sec-csc -> cos-sin

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR12 {trail}
expand tan of sum

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR2~1 {trail}
tan-cot -> sin-cos

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR2i~1 {trail}
sin-cos ratio -> tan

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR14~1 {trail}
factored identities

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR5 {trail}
sin-pow -> cos_pow

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR10 {trail}
sin-cos of sums -> sin-cos prod

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR11 {trail}
reduce double angles and rewrite cos pows

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR14~2 {trail}
factored powers of identities

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR10i {trail}
sin-cos products > sin-cos of sums

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[identity, TR8]/item:identity {trail}
sin-cos products -> sin-cos of sums

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[identity, lambda x: TR2i(TR2(x))]/item:identity {trail}
tan -> sin-cos -> tan

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)]/item:lambda x: _eapply( expand_mul, TR15(x), trigs) {trail}
pos/neg powers of sin

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)]/item:lambda x: _eapply( expand_mul, TR16(x), trigs) {trail}
pos/neg powers of cos

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:TR111 {trail}
tan, sin, cos to neg power -> cot, csc, sec

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[identity, TR2i]/item:identity {trail}
sin-cos ratio to tan

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[identity, lambda x: _eapply( expand_mul, TR22(x), trigs)]/item:lambda x: _eapply( expand_mul, TR22(x), trigs) {trail}
tan-cot to sec-csc

## _futrig#assign:tree/item:( TR3, TR1, TR12, lambda x: _eapply(factor, x, trigs), TR2, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR2i, lambda x: _eapply(lambda i: factor(i.normal()), x, trigs), TR14, TR5, TR10, TR11, _TR11, TR6, lambda x: _eapply(factor, x, trigs), TR14, [identity, lambda x: _eapply(_mexpand, x, trigs)], TR10i, TRmorrie, [identity, TR8], [identity, lambda x: TR2i(TR2(x))], [ lambda x: _eapply(expand_mul, TR5(x), trigs), lambda x: _eapply( expand_mul, TR15(x), trigs)], [ lambda x: _eapply(expand_mul, TR6(x), trigs), lambda x: _eapply( expand_mul, TR16(x), trigs)], TR111, [identity, TR2i], [identity, lambda x: _eapply( expand_mul, TR22(x), trigs)], TR1, TR2, TR2i, [identity, lambda x: _eapply( factor_terms, TR12(x), trigs)], )/item:[identity, lambda x: _eapply( factor_terms, TR12(x), trigs)]/item:lambda x: _eapply( factor_terms, TR12(x), trigs) {trail}
expand tan of sum

## _is_Expr {doc}
_eapply helper to tell whether ``e`` and all its args
    are Exprs.

## _eapply {doc}
Apply ``func`` to ``e`` if all args are Exprs else only
    apply it to those args that *are* Exprs.
