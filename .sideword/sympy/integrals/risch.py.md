---
style: plain
---

## <module> {doc}

The Risch Algorithm for transcendental function integration.

The core algorithms for the Risch algorithm are here.  The subproblem
algorithms are in the rde.py and prde.py files for the Risch
Differential Equation solver and the parametric problems solvers,
respectively.  All important information concerning the differential extension
for an integrand is stored in a DifferentialExtension object, which in the code
is usually called DE.  Throughout the code and Inside the DifferentialExtension
object, the conventions/attribute names are that the base domain is QQ and each
differential extension is x, t0, t1, ..., tn-1 = DE.t. DE.x is the variable of
integration (Dx == 1), DE.D is a list of the derivatives of
x, t1, t2, ..., tn-1 = t, DE.T is the list [x, t1, t2, ..., tn-1], DE.t is the
outer-most variable of the differential extension at the given level (the level
can be adjusted using DE.increment_level() and DE.decrement_level()),
k is the field C(x, t0, ..., tn-2), where C is the constant field.  The
numerator of a fraction is denoted by a and the denominator by
d.  If the fraction is named f, fa == numer(f) and fd == denom(f).
Fractions are returned as tuples (fa, fd).  DE.d and DE.t are used to
represent the topmost derivation and extension variable, respectively.
The docstring of a function signifies whether an argument is in k[t], in
which case it will just return a Poly in t, or in k(t), in which case it
will return the fraction (fa, fd). Other variable names probably come
from the names used in Bronstein's book.


## integer_powers#assign:terms {lead~1}
Here is the strategy:

## integer_powers#assign:terms {lead~2}
First, go through each term and determine if it can be rewritten as a
rational multiple of any of the terms gathered so far.
cancel(a/b).is_Rational is sufficient for this.  If it is a multiple, we
add its multiple to the dictionary.

## integer_powers#assign:newterms {lead}
After we have done this, we have all the like terms together, so we just
need to find a common denominator so that we can get the base term and
integer multiples such that each term can be written as an integer
multiple of the base term, and the content of the integers is 1.

## DifferentialExtension {doc}

    A container for all the information relating to a differential extension.

    Explanation
    ===========

    The attributes of this object are (see also the docstring of __init__):

    - f: The original (Expr) integrand.
    - x: The variable of integration.
    - T: List of variables in the extension.
    - D: List of derivations in the extension; corresponds to the elements of T.
    - fa: Poly of the numerator of the integrand.
    - fd: Poly of the denominator of the integrand.
    - Tfuncs: Lambda() representations of each element of T (except for x).
      For back-substitution after integration.
    - backsubs: A (possibly empty) list of further substitutions to be made on
      the final integral to make it look more like the integrand.
    - exts:
    - extargs:
    - cases: List of string representations of the cases of T.
    - t: The top level extension variable, as defined by the current level
      (see level below).
    - d: The top level extension derivation, as defined by the current
      derivation (see level below).
    - case: The string representation of the case of self.d.
    (Note that self.T and self.D will always contain the complete extension,
    regardless of the level.  Therefore, you should ALWAYS use DE.t and DE.d
    instead of DE.T[-1] and DE.D[-1].  If you want to have a list of the
    derivations or variables only up to the current level, use
    DE.D[:len(DE.D) + DE.level + 1] and DE.T[:len(DE.T) + DE.level + 1].  Note
    that, in particular, the derivation() function does this.)

    The following are also attributes, but will probably not be useful other
    than in internal use:
    - newf: Expr form of fa/fd.
    - level: The number (between -1 and -len(self.T)) such that
      self.T[self.level] == self.t and self.D[self.level] == self.d.
      Use the methods self.increment_level() and self.decrement_level() to change
      the current level.
    

## DifferentialExtension.__slots__ {lead}
__slots__ is defined mainly so we can iterate over all the attributes
of the class easily (the memory use doesn't matter too much, since we
only create one DifferentialExtension per integration).  Also, it's nice
to have a safeguard when debugging.

