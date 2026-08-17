---
style: plain
---

## <module> {doc}

Limits
======

Implemented according to the PhD thesis
http://www.cybertester.com/data/gruntz.pdf, which contains very thorough
descriptions of the algorithm including many examples.  We summarize here
the gist of it.

All functions are sorted according to how rapidly varying they are at
infinity using the following rules. Any two functions f and g can be
compared using the properties of L:

L=lim  log|f(x)| / log|g(x)|           (for x -> oo)

We define >, < ~ according to::

    1. f > g .... L=+-oo

        we say that:
        - f is greater than any power of g
        - f is more rapidly varying than g
        - f goes to infinity/zero faster than g

    2. f < g .... L=0

        we say that:
        - f is lower than any power of g

    3. f ~ g .... L!=0, +-oo

        we say that:
        - both f and g are bounded from above and below by suitable integral
          powers of the other

Examples
========
::
    2 < x < exp(x) < exp(x**2) < exp(exp(x))
    2 ~ 3 ~ -5
    x ~ x**2 ~ x**3 ~ 1/x ~ x**m ~ -x
    exp(x) ~ exp(-x) ~ exp(2x) ~ exp(x)**2 ~ exp(x+exp(-x))
    f ~ 1/f

So we can divide all the functions into comparability classes (x and x^2
belong to one class, exp(x) and exp(-x) belong to some other class). In
principle, we could compare any two functions, but in our algorithm, we
do not compare anything below the class 2~3~-5 (for example log(x) is
below this), so we set 2~3~-5 as the lowest comparability class.

Given the function f, we find the list of most rapidly varying (mrv set)
subexpressions of it. This list belongs to the same comparability class.
Let's say it is {exp(x), exp(2x)}. Using the rule f ~ 1/f we find an
element "w" (either from the list or a new one) from the same
comparability class which goes to zero at infinity. In our example we
set w=exp(-x) (but we could also set w=exp(-2x) or w=exp(-3x) ...). We
rewrite the mrv set using w, in our case {1/w, 1/w^2}, and substitute it
into f. Then we expand f into a series in w::

    f = c0*w^e0 + c1*w^e1 + ... + O(w^en),       where e0<e1<...<en, c0!=0

but for x->oo, lim f = lim c0*w^e0, because all the other terms go to zero,
because w goes to zero faster than the ci and ei. So::

    for e0>0, lim f = 0
    for e0<0, lim f = +-oo   (the sign depends on the sign of c0)
    for e0=0, lim f = lim c0

We need to recursively compute limits at several places of the algorithm, but
as is shown in the PhD thesis, it always finishes.

Important functions from the implementation:

compare(a, b, x) compares "a" and "b" by computing the limit L.
mrv(e, x) returns list of most rapidly varying (mrv) subexpressions of "e"
rewrite(e, Omega, x, wsym) rewrites "e" in terms of w
leadterm(f, x) returns the lowest power term in the series of f
mrv_leadterm(e, x) returns the lead term (c0, e0) for e
limitinf(e, x) computes lim e  (for x->oo)
limit(e, z, z0) computes any limit by converting it to the case x->oo

All the functions are really simple and straightforward except
rewrite(), which is the most difficult/complex part of the algorithm.
When the algorithm fails, the bugs are usually in the series expansion
(i.e. in SymPy) or in rewrite.

This code is almost exact rewrite of the Maple code inside the Gruntz
thesis.

Debugging
---------

Because the gruntz algorithm is highly recursive, it's difficult to
figure out what went wrong inside a debugger. Instead, turn on nice
debug prints by defining the environment variable SYMPY_DEBUG. For
example:

[user@localhost]: SYMPY_DEBUG=True ./bin/isympy

In [1]: limit(sin(x)/x, x, 0)
limitinf(_x*sin(1/_x), _x) = 1
+-mrv_leadterm(_x*sin(1/_x), _x) = (1, 0)
| +-mrv(_x*sin(1/_x), _x) = set([_x])
| | +-mrv(_x, _x) = set([_x])
| | +-mrv(sin(1/_x), _x) = set([_x])
| |   +-mrv(1/_x, _x) = set([_x])
| |     +-mrv(_x, _x) = set([_x])
| +-mrv_leadterm(exp(_x)*sin(exp(-_x)), _x, set([exp(_x)])) = (1, 0)
|   +-rewrite(exp(_x)*sin(exp(-_x)), set([exp(_x)]), _x, _w) = (1/_w*sin(_w), -_x)
|     +-sign(_x, _x) = 1
|     +-mrv_leadterm(1, _x) = (1, 0)
+-sign(0, _x) = 0
+-limitinf(1, _x) = 1

And check manually which line is wrong. Then go to the source code and
debug this function to figure out the exact problem.



## compare {doc}
Returns "<" if a<b, "=" for a == b, ">" for a>b

## compare#assign:la, lb {lead}
log(exp(...)) must always be simplified here for termination

