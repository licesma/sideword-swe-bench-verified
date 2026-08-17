---
style: plain
---

## Sum._eval_is_zero#if:self.function.is_zero or self.has_empty_sequence {lead}
a Sum is only zero if its function is zero or if all terms
cancel out. This only answers whether the summand is zero; if
not then None is returned since we don't analyze whether all
terms cancel out.

## Sum.doit#assign:reps {lead}
first make sure any definite limits have summation
variables with matching assumptions

## Sum.doit#if:reps/if:isinstance(did, tuple) {trail}
when separate=True

## Sum.doit#for:n, limit in enumerate(self.limits)/if:dif == -1/return {lead}
Any summation over an empty set is zero

## Sum.doit#if:hints.get('deep', True)~2/if:not isinstance(f, Piecewise) {lead}
eval_sum could return partially unevaluated
result with Piecewise.  In this case we won't
doit() recursively.

## Sum.eval_zeta_function {doc}

        Check whether the function matches with the zeta function.
        If it matches, then return a `Piecewise` expression because
        zeta function does not converge unless `s > 1` and `q > 0`
        

## Sum._eval_derivative {doc}

        Differentiate wrt x as long as x is not in the free symbols of any of
        the upper or lower limits.

        Explanation
        ===========

        Sum(a*b*x, (x, 1, a)) can be differentiated wrt x or b but not `a`
        since the value of the sum is discontinuous in `a`. In a case
        involving a limit variable, the unevaluated derivative is returned.
        

## Sum._eval_derivative#if:isinstance(x, Symbol) and x not in self.free_symbols {lead}
diff already confirmed that x is in the free symbols of self, but we
don't want to differentiate wrt any free symbol in the upper or lower
limits
XXX remove this test for free_symbols when the default _eval_derivative is in

## Sum._eval_derivative#assign:f, limits {lead}
get limits and the function

## Sum._eval_derivative#if:limits {trail}
f is the argument to a Sum

## Sum._eval_simplify#assign:terms {lead}
split the function into adds

## Sum._eval_simplify#assign:s_t {trail}
Sum Terms

## Sum._eval_simplify#assign:o_t {trail}
Other Terms

## Sum._eval_simplify#for:term in terms/if:term.has(Sum)/assign:subterms {lead}
if there is an embedded sum here
it is of the form x * (Sum(whatever))
hence we make a Mul out of it, and simplify all interior sum terms

## Sum._eval_simplify#for:term in terms/if:term.has(Sum)/for:subterm in subterms/if:isinstance(subterm, Sum) {lead}
go through each term

## Sum._eval_simplify#for:term in terms/if:term.has(Sum)/for:subterm in subterms/if:isinstance(subterm, Sum)/call:out_terms.append {lead}
if it's a sum, simplify it

## Sum._eval_simplify#for:term in terms/if:term.has(Sum)/for:subterm in subterms/if:isinstance(subterm, Sum)/else/call:out_terms.append {lead}
otherwise, add it as is

## Sum._eval_simplify#for:term in terms/if:term.has(Sum)/call:s_t.append {lead}
turn it back into a Mul

## Sum._eval_simplify#import:sympy.simplify.simplify {lead}
next try to combine any interior sums for further simplification

## Sum.is_convergent#if:lower_limit is S.NegativeInfinity {lead}
transform sym -> -sym and swap the upper_limit = S.Infinity
and lower_limit = - upper_limit

## Sum.is_convergent#if:sequence_term.is_Piecewise {lead}
Piecewise function handle

## Sum.is_convergent#if:sequence_term.is_Piecewise/for:func, cond in sequence_term.args/if:cond == True or cond.as_set().sup is S.Infinity {lead}
see if it represents something going to oo

## Sum.is_convergent#try~1 {lead}
\##  -------- Divergence test ----------- ###

## Sum.is_convergent#assign:p_series_test {lead}
\## --------- p-series test (1/n**p) ---------- ###

## Sum.is_convergent#assign:n_log_test {lead}
\## ------------- comparison test ------------- ###
1/(n**p*log(n)**q*log(log(n))**r) comparison