## DifferentialExtension.__init__ {doc}

        Tries to build a transcendental extension tower from ``f`` with respect to ``x``.

        Explanation
        ===========

        If it is successful, creates a DifferentialExtension object with, among
        others, the attributes fa, fd, D, T, Tfuncs, and backsubs such that
        fa and fd are Polys in T[-1] with rational coefficients in T[:-1],
        fa/fd == f, and D[i] is a Poly in T[i] with rational coefficients in
        T[:i] representing the derivative of T[i] for each i from 1 to len(T).
        Tfuncs is a list of Lambda objects for back replacing the functions
        after integrating.  Lambda() is only used (instead of lambda) to make
        them easier to test and debug. Note that Tfuncs corresponds to the
        elements of T, except for T[0] == x, but they should be back-substituted
        in reverse order.  backsubs is a (possibly empty) back-substitution list
        that should be applied on the completed integral to make it look more
        like the original integrand.

        If it is unsuccessful, it raises NotImplementedError.

        You can also create an object by manually setting the attributes as a
        dictionary to the extension keyword argument.  You must include at least
        D.  Warning, any attribute that is not given will be set to None. The
        attributes T, t, d, cases, case, x, and level are set automatically and
        do not need to be given.  The functions in the Risch Algorithm will NOT
        check to see if an attribute is None before using it.  This also does not
        check to see if the extension is valid (non-algebraic) or even if it is
        self-consistent.  Therefore, this should only be used for
        testing/debugging purposes.
        

## DifferentialExtension.__init__#param:self {post}
XXX: If you need to debug this function, set the break point here

## DifferentialExtension.f {lead}
f will be the original function, self.f might change if we reset
(e.g., we pull out a constant from an exponential)

## DifferentialExtension.dummy {lead}
setting the default value 'dummy'

## DifferentialExtension.__init__#if:rewrite_complex is None {lead}
case of 'automatic' choosing

## DifferentialExtension.__init__#if:rewrite_complex/for:candidates, rule in rewritables.items() {lead}
rewrite the trigonometric components

## DifferentialExtension.__init__#while:True/if:not exp_new_extension and not log_new_extension/raise:NotImplementedError {lead}
We couldn't find a new extension on the last pass, so I guess
we can't do it.

## DifferentialExtension.__init__#while:True/if:handle_first == 'exp' or not log_new_extension/if:exp_new_extension is None/assign:self.f {lead}
reset and restart

## DifferentialExtension.__getattr__#if:attr not in self.__slots__ {lead}
Avoid AttributeErrors when debugging

## DifferentialExtension._rewrite_exps_pows {doc}

        Rewrite exps/pows for better processing.
        

## DifferentialExtension._rewrite_exps_pows#param:sympows {post}
Pre-preparsing.
\################
Get all exp arguments, so we can avoid ahead of time doing
something like t1 = exp(x), t2 = exp(x/2) == sqrt(t1).

## DifferentialExtension._rewrite_exps_pows#import:sympy.integrals.prde {lead}
Things like sqrt(exp(x)) do not automatically simplify to
exp(x/2), so they will be viewed as algebraic.  The easiest way
to handle this is to convert all instances of (a**b)**Rational
to a**(Rational*b) before doing anything else.  Note that the
_exp_part code can generate terms of this form, so we do need to
do this at each pass (or else modify it to not do that).

## DifferentialExtension._rewrite_exps_pows#assign:exps {lead~1}
To make the process deterministic, the args are sorted
so that functions with smaller op-counts are processed first.
Ties are broken with the default_sort_key.

## DifferentialExtension._rewrite_exps_pows#assign:exps {lead~2}
XXX Although the method is deterministic no additional work
has been done to guarantee that the simplest solution is
returned and that it would be affected be using different
variables. Though it is possible that this is the case
one should know that it has not been done intentionally, so
further improvements may be possible.