## SubsSet {doc}

    Stores (expr, dummy) pairs, and how to rewrite expr-s.

    Explanation
    ===========

    The gruntz algorithm needs to rewrite certain expressions in term of a new
    variable w. We cannot use subs, because it is just too smart for us. For
    example::

        > Omega=[exp(exp(_p - exp(-_p))/(1 - 1/_p)), exp(exp(_p))]
        > O2=[exp(-exp(_p) + exp(-exp(-_p))*exp(_p)/(1 - 1/_p))/_w, 1/_w]
        > e = exp(exp(_p - exp(-_p))/(1 - 1/_p)) - exp(exp(_p))
        > e.subs(Omega[0],O2[0]).subs(Omega[1],O2[1])
        -1/w + exp(exp(p)*exp(-exp(-p))/(1 - 1/p))

    is really not what we want!

    So we do it the hard way and keep track of all the things we potentially
    want to substitute by dummy variables. Consider the expression::

        exp(x - exp(-x)) + exp(x) + x.

    The mrv set is {exp(x), exp(-x), exp(x - exp(-x))}.
    We introduce corresponding dummy variables d1, d2, d3 and rewrite::

        d3 + d1 + x.

    This class first of all keeps track of the mapping expr->variable, i.e.
    will at this stage be a dictionary::

        {exp(x): d1, exp(-x): d2, exp(x - exp(-x)): d3}.

    [It turns out to be more convenient this way round.]
    But sometimes expressions in the mrv set have other expressions from the
    mrv set as subexpressions, and we need to keep track of that as well. In
    this case, d3 is really exp(x - d2), so rewrites at this stage is::

        {d3: exp(x-d2)}.

    The function rewrite uses all this information to correctly rewrite our
    expression in terms of w. In this case w can be chosen to be exp(-x),
    i.e. d2. The correct rewriting then is::

        exp(-w)/w + 1/w + x.
    

## SubsSet.do_subs {doc}
Substitute the variables with expressions

## SubsSet.meets {doc}
Tell whether or not self and s2 have non-empty intersection

## SubsSet.union {doc}
Compute the union of self and s2, adjusting exps

## SubsSet.copy {doc}
Create a shallow copy of SubsSet

## mrv {doc}
Returns a SubsSet of most rapidly varying (mrv) subexpressions of 'e',
       and e rewritten in terms of these

## mrv#if:not e.has(x)/elif:e.is_Mul or e.is_Add/assign:i, d/arg:x {trail}
throw away x-independent terms

## mrv#if:not e.has(x)/elif:isinstance(e, exp) or (e.is_Pow and e.base == S.Exp1)/if:isinstance(e.exp, log) {lead}
We know from the theory of this algorithm that exp(log(...)) may always
be simplified here, and doing so is vital for termination.

## mrv#if:not e.has(x)/elif:isinstance(e, exp) or (e.is_Pow and e.base == S.Exp1)/assign:li {lead}
if a product has an infinite factor the result will be
infinite if there is no zero, otherwise NaN; here, we
consider the result infinite if any factor is infinite

## mrv#if:not e.has(x)/elif:e.is_Function/if:len(l2) != 1/raise:NotImplementedError {lead}
e.g. something like BesselJ(x, x)

## mrv_max3 {doc}

    Computes the maximum of two sets of expressions f and g, which
    are in the same comparability class, i.e. max() compares (two elements of)
    f and g and returns either (f, expsf) [if f is larger], (g, expsg)
    [if g is larger] or (union, expsboth) [if f, g are of the same class].
    

## mrv_max1 {doc}
Computes the maximum of two sets of expressions f and g, which
    are in the same comparability class, i.e. mrv_max1() compares (two elements of)
    f and g and returns the set, which is in the higher comparability class
    of the union of both, if they have the same order of variation.
    Also returns exps, with the appropriate substitutions made.
    

## sign {doc}

    Returns a sign of an expression e(x) for x->oo.

    ::

        e >  0 for x sufficiently large ...  1
        e == 0 for x sufficiently large ...  0
        e <  0 for x sufficiently large ... -1

    The result of this function is currently undefined if e changes sign
    arbitrarily often for arbitrarily large x (e.g. sin(x)).

    Note that this returns zero only if e is *constantly* zero
    for x sufficiently large. [If e is constant, of course, this is just
    the same thing as the sign of e.]
    

## sign#assign:c0, e0 {lead}
if all else fails, do it the hard way

## limitinf {doc}
Limit e(x) for x-> oo.

    Explanation
    ===========

    If ``leadsimp`` is True, an attempt is made to simplify the leading
    term of the series expansion of ``e``. That may succeed even if
    ``e`` cannot be simplified.
    

## limitinf#param:e {post}
rewrite e in terms of tractable functions only

## limitinf#if:not e.has(x)/return {trail}
e is a constant

## limitinf#if:not x.is_positive or x.is_integer/assign:p {lead}
We make sure that x.is_positive is True and x.is_integer is None
so we get all the correct mathematical behavior from the expression.
We need a fresh variable.

## limitinf#if:sig == 1/return {trail}
e0>0: lim f = 0

