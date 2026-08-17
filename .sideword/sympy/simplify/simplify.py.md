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

## simplify#if:inverse and expr.has(Function)/if:not expr.args {trail}
simplified to atomic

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

## logcombine.f#if:len(other) == 1 and isinstance(other[0], log) {lead}
if there is only one log in other, put it with the
good logs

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

## nc_simplify._overlaps {lead}
=========== Auxiliary functions ========================

## nc_simplify._overlaps#assign:m {lead}
Calculate a list of lists m such that m[i][j] contains the lengths
of all possible overlaps between args[:i+1] and args[i+1+j:].
An overlap is a suffix of the prefix that matches a prefix
of the suffix.
For example, let expr=c*a*b*a*b*a*b*a*b. Then m[3][0] contains
the lengths of overlaps of c*a*b*a*b with a*b*a*b. The overlaps
are a*b*a*b, a*b and the empty word so that m[3][0]=[4,2,0].
All overlaps rather than only the longest one are recorded
because this information helps calculate other overlap lengths.

## nc_simplify._reduce_inverses#assign:inv_tot {lead}
replace consecutive negative powers by an inverse
of a product of positive powers, e.g. a**-1*b**-1*c
will simplify to (a*b)**-1*c;
return that new args list and the number of negative
powers in it (inv_tot)

## nc_simplify._reduce_inverses#assign:inv_tot {trail}
total number of inverses

## nc_simplify.get_score#if:isinstance(s, _Pow) {lead}
compute the number of arguments of s
(including in nested expressions) overall
but ignore exponents

## nc_simplify.compare#if:s != alt_s and get_score(alt_s) < get_score(s) {lead}
compare two possible simplifications and return a
"better" one

## nc_simplify.compare {post}
========================================================

## nc_simplify#if:isinstance(expr, _Pow)/else/assign:c_args, args {lead}
get the non-commutative part

## nc_simplify#assign:invert {lead}
if most arguments are negative, work with the inverse
of the expression, e.g. a**-1*b*a**-1*c**-1 will become
(c*a*b**-1*a)**-1 at the end so can work with c*a*b**-1*a

## nc_simplify#assign:simps {lead}
simps will be {subterm: end} where `end` is the ending
index of a sequence of repetitions of subterm;
this is for not wasting time with subterms that are part
of longer, already considered sequences

## nc_simplify#assign:max_simp_coeff {lead}
the simplification coefficient is the number of
arguments by which contracting a given sequence
would reduce the word; e.g. in a*b*a*b*c*a*b*c,
contracting a*b*a*b to (a*b)**2 removes 3 arguments
while a*b*c*a*b*c to (a*b*c)**2 removes 6. It's
better to contract the latter so simplification
with a maximum simplification coefficient will be chosen

## nc_simplify#assign:simp {trail}
information about future simplification

## nc_simplify#for:i in range(1, len(args))/assign:l {trail}
length of a subterm

## nc_simplify#for:i in range(1, len(args))/assign:p {trail}
the power of a subterm

## nc_simplify#for:i in range(1, len(args))/assign:start {trail}
starting index of the repeated sequence

## nc_simplify#for:i in range(1, len(args))/assign:end {trail}
ending index of the repeated sequence

## nc_simplify#for:i in range(1, len(args))/if:i == len(args)-1 or rep == [0]/if:isinstance(args[i], _Pow) and not isinstance(args[i].args[0], _Symbol) {lead}
no subterm is repeated at this stage, at least as
far as the arguments are concerned - there may be
a repetition if powers are taken into account

## nc_simplify#for:i in range(1, len(args))/if:i == len(args)-1 or rep == [0]/if:isinstance(args[i], _Pow) and not isinstance(args[i].args[0], _Symbol)/if:args[i-l:i] == subterm/assign:p {lead}
e.g. a*b in a*b*(a*b)**2 is not repeated
in args (= [a, b, (a*b)**2]) but it
can be matched here

## nc_simplify#for:i in range(1, len(args))/if:i == len(args)-1 or rep == [0]/if:isinstance(args[i], _Pow) and not isinstance(args[i].args[0], _Symbol)/if:args[i+1:i+1+l] == subterm/assign:p {lead}
e.g. a*b in (a*b)**2*a*b

## nc_simplify#for:i in range(1, len(args))/if:i == len(args)-1 or rep == [0]/else/assign:l {trail}
length of the longest repeated subterm at this point

## nc_simplify#for:i in range(1, len(args))/if:subterm in simps and simps[subterm] >= start/continue {lead}
the subterm is part of a sequence that
has already been considered

## nc_simplify#for:i in range(1, len(args))/while:end < len(args) {lead}
count how many times it's repeated

## nc_simplify#for:i in range(1, len(args))/while:end < len(args)/if:l in m[end-1][0]/elif:isinstance(args[end], _Pow) and args[end].args[0].args == subterm/assign:p {lead}
for cases like a*b*a*b*(a*b)**2*a*b

## nc_simplify#for:i in range(1, len(args))/assign:pre_exp {lead}
see if another match can be made, e.g.
for b*a**2 in b*a**2*b*a**3 or a*b in
a**2*b*a*b

## nc_simplify#for:i in range(1, len(args))/if:post_exp and exp % 2 == 0 and start > 0 {lead}
Consider a*b*a**2*b*a**2*b*a:
b*a**2 is explicitly repeated, but note
that in this case a*b*a is also repeated
so there are two possible simplifications:
a*(b*a**2)**3*a**-1 or (a*b*a)**3
The latter is obviously simpler.
But in a*b*a**2*b**2*a**2 the simplifications are
a*(b*a**2)**2 and (a*b*a)**3*a in which case
it's better to stick with the shorter subterm

## nc_simplify#if:simp/if:pre != 1 or post != 1/assign:simp {lead}
new simplifications may be possible but no need
to recurse over arguments

## nc_simplify#if:not isinstance(expr, MatrixExpr) {lead}
see if factor_nc(expr) is simplified better