## DifferentialExtension._rewrite_exps_pows#assign:exps {lead~3}
TODO: This probably doesn't need to be completely recomputed at
each pass.

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows) {lead}
The easiest way to deal with non-base E powers is to convert them
into base E, integrate, and then convert back.

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows {lead}
If exp is ever changed to automatically reduce exp(x*log(2))
to 2**x, then this will break.  The solution is to not change
exp to do that :)

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows/assign:basea, based {lead}
We can add a**b only if log(a) in the extension, because
a**b == exp(b*log(a)).

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows/assign:A/arg:basea {post}
Nonelementary monomial (so far)

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows/if:A is None/assign:self.newf {lead}
TODO: Would there ever be any benefit from just
adding log(base) as a new monomial?
ANSWER: Yes, otherwise we can't integrate x**x (or
rather prove that it has no elementary integral)
without first manually rewriting it as exp(x*log(x))

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows/assign:newterm/arg:i.exp*(log(const) + u) {post}
Under the current implementation, exp kills terms
only if they are of the form a*log(x), where a is a
Number.  This case should have already been killed by the
above tests.  Again, if this changes to kill more than
that, this will break, which maybe is a sign that you
shouldn't be changing that.  Actually, if anything, this
auto-simplification should be removed.  See
http://groups.google.com/group/sympy/browse_thread/thread/a61d48235f16867f

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/if:i in sympows/else/assign:newterm {lead}
i in numpows

## DifferentialExtension._rewrite_exps_pows#for:i in ordered(pows)/call:self.backsubs.append {lead}
TODO: Just put it in self.Tfuncs

## DifferentialExtension._rewrite_logs {doc}

        Rewrite logs for better processing.
        

## DifferentialExtension._rewrite_logs#for:i in ordered(symlogs) {lead}
We can handle things like log(x**y) by converting it to y*log(x)
This will fix not only symbolic exponents of the argument, but any
non-Integer exponent, like log(sqrt(x)).  The exponent can also
depend on x, like log(x**x).

## DifferentialExtension._rewrite_logs#for:i in ordered(symlogs)/assign:lbase {lead}
Unlike in the exponential case above, we do not ever
potentially add new monomials (above we had to add log(a)).
Therefore, there is no need to run any is_deriv functions
here.  Just convert log(a**b) to b*log(a) and let
log_new_extension() handle it from there.

## DifferentialExtension._rewrite_logs#assign:logs~2 {lead}
remove any duplicates

## DifferentialExtension._auto_attrs {doc}

        Set attributes that are generated automatically.
        

## DifferentialExtension.T {lead}
i.e., when using the extension flag and T isn't given

## DifferentialExtension._exp_part {doc}

        Try to build an exponential extension.

        Returns
        =======

        Returns True if there was a new extension, False if there was no new
        extension but it was able to rewrite the given exponentials in terms
        of the existing extension, and None if the entire extension building
        process should be restarted.  If the process fails because there is no
        way around an algebraic extension (e.g., exp(log(x)/2)), it will raise
        NotImplementedError.
        

## DifferentialExtension._exp_part#for:arg, others in ip/call:others.sort {lead}
Minimize potential problems with algebraic substitution

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == -1 {lead}
if n is 1 or -1, it's algebraic, but we can handle it

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == -1/assign:n {lead}
This probably will never happen, because
Rational.as_numer_denom() returns the negative term in
the numerator.  But in case that changes, reduce it to
n == 1.

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == 1/assign:self.newf~1 {lead}
Example: exp(x + x**2) over QQ(x, exp(x), exp(x**2))

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == 1/assign:self.newf~2/arg:{exp(p*exparg): exp(const*p) * Mul(*[u**power for u, power in ans]) for exparg, p in others} {post}
TODO: Add something to backsubs to put exp(const*p)
back together.

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == 1/else/if:const or len(ans) > 1 {lead}
Bad news: we have an algebraic radical.  But maybe we
could still avoid it by choosing a different extension.
For example, integer_powers() won't handle exp(x/2 + 1)
over QQ(x, exp(x)), but if we pull out the exp(1), it
will.  Or maybe we have exp(x + x**2/2), over
QQ(x, exp(x), exp(x**2)), which is exp(x)*sqrt(exp(x**2)),
but if we use QQ(x, exp(x), exp(x**2/2)), then they will
all work.

So here is what we do: If there is a non-zero const, pull
it out and retry.  Also, if len(ans) > 1, then rewrite
exp(arg) as the product of exponentials from ans, and
retry that.  If const == 0 and len(ans) == 1, then we
assume that it would have been handled by either
integer_powers() or n == 1 above if it could be handled,
so we give up at that point.  For example, you can never
handle exp(log(x)/2) because it equals sqrt(x).

## DifferentialExtension._exp_part#for:arg, others in ip/if:A is not None/if:n == 1/else/if:const or len(ans) > 1/else/raise:NotImplementedError {lead}
TODO: give algebraic dependence in error string

