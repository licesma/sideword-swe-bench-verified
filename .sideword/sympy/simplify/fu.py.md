---
style: plain
---

## TR0 {lead}
================== Fu-like tools ===========================

## TR0 {doc}
Simplification of rational polynomials, trying to simplify
    the expression, e.g. combine things like 3*x + 2*x, etc....
    

## TR0#return {lead}
although it would be nice to use cancel, it doesn't work
with noncommutatives

## TR2i.f.ok#return {lead}
initial filtering of factors

## TR2i.f.factorize {lead}
factoring if necessary

## TR2i.f#assign:t {lead}
joining

## TR3.f {lead}
Negative argument (already automatic for funcs like sin(-x) -> -sin(x)
but more complicated expressions can use it, too). Also, trig angles
between pi/4 and pi/2 are not reduced to an angle between 0 and pi/4.
The following are automatically handled:
  Argument of type: pi/2 +/- angle
  Argument of type: pi +/- angle
  Argument of type : 2k*pi +/- angle

## TR4#return {lead}
special values at 0, pi/6, pi/4, pi/3, pi/2 already handled

## _TR56._f#if:not (rv.is_Pow and rv.base.func == f) {lead}
I'm not sure if this transformation should target all even powers
or only those expressible as powers of 2. Also, should it only
make the changes in powers that appear in sums -- making an isolated
change is not going to allow a simplification as far as I can tell.

## TR8.f#for:a in ordered(Mul.make_args(rv))/if:a.func in (cos, sin)/elif:a.is_Pow and a.exp.is_Integer and a.exp > 0 and a.base.func in (cos, sin)/call:args[type(a.base)].extend {lead}
XXX this is ok but pathological expression could be handled
more efficiently as in TRmorrie

## TR9.f.do#param:rv {post}
cos(a)+/-cos(b) can be combined into a product of cosines and
sin(a)+/-sin(b) can be combined into a product of cosine and
sine.

If there are more than two args, the pairs which "work" will
have a gcd extractable and the remaining two terms will have
the above structure -- all pairs must be checked to find the
ones that work. args that don't have a common set of symbols
are skipped since this doesn't lead to a simpler formula and
also has the arbitrariness of combining, for example, the x
and y term instead of the y and z term in something like
cos(x) + cos(y) + cos(z).

## TR9.f.do#if:len(args) != 2/for:i in range(len(args))/for:j in range(i + 1, len(args))/if:new != was/assign:args[i] {trail}
update in place

## TR9.f.do#if:len(args) != 2/for:i in range(len(args))/for:j in range(i + 1, len(args))/if:new != was/break {trail}
go to next i

## TR9.f.do#assign:split {lead}
two-arg Add

## TR9.f.do#if:iscos {lead}
application of rule if possible

## TR9.f#return/arg:rv {trail}
DON'T sift by free symbols

## TR10i.f.do#param:rv {post}
args which can be expressed as A*(cos(a)*cos(b)+/-sin(a)*sin(b))
or B*(cos(a)*sin(b)+/-cos(b)*sin(a)) can be combined into
A*f(a+/-b) where f is either sin or cos.

If there are more than two args, the pairs which "work" will have
a gcd extractable and the remaining two terms will have the above
structure -- all pairs must be checked to find the ones that
work.

## TR10i.f.do#if:len(args) != 2/for:i in range(len(args))/for:j in range(i + 1, len(args))/if:new != was/assign:args[i] {trail}
update in place

## TR10i.f.do#if:len(args) != 2/for:i in range(len(args))/for:j in range(i + 1, len(args))/if:new != was/break {trail}
go to next i

## TR10i.f.do#assign:split {lead}
two-arg Add

## TR10i.f.do#if:same {lead}
identify and get c1 to be cos then apply rule if possible

## TR10i.f.do#if:same {trail}
coscos, sinsin

## TR10i.f.do#if:same/else {trail}
cossin, cossin

## TR10i.f#while:rv.is_Add {lead}
need to check for inducible pairs in ratio of sqrt(3):1 that
appeared in different lists when sorting by coefficient

## TR10i.f#while:rv.is_Add/assign:args {lead}
no need to check all pairs -- just check for the onees
that have the right ratio

## TR10i.f#while:rv.is_Add/if:args/else/assign:rv/arg:rv {trail}
final pass to resolve any new inducible pairs

## TR11.f#if:base/elif:not rv.args[0].is_Number/assign:c, m {lead}
make a change if the leading coefficient's numerator is
divisible by 2

## _TR11.f.sincos_args#assign:args {lead}
find arguments of sin and cos that
appears as bases in args of flat
and have Integer exponents

## _TR11.f.handle_match#for:narg in num_args[sin] {lead}
for arg in sin args of num_args, look for arg/2
in den_args and pass this half-angle to TR11
for handling in rv