## limitinf#if:sig == 1/elif:sig == -1 {trail}
e0<0: lim f = +-oo (the sign depends on the sign of c0)

## limitinf#if:sig == 1/elif:sig == -1/if:s == 0 {lead}
the leading term shouldn't be 0:

## limitinf#if:sig == 1/elif:sig == 0/return/arg:c0 {trail}
e0=0: lim f = lim c0

## calculate_series {doc}
 Calculates at least one term of the series of ``e`` in ``x``.

    This is a place that fails most often, so it is in its own function.
    

## calculate_series#for:t in e.lseries(x, logx=logx)/assign:t~1 {lead}
bottom_up function is required for a specific case - when e is
-exp(p/(p + 1)) + exp(-p**2/(p + 1) + p)

## calculate_series#for:t in e.lseries(x, logx=logx)/assign:t~2 {lead}
And the expression
`(-sin(1/x) + sin((x + exp(x))*exp(-x)/x))*exp(x)`
from the first test of test_gruntz_eval_special needs to
be expanded. But other forms need to be have at least
factor_terms applied. `factor` accomplishes both and is
faster than using `factor_terms` for the gruntz suite. It
does not appear that use of `cancel` is necessary.
t = cancel(t, expand=False)

## mrv_leadterm {doc}
Returns (c0, e0) for e.

## mrv_leadterm#if:not Omega/return {lead}
e really does not depend on x after simplification

## mrv_leadterm#if:x in Omega/assign:Omega_up {lead}
move the whole omega up (exponentiate each term):

## mrv_leadterm#if:x in Omega/assign:Omega {lead}
NOTE: there is no need to move this down!

## mrv_leadterm#assign:w {lead}

The positive dummy, w, is used here so log(w*2) etc. will expand;
a unique dummy is needed in this algorithm

For limits of complex functions, the algorithm would have to be
improved, or just find limits of Re and Im components separately.


## mrv_leadterm#try/except:(ValueError, PoleError)/if:lt[0].has(w) {lead}
as_coeff_exponent won't always split in required form. It may simply
return (f, 0) when a better form may be obtained. Example (-x)**(-pi)
can be written as (-1**(-pi), -pi) which as_coeff_exponent does not return

## build_expression_tree {doc}
 Helper function for rewrite.

    We need to sort Omega (mrv set) so that we replace an expression before
    we replace any expression in terms of which it has to be rewritten::

        e1 ---> e2 ---> e3
                 \
                  -> e4

    Here we can do e1, e2, e3, e4 or e1, e2, e4, e3.
    To do this we assemble the nodes into a tree, and sort them by height.

    This function builds the tree, rewrites then sorts the nodes.
    

## rewrite {doc}
e(x) ... the function
    Omega ... the mrv set
    wsym ... the symbol which is going to be used for w

    Returns the rewritten e in terms of w and log(w). See test_rewrite1()
    for examples and correct results.
    

## rewrite#for:t in Omega.keys() {lead}
all items in Omega must be exponentials

## rewrite#for:g, _ in Omega {lead}
make sure we know the sign of each exp() term; after the loop,
g is going to be the "w" - the simplest one in the mrv set

## rewrite#if:sig == 1~1/assign:wsym {trail}
if g goes to oo, substitute 1/w

## rewrite#assign:O2 {lead}
O2 is a list, which results by rewriting each item in Omega using "w"

## rewrite#import:sympy.simplify.powsimp {lead~1}
Remember that Omega contains subexpressions of "e". So now we find
them in "e" and substitute them for our rewriting, stored in O2

## rewrite#import:sympy.simplify.powsimp {lead~2}
the following powsimp is necessary to automatically combine exponentials,
so that the .xreplace() below succeeds:
TODO this should not be necessary

## rewrite#assign:logw~1 {lead}
finally compute the logarithm of w (logw).

## rewrite#if:sig == 1~2/assign:logw {trail}
log(w)->log(1/w)=-log(w)

## rewrite#assign:exponent {lead}
Some parts of SymPy have difficulty computing series expansions with
non-integral exponents. The following heuristic improves the situation:

## gruntz {doc}

    Compute the limit of e(z) at the point z0 using the Gruntz algorithm.

    Explanation
    ===========

    ``z0`` can be any expression, including oo and -oo.

    For ``dir="+"`` (default) it calculates the limit from the right
    (z->z0+) and for ``dir="-"`` the limit from the left (z->z0-). For infinite z0
    (oo or -oo), the dir argument does not matter.

    This algorithm is fully described in the module docstring in the gruntz.py
    file. It relies heavily on the series expansion. Most frequently, gruntz()
    is only used if the faster limit() function (which uses heuristics) fails.
    

## gruntz#assign:r {lead}
convert all limits to the limit z->oo; sign of z is handled in limitinf

## gruntz#return {lead}
This is a bit of a heuristic for nice results... we always rewrite
tractable functions in terms of familiar intractable ones.
It might be nicer to rewrite the exactly to what they were initially,
but that would take some work to implement.