## DifferentialExtension._log_part {doc}

        Try to build a logarithmic extension.

        Returns
        =======

        Returns True if there was a new extension and False if there was no new
        extension but it was able to rewrite the given logarithms in terms
        of the existing extension.  Unlike with exponential extensions, there
        is no way that a logarithm is not transcendental over and cannot be
        rewritten in terms of an already existing extension in a non-algebraic
        way, so this function does not ever return None or raise
        NotImplementedError.
        

## DifferentialExtension._log_part#for:arg in ordered(logargs)/assign:arga, argd {lead}
The log case is easier, because whenever a logarithm is algebraic
over the base field, it is of the form a1*t1 + ... an*tn + c,
which is a polynomial, so we can just replace it with that.
In other words, we don't have to worry about radicals.

## DifferentialExtension._important_attrs {doc}

        Returns some of the more important attributes of self.

        Explanation
        ===========

        Used for testing and debugging purposes.

        The attributes are (fa, fd, D, T, Tfuncs, backsubs,
        exts, extargs).
        

## DifferentialExtension.__repr__ {lead}
NOTE: this printing doesn't follow the Python's standard
eval(repr(DE)) == DE, where DE is the DifferentialExtension object
, also this printing is supposed to contain all the important
attributes of a DifferentialExtension object

## DifferentialExtension.__repr__#assign:r {lead}
no need to have GeneratorType object printed in it

## DifferentialExtension.__str__ {lead}
fancy printing of DifferentialExtension object

## DifferentialExtension.__eq__ {lead}
should only be used for debugging purposes, internally
f1 = f2 = log(x) at different places in code execution
may return D1 != D2 as True, since 'level' or other attribute
may differ

## DifferentialExtension.reset {doc}

        Reset self to an initial state.  Used by __init__.
        

## DifferentialExtension.reset#if:self.dummy/else/assign:self.ts {lead}
For testing

## DifferentialExtension.backsubs {lead}
For various things that we change to make things work that we need to
change back when we are done.

## DifferentialExtension.increment_level {doc}

        Increment the level of self.

        Explanation
        ===========

        This makes the working differential extension larger.  self.level is
        given relative to the end of the list (-1, -2, etc.), so we don't need
        do worry about it when building the extension.
        

## DifferentialExtension.decrement_level {doc}

        Decrease the level of self.

        Explanation
        ===========

        This makes the working differential extension smaller.  self.level is
        given relative to the end of the list (-1, -2, etc.), so we don't need
        do worry about it when building the extension.
        

## DecrementLevel {doc}

    A context manager for decrementing the level of a DifferentialExtension.
    

## NonElementaryIntegralException {doc}

    Exception used by subroutines within the Risch algorithm to indicate to one
    another that the function being integrated does not have an elementary
    integral in the given differential field.
    

## NonElementaryIntegralException#pass {lead~1}
TODO: Rewrite algorithms below to use this (?)

## NonElementaryIntegralException#pass {lead~2}
TODO: Pass through information about why the integral was nonelementary,
and store that in the resulting NonElementaryIntegral somehow.

## gcdex_diophantine {doc}

    Extended Euclidean Algorithm, Diophantine version.

    Explanation
    ===========

    Given ``a``, ``b`` in K[x] and ``c`` in (a, b), the ideal generated by ``a`` and
    ``b``, return (s, t) such that s*a + t*b == c and either s == 0 or s.degree()
    < b.degree().
    

## gcdex_diophantine#param:a {post}
Extended Euclidean Algorithm (Diophantine Version) pg. 13
TODO: This should go in densetools.py.
XXX: Bettter name?

## gcdex_diophantine#assign:s/arg:g {trail}
Inexact division means c is not in (a, b)

## frac_in {doc}

    Returns the tuple (fa, fd), where fa and fd are Polys in t.

    Explanation
    ===========

    This is a common idiom in the Risch Algorithm functions, so we abstract
    it out here. ``f`` should be a basic expression, a Poly, or a tuple (fa, fd),
    where fa and fd are either basic expressions or Polys, and f == fa/fd.
    **kwargs are applied to Poly.
    

## as_poly_1t#assign:pa, pd {lead}
TODO: Use this on the final result.  That way, we can avoid answers like
(...)*exp(-x).

