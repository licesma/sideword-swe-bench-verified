---
style: plain
---

## _separatevars#if:expr.is_Mul {lead}
don't destroy a Mul since much of the work may already be done

## _separatevars#if:expr.is_Pow {lead}
get a Pow ready for expansion

## _separatevars#assign:expr~1 {lead}
First try other expansion methods

## _separatevars#assign:args {lead}
Find any common coefficients to pull out

## _separatevars#assign:commonc~3 {trail}
ignore constants

## _separatevars#for:i, a in enumerate(args) {lead}
remove them

## _separatevars_dict#for:i in Mul.make_args(expr)/if:len(intersection) == 0/call:ret['coeff'].append {lead}
There are no symbols, so it is part of the coefficient

## _separatevars_dict#for:k, v in ret.items() {lead}
rebuild

## hypersimp {doc}
Given combinatorial term f(k) simplify its consecutive term ratio
       i.e. f(k+1)/f(k).  The input term can be composed of functions and
       integer sequences which have equivalent representation in terms
       of gamma special function.

       The algorithm performs three basic steps:

       1. Rewrite all functions in terms of gamma, if possible.

       2. Rewrite all occurrences of gamma in terms of products
          of gamma and rising factorial with integer,  absolute
          constant exponent.

       3. Perform simplification of nested fractions, powers
          and if the resulting expression is a quotient of
          polynomials, reduce their total degree.

       If f(k) is hypergeometric then as result we arrive with a
       quotient of polynomials of minimal degree. Otherwise None
       is returned.

       For more information on the implemented algorithm refer to:

       1. W. Koepf, Algorithms for m-fold Hypergeometric Summation,
          Journal of Symbolic Computation (1995) 20, 399-417
    

## hypersimilar {doc}
Returns True if 'f' and 'g' are hyper-similar.

       Similarity in hypergeometric sense means that a quotient of
       f(k) and g(k) is a rational function in k.  This procedure
       is useful in solving recurrence relations.

       For more information see hypersimp().

    

## simplify#if:not isinstance(expr, Basic) or not expr.args {trail}
XXX: temporary hack

## simplify.shorter {lead}
TODO: Apply different strategies, considering expression pattern:
is it a purely rational function? Is there any trigonometric function?...
See also https://github.com/sympy/sympy/pull/185.

## simplify.shorter {doc}
Return the choice that has the fewest ops. In case of a tie,
        the expression listed first is selected.

## simplify#assign:floats {lead}
rationalize Floats

## simplify#assign:expr1/arg:_mexpand(_e).cancel()/arg:_e {trail}
issue 6829

## simplify#if:not isinstance(expr, Basic) {trail}
XXX: temporary hack

## simplify#assign:expr~5 {lead}
hyperexpand automatically only works on hypergeometric terms

## simplify#if:expr.has(CombinatorialFunction, gamma)/assign:expr {lead}
expression with gamma functions or non-integer arguments is
automatically passed to gammasimp

## simplify#assign:hollow_mul {lead}
get rid of hollow 2-arg Mul factorization

## simplify#if:floats and rational is None {lead}
restore floats

## sum_simplify {doc}
Main function for Sum simplification

## sum_simplify#assign:s_t {trail}
Sum Terms

## sum_simplify#assign:o_t {trail}
Other Terms

## sum_simplify#for:term in terms/if:isinstance(term, Mul)/if:len(sum_terms)/call:s_t.append {lead}
some simplification may have happened
use if so

## sum_simplify#for:term in terms/if:isinstance(term, Mul)/elif:isinstance(term, Sum)/assign:r {lead}
as above, we need to turn this into an add list

## sum_combine {doc}
Helper function for Sum simplification

       Attempts to simplify a list of sums, by combining limits / sum function's
       returns the simplified sum
    

## factor_sum {doc}
Helper function for Sum simplification

       if limits is specified, "self" is the inner part of a sum

       Returns the sum with constant factors brought outside
    

## factor_sum#if:result == 0 {lead}
avoid any confusion w/ as_independent

