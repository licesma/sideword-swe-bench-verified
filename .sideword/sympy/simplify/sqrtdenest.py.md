---
style: plain
---

## is_sqrt {doc}
Return True if expr is a sqrt, otherwise False.

## _sqrt_match#if:p.is_Number/elif:p.is_Add/assign:v {lead}
to make the process canonical, the argument is included in the tuple
so when the max is selected, it will be the largest arg having a
given depth

## _sqrt_match#if:p.is_Number/elif:p.is_Add/if:nmax[0] == 0/else/assign:depth, _, i {lead}
select r

## _sqrt_match#if:p.is_Number/elif:p.is_Add/if:nmax[0] == 0/else/assign:a1 {lead}
collect terms comtaining r

## _sqrtdenest0 {doc}
Returns expr after denesting its arguments.

## _sqrtdenest0#if:is_sqrt(expr)/if:d is S.One {trail}
n is a square root

## _sqrtdenest1 {doc}
Return denested expr after denesting with simpler methods or, that
    failing, using the denester.

## _sqrtdenest1#assign:d2 {lead}
try a quick numeric denesting

## _sqrtdenest1#if:d2.is_Rational/if:d2.is_positive/else/assign:dr2 {lead}
fourth root case
sqrtdenest(sqrt(3 + 2*sqrt(3))) =
sqrt(2)*3**(1/4)/2 + sqrt(2)*3**(3/4)/2

## _sqrtdenest1#assign:av0 {lead}
now call to the denester

## _sqrt_numeric_denest {doc}
Helper that denest
    $\sqrt{a + b \sqrt{r}}, d^2 = a^2 - b^2 r > 0$

    If it cannot be denested, it returns ``None``.
    

## _sqrt_numeric_denest#if:sqrt_depth(s) < sqrt_depth(r) + 1 or (s**2).is_Rational {lead}
sqrt_depth(res) <= sqrt_depth(s) + 1
sqrt_depth(expr) = sqrt_depth(r) + 2
there is denesting if sqrt_depth(s) + 1 < sqrt_depth(r) + 2
if s**2 is Number there is a fourth root

## sqrt_biquadratic_denest#for:x in (x1, x2) {lead}
look for a solution A with depth 1

## _denester {doc}
Denests a list of expressions that contain nested square roots.

    Explanation
    ===========

    Algorithm based on <http://www.almaden.ibm.com/cs/people/fagin/symb85.pdf>.

    It is assumed that all of the elements of 'nested' share the same
    bottom-level radicand. (This is stated in the paper, on page 177, in
    the paragraph immediately preceding the algorithm.)

    When evaluating all of the arguments in parallel, the bottom-level
    radicand only needs to be denested once. This means that calling
    _denester with x arguments results in a recursive invocation with x+1
    arguments; hence _denester has polynomial complexity.

    However, if the arguments were evaluated separately, each call would
    result in two recursive invocations, and the algorithm would have
    exponential complexity.

    This is discussed in the paper in the middle paragraph of page 179.
    

## _denester#if:av0[0] is None and all(n.is_Number for n in nested) {trail}
no arguments are nested

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/for:f in _subsets(len(nested)) {trail}
test subset 'f' of nested

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/for:f in _subsets(len(nested))/if:sqp.is_Rational/return/item:sqp {trail}
got a perfect square so return its square root.

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/return {lead}
Otherwise, return the radicand from the previous invocation.

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:av0[0] is not None/else/for:v in values/if:v[2] {trail}
Since if b=0, r is not defined

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:av0[0] is not None/else/if:R is None/return {lead}
return the radicand from the previous invocation

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:not any(f[i] for i in range(len(nested)))/else/if:not f[len(nested)] {trail}
Solution denests with square roots

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:not any(f[i] for i in range(len(nested)))/else/if:not f[len(nested)]/if:vad <= 0/return {lead}
return the radicand from the previous invocation.

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:not any(f[i] for i in range(len(nested)))/else/if:not f[len(nested)]/return/item:res {post}
         sign(v[1])*sqrt(_mexpand(v[1]**2*R*vad1/2))), f

## _denester#if:av0[0] is None and all(n.is_Number for n in nested)/else/if:not any(f[i] for i in range(len(nested)))/else/if:not f[len(nested)]/else {trail}
Solution requires a fourth root

## _sqrt_ratcomb.find {lead}
check if there exists a pair of sqrt that can be denested

## _sqrt_ratcomb#assign:cs[i1] {lead}
replace a2 by s/a1