## as_poly_1t#if:not pd.is_monomial/raise:PolynomialError {lead}
XXX: Is there a better Poly exception that we could raise here?
Either way, if you see this (from the Risch Algorithm) it indicates
a bug.

## as_poly_1t#try/except:DomainError/raise:NotImplementedError {lead}
issue 4950

## as_poly_1t#assign:one_t_part~2 {lead}
Compute the negative degree parts.

## as_poly_1t#assign:one_t_part~3/arg:t {trail}
z will be 1/t

## derivation {doc}

    Computes Dp.

    Explanation
    ===========

    Given the derivation D with D = d/dx and p is a polynomial in t over
    K(x), return Dp.

    If coefficientD is True, it computes the derivation kD
    (kappaD), which is defined as kD(sum(ai*Xi**i, (i, 0, n))) ==
    sum(Dai*Xi**i, (i, 1, n)) (Definition 3.2.2, page 80).  X in this case is
    T[-1], so coefficientD computes the derivative just with respect to T[:-1],
    with T[-1] treated as a constant.

    If ``basic=True``, the returns a Basic expression.  Elements of D can still be
    instances of Poly.
    

## derivation#if:coefficientD~1/if:DE.level <= -len(DE.T)/return {lead}
'base' case, the answer is 0.

## get_case {doc}

    Returns the type of the derivation d.

    Returns one of {'exp', 'tan', 'base', 'primitive', 'other_linear',
    'other_nonlinear'}.
    

## splitfactor {doc}

    Splitting factorization.

    Explanation
    ===========

    Given a derivation D on k[t] and ``p`` in k[t], return (p_n, p_s) in
    k[t] x k[t] such that p = p_n*p_s, p_s is special, and each square
    factor of p_n is normal.

    Page. 100
    

## splitfactor#if:p.is_zero {lead}
XXX: Is this right?

## splitfactor_sqf {doc}

    Splitting Square-free Factorization.

    Explanation
    ===========

    Given a derivation D on k[t] and ``p`` in k[t], returns (N1, ..., Nm)
    and (S1, ..., Sm) in k[t]^m such that p =
    (N1*N2**2*...*Nm**m)*(S1*S2**2*...*Sm**m) is a splitting
    factorization of ``p`` and the Ni and Si are square-free and coprime.
    

## splitfactor_sqf#assign:kkinv {lead}
TODO: This algorithm appears to be faster in every case
TODO: Verify this and splitfactor() for multiple extensions