## factor_sum#assign:sum_vars {lead}
get the summation variables

## factor_sum#assign:retv {lead}
finally we try to factor out any common terms
and remove the from the sum if independent

## factor_sum#if:not result.is_commutative {lead}
avoid doing anything bad

## sum_add {doc}
Helper function for Sum simplification

## sum_add.__refactor {lead}
we know this is something in terms of a constant * a sum
so we temporarily put the constants inside for simplification
then simplify the result

## product_simplify {doc}
Main function for Product simplification

## product_simplify#assign:p_t {trail}
Product Terms

## product_simplify#assign:o_t {trail}
Other Terms

## product_mul {doc}
Helper function for Product simplification

## _nthroot_solve {doc}

     helper function for ``nthroot``
     It denests ``p**Rational(1, n)`` using its minimal polynomial
    

## logcombine.f.gooda#return {lead~1}
bool to tell whether the leading ``a`` in ``a*log(x)``
could appear as log(x**a)

## logcombine.f.gooda#return {lead~2}
-1 *could* go, but we disallow

## logcombine.f.goodlog#assign:a {lead}
bool to tell whether log ``l``'s argument can combine with others

## logcombine.f#if:not logs and all(len(log1[k]) == 1 and log1[k][0] == [] for k in log1) {lead}
if there is only one log at each coefficient and none have
an exponent to place inside the log then there is nothing to do

## logcombine.f#for:o, e, l in logs {lead}
collapse multi-logs as far as possible in a canonical way
TODO: see if x*log(a)+x*log(a)*log(b) -> x*log(a)*(1+log(b))?
-- in this case, it's unambiguous, but if it were were a log(c) in
each term then it's arbitrary whether they are grouped by log(a) or
by log(c). So for now, just leave this alone; it's probably better to
let the user decide

## logcombine.f#for:o, e, l in logs/if:isinstance(l, log) {trail}
it should be, but check to be sure

## logcombine.f#for:k in list(log1.keys()) {lead}
logs that have the same coefficient can multiply

## logcombine.f#for:k in ordered(list(log1.keys())) {lead}
logs that have oppositely signed coefficients can divide

## logcombine.f#for:k in ordered(list(log1.keys()))/if:not k in log1 {trail}
already popped as -k

## logcombine.f#for:k in ordered(list(log1.keys()))/if:-k in log1/assign:num, den {lead}
figure out which has the minus sign; the one with
more op counts should be the one

## bottom_up {doc}
Apply ``F`` to all expressions in an expression tree from the
    bottom up. If ``atoms`` is True, apply ``F`` even if there are no args;
    if ``nonbasic`` is True, try to apply ``F`` to non-Basic objects.
    

## besselsimp.replacer {lead}
TODO
- better algorithm?
- simplify (cos(pi*b)*besselj(b,z) - besselj(-b,z))/sin(pi*b) ...
- use contiguity relations?

## nsimplify#if:tolerance is None {lead}
SymPy's default tolerance for Rationals is 15; other numbers may have
lower tolerances set, so use them to pick the largest tolerance if None
was given

## nsimplify#assign:prec {lead}
XXX should prec be set independent of tolerance or should it be computed
from tolerance?

## nsimplify#if:not (re.is_Number and im.is_Number) {lead}
safety check to make sure that this evaluated to a number

## nsimplify.nsimplify_real#try/if:not (tolerance or full) {lead}
We'll be happy with low precision if a simple fraction

## nsimplify.nsimplify_real#try/if:x and not expr {trail}
don't let x become 0

## nsimplify.nsimplify_real#try/finally/assign:mpmath.mp.dps {lead}
even though there are returns above, this is executed
before leaving

## nsimplify#if:rv != expr or rational is False {lead}
if there was a change or rational is explicitly not wanted
return the value, else return the Rational representation

## _real_to_rational#for:fl in p.atoms(Float)/if:reduce_num is not None/else/if:fl and not r {lead}
e.g. log(3).n() -> log(3) instead of a Rational