## Sum.is_convergent#try~3 {lead}
\## ------------- Limit comparison test -----------###
(1/n) comparison

## Sum.is_convergent#assign:next_sequence_term {lead}
\## ----------- ratio test ---------------- ###

## Sum.is_convergent#if:lim_ratio == 1 {lead}
\## ---------- Raabe's test -------------- ###

## Sum.is_convergent#if:lim_ratio == 1 {trail}
ratio test inconclusive

## Sum.is_convergent#try~5 {lead}
\## ----------- root test ---------------- ###
lim = Limit(abs(sequence_term)**(1/sym), sym, S.Infinity)

## Sum.is_convergent#assign:dict_val {lead}
\## ------------- alternating series test ----------- ###

## Sum.is_convergent#assign:check_interval {lead}
\## ------------- integral test -------------- ###

## Sum.is_convergent#if:order.expr.is_Mul {lead}
\## ----- Dirichlet and bounded times convergent tests ----- ###
TODO

Dirichlet_test
https://en.wikipedia.org/wiki/Dirichlet%27s_test

Bounded times convergent test
It is based on comparison theorems for series.
In particular, if the general term of a series can
be written as a product of two terms a_n and b_n
and if a_n is bounded and if Sum(b_n) is absolutely
convergent, then the original series Sum(a_n * b_n)
is absolutely convergent and so convergent.

The following code can grows like 2**n where n is the
number of args in order.expr
Possibly combined with the potentially slow checks
inside the loop, could make this test extremely slow
for larger summation expressions.

## Sum.is_convergent#if:order.expr.is_Mul/assign:m {lead}
\## -------------- Dirichlet tests -------------- ###

## Sum.is_convergent._bounded_convergent_test {lead}
\## -------- bounded times convergent test ---------###

## Sum.euler_maclaurin#if:m/if:not eps or f.is_polynomial(i)/else/if:term/if:test == True/elif:not (test == False)/return {lead}
a symbolic Relational class, can't go further

## telescopic {doc}

    Tries to perform the summation using the telescopic property.

    Return None if not possible.
    

## telescopic#assign:k {lead}
We want to solve(L.subs(i, i + m) + R, m)
First we try a simple match since this does things that
solve doesn't do, e.g. solve(cos(k+m)-cos(k), m) gives
a more complicated solution than m == 0.

## telescopic#if:sol and k in sol/if:not (s.is_Integer and L.subs(i, i + s) + R == 0)/assign:s {lead}
invalid match or match didn't work

## telescopic#if:s is None {lead}
But there are things that match doesn't do that solve
can do, e.g. determine that 1/(x + m) = 1/(1 - x) when m = 1

## eval_sum#if:isinstance(f, Piecewise)~1/if:not any(i in arg.args[1].free_symbols for arg in f.args)/assign:newargs {lead}
Piecewise conditions do not depend on the dummy summation variable,
therefore we can fold:     Sum(Piecewise((e, c), ...), limits)
                       --> Piecewise((Sum(e, limits), c), ...)

## eval_sum#if:definite and (dif < 100) {lead}
Doing it directly may be faster if there are very few terms.

## eval_sum#assign:value {lead}
Try to do it symbolically. Even when the number of terms is
known, this can save time when b-a is big.

## eval_sum#if:definite {lead}
Do it directly

## eval_sum_direct {doc}

    Evaluate expression directly, but perform some simple checks first
    to possibly result in a smaller expression and faster execution.
    

## eval_sum_direct#if:expr.is_Mul {lead}
Linearity

## eval_sum_direct#if:expr.is_Mul/assign:without_i, with_i {lead}
Try factor out everything not including i

## eval_sum_direct#if:expr.is_Mul/if:without_i != 1/else/assign:L, R {lead}
Try term by term

## eval_sum_direct#try {lead}
do this whether its an Add or Mul
e.g. apart(1/(25*i**2 + 45*i + 14)) and
apart(1/((5*i + 2)*(5*i + 7))) ->
-1/(5*(5*i + 7)) + 1/(5*(5*i + 2))

## eval_sum_direct#try/assign:expr/arg:expr {trail}
see if it becomes an Add