## canonical_representation {doc}

    Canonical Representation.

    Explanation
    ===========

    Given a derivation D on k[t] and f = a/d in k(t), return (f_p, f_s,
    f_n) in k[t] x k(t) x k(t) such that f = f_p + f_s + f_n is the
    canonical representation of f (f_p is a polynomial, f_s is reduced
    (has a special denominator), and f_n is simple (has a normal
    denominator).
    

## canonical_representation#assign:l {lead}
Make d monic

## hermite_reduce {doc}

    Hermite Reduction - Mack's Linear Version.

    Given a derivation D on k(t) and f = a/d in k(t), returns g, h, r in
    k(t) such that f = Dg + h + r, h is simple, and r is reduced.

    

## hermite_reduce#assign:l~1 {lead}
Make d monic

## polynomial_reduce {doc}

    Polynomial Reduction.

    Explanation
    ===========

    Given a derivation D on k(t) and p in k[t] where t is a nonlinear
    monomial over k, return q, r in k[t] such that p = Dq  + r, and
    deg(r) < deg_t(Dt).
    

## laurent_series {doc}

    Contribution of ``F`` to the full partial fraction decomposition of A/D.

    Explanation
    ===========

    Given a field K of characteristic 0 and ``A``,``D``,``F`` in K[x] with D monic,
    nonzero, coprime with A, and ``F`` the factor of multiplicity n in the square-
    free factorization of D, return the principal parts of the Laurent series of
    A/D at all the zeros of ``F``.
    

## laurent_series#assign:F_store {lead}
initialization

## laurent_series#for:j in range(0, n)~1/assign:F_store {lead}
jth derivative of z would be substituted with dfnth/(j+1) where dfnth =(d^n)f/(dx)^n

## laurent_series#assign:DE_new/arg:extension/key:D {trail}
a differential indeterminate

## recognize_derivative {doc}

    Compute the squarefree factorization of the denominator of f
    and for each Di the polynomial H in K[x] (see Theorem 2.7.1), using the
    LaurentSeries algorithm. Write Di = GiEi where Gj = gcd(Hn, Di) and
    gcd(Ei,Hn) = 1. Since the residues of f at the roots of Gj are all 0, and
    the residue of f at a root alpha of Ei is Hi(a) != 0, f is the derivative of a
    rational function if and only if Ei = 1 for each i, which is equivalent to
    Di | H[-1] for each i.
    

## recognize_log_derivative {doc}

    There exists a v in K(x)* such that f = dv/v
    where f a rational function if and only if f can be written as f = A/D
    where D is squarefree,deg(A) < deg(D), gcd(A, D) = 1,
    and all the roots of the Rothstein-Trager resultant are integers. In that case,
    any of the Rothstein-Trager, Lazard-Rioboo-Trager or Czichowski algorithm
    produces u in K(x) such that du/dx = uf.
    

## recognize_log_derivative#for:s, i in Sp/assign:a {lead}
TODO also consider the complex roots
incase we have complex roots it should turn the flag false

## residue_reduce {doc}

    Lazard-Rioboo-Rothstein-Trager resultant reduction.

    Explanation
    ===========

    Given a derivation ``D`` on k(t) and f in k(t) simple, return g
    elementary over k(t) and a Boolean b in {True, False} such that f -
    Dg in k[t] if b == True or f + h and f + h - Dg do not have an
    elementary integral over k(t) for any h in k<t> (reduced) if b ==
    False.

    Returns (G, b), where G is a tuple of tuples of the form (s_i, S_i),
    such that g = Add(*[RootSum(s_i, lambda z: z*log(S_i(z, t))) for
    S_i, s_i in G]). f - Dg is the remaining integral, which is elementary
    only if b == True, and hence the integral of f is elementary only if
    b == True.

    f - Dg is not calculated in this function because that would require
    explicitly calculating the RootSum.  Use residue_reduce_derivation().
    

## residue_reduce#param:a {post}
TODO: Use log_to_atan() from rationaltools.py
If r = residue_reduce(...), then the logarithmic part is given by:
sum([RootSum(a[0].as_poly(z), lambda i: i*log(a[1].as_expr()).subs(z,
i)).subs(t, log(x)) for a in r[0]])

## residue_reduce_to_basic {doc}

    Converts the tuple returned by residue_reduce() into a Basic expression.
    

## residue_reduce_to_basic#assign:i {lead}
TODO: check what Lambda does with RootOf

## residue_reduce_derivation {doc}

    Computes the derivation of an expression returned by residue_reduce().

    In general, this is a rational function in t, so this returns an
    as_expr() result.
    

## residue_reduce_derivation#assign:i {lead}
TODO: verify that this is correct for multiple extensions

## integrate_primitive_polynomial {doc}

    Integration of primitive polynomials.

    Explanation
    ===========

    Given a primitive monomial t over k, and ``p`` in k[t], return q in k[t],
    r in k, and a bool b in {True, False} such that r = p - Dq is in k if b is
    True, or r = p - Dq does not have an elementary integral over k(t) if b is
    False.
    

## integrate_primitive_polynomial#while:True/with:DecrementLevel(DE) {trail}
We had better be integrating the lowest extension (x)

## integrate_primitive_polynomial#while:True/assign:Dta, Dtb/arg:DE.d {post}
with ratint().

## integrate_primitive {doc}

    Integration of primitive functions.

    Explanation
    ===========

    Given a primitive monomial t over k and f in k(t), return g elementary over
    k(t), i in k(t), and b in {True, False} such that i = f - Dg is in k if b
    is True or i = f - Dg does not have an elementary integral over k(t) if b
    is False.

    This function returns a Basic expression for the first argument.  If b is
    True, the second argument is Basic expression in k to recursively integrate.
    If b is False, the second argument is an unevaluated Integral, which has
    been proven to be nonelementary.
    

## integrate_primitive#assign:z {lead}
XXX: a and d must be canceled, or this might return incorrect results

## integrate_primitive#assign:p~1 {lead}
h - Dg2 + r

## integrate_primitive#if:not b~2/assign:i {lead}
TODO: This does not do the right thing when b is False

## integrate_hyperexponential_polynomial {doc}

    Integration of hyperexponential polynomials.

    Explanation
    ===========

    Given a hyperexponential monomial t over k and ``p`` in k[t, 1/t], return q in
    k[t, 1/t] and a bool b in {True, False} such that p - Dq in k if b is True,
    or p - Dq does not have an elementary integral over k(t) if b is False.
    

## integrate_hyperexponential_polynomial#with:DecrementLevel(DE)/for:i in range(-p.degree(z), p.degree(t1) + 1)/if:not i/elif:i < 0/assign:a {lead}
If you get AttributeError: 'NoneType' object has no attribute 'nth'
then this should really not have expand=False
But it shouldn't happen because p is already a Poly in t and z

## integrate_hyperexponential_polynomial#with:DecrementLevel(DE)/for:i in range(-p.degree(z), p.degree(t1) + 1)/if:not i/else/assign:a {lead}
If you get AttributeError: 'NoneType' object has no attribute 'nth'
then this should really not have expand=False

## integrate_hyperexponential {doc}

    Integration of hyperexponential functions.

    Explanation
    ===========

    Given a hyperexponential monomial t over k and f in k(t), return g
    elementary over k(t), i in k(t), and a bool b in {True, False} such that
    i = f - Dg is in k if b is True or i = f - Dg does not have an elementary
    integral over k(t) if b is False.

    This function returns a Basic expression for the first argument.  If b is
    True, the second argument is Basic expression in k to recursively integrate.
    If b is False, the second argument is an unevaluated Integral, which has
    been proven to be nonelementary.
    

## integrate_hyperexponential#assign:z {lead}
XXX: a and d must be canceled, or this might return incorrect results

## integrate_hyperexponential#assign:p {lead}
p should be a polynomial in t and 1/t, because Sirr == k[t, 1/t]
h - Dg2 + r

## integrate_hyperexponential#assign:qds/arg:s {post}
We have to be careful if the exponent is S.Zero!

## integrate_hyperexponential#if:conds == 'piecewise' and DE.x not in qds.free_symbols/assign:ret {lead}
XXX: Does qd = 0 always necessarily correspond to the exponential
equaling 1?

## integrate_hypertangent_polynomial {doc}

    Integration of hypertangent polynomials.

    Explanation
    ===========

    Given a differential field k such that sqrt(-1) is not in k, a
    hypertangent monomial t over k, and p in k[t], return q in k[t] and
    c in k such that p - Dq - c*D(t**2 + 1)/(t**1 + 1) is in k and p -
    Dq does not have an elementary integral over k(t) if Dc != 0.
    

## integrate_hypertangent_polynomial#assign:q, r {lead}
XXX: Make sure that sqrt(-1) is not in k.

## integrate_nonlinear_no_specials {doc}

    Integration of nonlinear monomials with no specials.

    Explanation
    ===========

    Given a nonlinear monomial t over k such that Sirr ({p in k[t] | p is
    special, monic, and irreducible}) is empty, and f in k(t), returns g
    elementary over k(t) and a Boolean b in {True, False} such that f - Dg is
    in k if b == True, or f - Dg does not have an elementary integral over k(t)
    if b == False.

    This function is applicable to all nonlinear extensions, but in the case
    where it returns b == False, it will only have proven that the integral of
    f - Dg is nonelementary if Sirr is empty.

    This function returns a Basic expression.
    

## integrate_nonlinear_no_specials#assign:z {lead}
TODO: Integral from k?
TODO: split out nonelementary integral
XXX: a and d must be canceled, or this might not return correct results

## integrate_nonlinear_no_specials#assign:p {lead}
Because f has no specials, this should be a polynomial in t, or else
there is a bug.

## NonElementaryIntegral#pass {lead}
TODO: This is useful in and of itself, because isinstance(result,
NonElementaryIntegral) will tell if the integral has been proven to be
elementary. But should we do more?  Perhaps a no-op .doit() if
elementary=True?  Or maybe some information on why the integral is
nonelementary.

## risch_integrate#for:case in reversed(DE.cases)/if:case == 'exp'/elif:case == 'base'/assign:ans {lead}
XXX: We can't call ratint() directly here because it doesn't
handle polynomials correctly.