## _TR11.f#assign:rv~1 {lead}
sin in num, sin or cos in den

## _TR11.f#assign:rv~2 {lead}
sin in den, sin or cos in num

## TR13.f#assign:args~1 {lead}
XXX handle products of powers? or let power-reducing handle it?

## TRmorrie.f#for:a in args/while:c/if:k > 1/assign:take {lead}
see how many times this can be taken

## TRmorrie.f#for:a in args/while:c/if:k > 1/for:i in range(k)~2 {lead}
update exponent counts

## TR14.f#if:first/assign:n, d {lead}
sort them by location in numerator and denominator
so the code below can just deal with positive exponents

## TR14.f#assign:process~2 {lead}
sort them to get like terms next to each other

## TR14.f#assign:nother {lead}
keep track of whether there was any change

## TR14.f#assign:keys {lead}
access keys

## TR14.f#while:process/if:process/if:A[e].is_Number and B[e].is_Number/if:A[f] == B[f] {lead}
both exponents are numbers

## TR14.f#while:process/if:process/if:A[e].is_Number and B[e].is_Number/if:A[f] == B[f]/if:A[si] != B[si]/if:B[e] != take {lead}
reinsert any remainder
the B will likely sort after A so check it first

## TR14.f#while:process/if:process/if:A[e].is_Number and B[e].is_Number/elif:A[e] == B[e]/if:A[f] == B[f] {lead}
both exponents are equal symbols

## TR14.f#while:process/call:other.append {lead}
either we are done or neither condition above applied

## <module>#if:SYMPY_DEBUG {lead}
============== end of basic Fu-like tools =====================

## CTR1 {lead}
tuples are chains  --  (f, g) -> lambda x: g(f(x))
lists are choices  --  [f, g] -> lambda x: min(f(x), g(x), key=objective)

## RL2 {lead}
XXX it's a little unclear how this one is to be implemented
see Fu paper of reference, page 7. What is the Union symbol referring to?
The diagram shows all these as one chain of transformations, but the
text refers to them being applied independently. Also, a break
if L starts to increase has not been implemented.

## process_common_addends {doc}
Apply ``do`` to addends of ``rv`` that (if ``key1=True``) share at least
    a common absolute value of their coefficient and the value of ``key2`` when
    applied to the argument. If ``key1`` is False ``key2`` must be supplied and
    will be the only key applied.
    

## process_common_addends#assign:absc {lead}
collect by absolute value of coefficient and key2

## process_common_addends#if:key1/for:a in rv.args/if:c < 0/assign:a {trail}
put the sign on `a`

## trig_split.pow_cos_sin {doc}
Return ``a`` as a tuple (r, c, s) such that
        ``a = (r or 1)*(c or 1)*(s or 1)``.

        Three arguments are returned (radical, c-factor, s-factor) as
        long as the conditions set by ``two`` are met; otherwise None is
        returned. If ``two`` is True there will be one or two non-None
        values in the tuple: c and s or c and r or s and r or s or c with c
        being a cosine function (if possible) else a sine, and s being a sine
        function (if possible) else oosine. If ``two`` is False then there
        will only be a c or s term in the tuple.

        ``two`` also require that either two cos and/or sin be present (with
        the condition that if the functions are the same the arguments are
        different or vice versa) or that a single cosine or a single sine
        be present with an optional radical.

        If the above conditions dictated by ``two`` are not met then None
        is returned.
        

## trig_split.pow_cos_sin#if:a.is_Mul/if:isinstance(a, cos)/elif:a.is_Pow and a.exp is S.Half {trail}
autoeval doesn't allow -1/2

## trig_split#assign:m~1 {lead}
get the parts

## trig_split#if:(not ca) and cb or ca and isinstance(ca, sin) {lead}
check them

## trig_split#if:not two {trail}
need cos(x) and cos(y) or sin(x) and sin(y)

## as_f_sign_1#assign:a, b~1 {lead}
exact match

## as_f_sign_1#assign:a, b~2 {lead}
gcd match

## _osborne {doc}
Replace all hyperbolic functions with trig functions using
    the Osborne rule.

    Notes
    =====

    ``d`` is a dummy variable to prevent automatic evaluation
    of trigonometric/hyperbolic functions.


    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Hyperbolic_function
    

## _osbornei {doc}
Replace all trig functions with hyperbolic functions using
    the Osborne rule.

    Notes
    =====

    ``d`` is a dummy variable to prevent automatic evaluation
    of trigonometric/hyperbolic functions.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Hyperbolic_function
    

## hyper_as_trig#assign:trigs {lead}
mask off trig functions

## hyper_as_trig#assign:reps~2 {lead}
get inversion substitutions in place