## eval_sum_direct#if:expr.is_Add/assign:without_i, with_i {lead}
Try factor out everything not including i

## eval_sum_direct#if:expr.is_Add/if:without_i != 0/else/assign:L, R {lead}
Try term by term

## eval_sum_symbolic#if:f.is_Mul {lead}
Linearity

## eval_sum_symbolic#if:f.is_Mul/assign:without_i, with_i {lead}
Try factor out everything not including i

## eval_sum_symbolic#if:f.is_Mul/if:without_i != 1/else/assign:L, R {lead}
Try term by term

## eval_sum_symbolic#try {lead}
do this whether its an Add or Mul
e.g. apart(1/(25*i**2 + 45*i + 14)) and
apart(1/((5*i + 2)*(5*i + 7))) ->
-1/(5*(5*i + 7)) + 1/(5*(5*i + 2))

## eval_sum_symbolic#if:f.is_Add/assign:without_i, with_i {lead}
Try factor out everything not including i

## eval_sum_symbolic#if:f.is_Add/if:without_i != 0/else/assign:lsum {lead}
Try term by term

## eval_sum_symbolic#assign:n {lead}
Polynomial terms with Faulhaber's formula

## eval_sum_symbolic#if:not (a.has(S.Infinity, S.NegativeInfinity) or b.has(S.Infinity, S.NegativeInfinity))/assign:c1 {lead}
Geometric terms

## eval_sum_symbolic#if:not (a.has(S.Infinity, S.NegativeInfinity) or b.has(S.Infinity, S.NegativeInfinity))/assign:e {lead}
Here we first attempt powsimp on f for easier matching with the
exponential pattern, and attempt expansion on the exponent for easier
matching with the linear pattern.

## _eval_sum_hyper {doc}
 Returns (res, cond). Sums from a to oo. 

## _eval_sum_hyper#assign:ap {lead}
Add "1" to numerator parameters, to account for implicit n! in
hypergeometric series.

## eval_sum_hyper#if:(b - a).is_Integer/return {lead}
We are never going to do better than doing the sum in the obvious way

## eval_sum_hyper#if:b != S.Infinity/if:a is S.NegativeInfinity/else/assign:res1 {lead}
check that no extra illegals are introduced

## eval_sum_hyper#assign:res {lead}
Now b == oo, a != -oo

## eval_sum_residue.is_even_function {doc}
Test if the rational function is an even function

## eval_sum_residue#assign:z {lead}
Need a dummy symbol with no assumptions set for get_residue_factor

## eval_sum_residue#if:f.free_symbols - set([i]) {lead}
We don't know how to deal with symbolic constants in summand

## eval_sum_residue#if:a != S.NegativeInfinity and b != S.Infinity {lead}
Quick exit heuristic for the sums which doesn't have infinite range

## eval_sum_residue#if:not is_even_function(numer, denom)/assign:shift {lead}
Try shifting summation and check if the summand can be made
and even function from the origin.
Sum(f(n), (n, a, b)) => Sum(f(n + s), (n, a - s, b - s))

## eval_sum_residue#if:int_roots/if:not len(int_roots) == int_roots_max - int_roots_min + 1 {lead}
Integer valued poles must be next to each other
and also symmetric from origin (Because the function is even)

## eval_sum_residue#if:int_roots/if:a <= max(int_roots) {lead}
Check whether the summation indices contain poles

## eval_sum_residue#if:not int_roots/assign:half_sum {lead}
Compute Sum(f, (i, 0, oo)) by adding a extraneous evaluation
at the origin.

## eval_sum_residue#if:not int_roots/assign:extraneous_neg {lead}
Add and subtract extraneous evaluations

## eval_sum_residue#assign:half_sum {lead}
Compute Sum(f, (i, min(poles) + 1, oo))

## eval_sum_residue#assign:extraneous {lead}
Subtract extraneous evaluations

## _dummy_with_inherited_properties_concrete {doc}

    Return a Dummy symbol that inherits as many assumptions as possible
    from the provided symbol and limits.

    If the symbol already has all True assumption shared by the limits
    then return None.
    
