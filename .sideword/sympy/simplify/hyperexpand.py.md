---
style: plain
---

## <module> {doc}

Expand Hypergeometric (and Meijer G) functions into named
special functions.

The algorithm for doing this uses a collection of lookup tables of
hypergeometric functions, and various of their properties, to expand
many hypergeometric functions in terms of special functions.

It is based on the following paper:
      Kelly B. Roach.  Meijer G Function Representations.
      In: Proceedings of the 1997 International Symposium on Symbolic and
      Algebraic Computation, pages 205-211, New York, 1997. ACM.

It is described in great(er) detail in the Sphinx documentation.


## <module>#import:collections {lead}
SUMMARY OF EXTENSIONS FOR MEIJER G FUNCTIONS

o z**rho G(ap, bq; z) = G(ap + rho, bq + rho; z)

o denote z*d/dz by D

o It is helpful to keep in mind that ap and bq play essentially symmetric
  roles: G(1/z) has slightly altered parameters, with ap and bq interchanged.

o There are four shift operators:
  A_J = b_J - D,     J = 1, ..., n
  B_J = 1 - a_j + D, J = 1, ..., m
  C_J = -b_J + D,    J = m+1, ..., q
  D_J = a_J - 1 - D, J = n+1, ..., p

  A_J, C_J increment b_J
  B_J, D_J decrement a_J

o The corresponding four inverse-shift operators are defined if there
  is no cancellation. Thus e.g. an index a_J (upper or lower) can be
  incremented if a_J != b_i for i = 1, ..., q.

o Order reduction: if b_j - a_i is a non-negative integer, where
  j <= m and i > n, the corresponding quotient of gamma functions reduces
  to a polynomial. Hence the G function can be expressed using a G-function
  of lower order.
  Similarly if j > m and i <= n.

  Secondly, there are paired index theorems [Adamchik, The evaluation of
  integrals of Bessel functions via G-function identities]. Suppose there
  are three parameters a, b, c, where a is an a_i, i <= n, b is a b_j,
  j <= m and c is a denominator parameter (i.e. a_i, i > n or b_j, j > m).
  Suppose further all three differ by integers.
  Then the order can be reduced.
  TODO work this out in detail.

o An index quadruple is called suitable if its order cannot be reduced.
  If there exists a sequence of shift operators transforming one index
  quadruple into another, we say one is reachable from the other.

o Deciding if one index quadruple is reachable from another is tricky. For
  this reason, we use hand-built routines to match and instantiate formulas.


## _mod1 {lead}
function to define "buckets"

## _mod1#if:x.is_Number {lead}
TODO see if this can work as Mod(x, 1); this will require
different handling of the "buckets" since these need to
be sorted and that fails when there is a mixture of
integers and expressions with parameters. With the current
Mod behavior, Mod(k, 1) == Mod(1, 1) == 0 if k is an integer.
Although the sorting can be done with Basic.compare, this may
still require different handling of the sorted buckets.

## add_formulae {lead}
leave add formulae at the top for easy reference

## add_formulae {doc}
 Create our knowledge base. 

## add_formulae#call:add~1 {lead~1}
Luke, Y. L. (1969), The Special Functions and Their Approximations,
Volume 1, section 6.2

## add_formulae#call:add~1 {lead~2}
0F0

## add_formulae#call:add~2 {lead}
1F0

## add_formulae#call:addb~1 {lead}
2F1

## add_formulae#call:addb~6 {lead}
A. P. Prudnikov, Yu. A. Brychkov and O. I. Marichev (1990).
Integrals and Series: More Special Functions, Vol. 3,.
Gordon and Breach Science Publisher

## add_formulae#call:addb~8 {lead}
Complete elliptic integrals K(z) and E(z), both a 2F1 function

## add_formulae#call:addb~10 {lead}
3F2

## add_formulae#call:addb~11 {lead}
actually the formula for 3/2 is much nicer ...

## add_formulae#call:addb~12 {lead}
1F1

## add_formulae#call:add~3 {lead}
This one is redundant.

## add_formulae#call:addb~15 {lead}
Added to get nice results for Laplace transform of Fresnel functions
http://functions.wolfram.com/07.22.03.6437.01
Basic rule
add([1], [Rational(3, 4), Rational(5, 4)],
   sqrt(pi) * (cos(2*sqrt(polar_lift(-1)*z))*fresnelc(2*root(polar_lift(-1)*z,4)/sqrt(pi)) +
               sin(2*sqrt(polar_lift(-1)*z))*fresnels(2*root(polar_lift(-1)*z,4)/sqrt(pi)))
   / (2*root(polar_lift(-1)*z,4)))
Manually tuned rule

## add_formulae#call:addb~16 {lead}
2F2

## add_formulae#call:addb~17 {lead}
We make a "basis" of four functions instead of three, and give EulerGamma
an extra slot (it could just be a coefficient to 1). The advantage is
that this way Polys will not see multivariate polynomials (it treats
EulerGamma as an indeterminate), which is *way* faster.

## add_formulae#call:add~4 {lead}
0F1

## add_formulae#assign:x~1 {lead}
0F3

## add_formulae#call:addb~19 {lead}
TODO branching

## add_formulae#call:addb~21 {lead}
1F2

## add_formulae#call:addb~24 {lead}
FresnelS
Basic rule
add([Rational(3, 4)], [Rational(3, 2),Rational(7, 4)], 6*fresnels( exp(pi*I/4)*root(z,4)*2/sqrt(pi) ) / ( pi * (exp(pi*I/4)*root(z,4)*2/sqrt(pi))**3 ) )
Manually tuned rule

## add_formulae#call:addb~25 {lead}
FresnelC
Basic rule
add([Rational(1, 4)], [S.Half,Rational(5, 4)], fresnelc( exp(pi*I/4)*root(z,4)*2/sqrt(pi) ) / ( exp(pi*I/4)*root(z,4)*2/sqrt(pi) ) )
Manually tuned rule

## add_formulae#call:addb~26 {lead}
2F3
XXX with this five-parameter formula is pretty slow with the current
    Formula.find_instantiations (creates 2!*3!*3**(2+3) ~ 3000
    instantiations ... But it's not too bad.

## add_formulae#call:addb~27 {lead}
(C/f above comment about eulergamma in the basis).

## add_formulae#call:addb~28 {lead}
3F3
This is rule: http://functions.wolfram.com/07.31.03.0134.01
Initial reason to add it was a nice solution for
integrate(erf(a*z)/z**2, z) and same for erfc and erfi.
Basic rule
add([1, 1, a], [2, 2, a+1], (a/(z*(a-1)**2)) *
    (1 - (-z)**(1-a) * (gamma(a) - uppergamma(a,-z))
     - (a-1) * (EulerGamma + uppergamma(0,-z) + log(-z))
     - exp(z)))
Manually tuned rule

## add_meijerg_formulae.detect_3113 {doc}
http://functions.wolfram.com/07.34.03.0984.01

## make_simp {doc}
 Create a function that simplifies rational functions in ``z``. 

## make_simp.simp {doc}
 Efficiently simplify the rational function ``expr``. 

## make_simp.simp#assign:c, numer, denom {lead}
denom = denom.expand()  # is this needed?

## Hyper_Function {doc}
 A generalized hypergeometric function. 

## Hyper_Function.gamma {doc}

        Number of upper parameters that are negative integers

        This is a transformation invariant.
        

## Hyper_Function.difficulty {doc}
 Estimate how many steps it takes to reach ``func`` from self.
            Return -1 if impossible. 

## Hyper_Function._is_suitable_origin {doc}

        Decide if ``self`` is a suitable origin.

        Explanation
        ===========

        A function is a suitable origin iff:
        * none of the ai equals bj + n, with n a non-negative integer
        * none of the ai is zero
        * none of the bj is a non-positive integer

        Note that this gives meaningful results only when none of the indices
        are symbolic.

        

## G_Function {doc}
 A Meijer G-function. 

## _x {lead}
Dummy variable.

## Formula._compute_basis {doc}

        Compute a set of functions B=(f1, ..., fn), a nxn matrix M
        and a 1xn matrix C such that:
           closed_form = C B
           z d/dz B = M B.
        

## Formula.__init__#if:res is not None {lead}
TODO with symbolic parameters, it could be advantageous
     (for prettier answers) to compute a basis only *after*
     instantiation

## Formula.find_instantiations {doc}

        Find substitutions of the free symbols that match ``func``.

        Return the substitution dictionaries as a list. Note that the returned
        instantiations need not actually match, or be valid!

        

## FormulaCollection {doc}
 A collection of formulae to use as origins. 

## FormulaCollection.__init__ {doc}
 Doing this globally at module init time is a pain ... 

## FormulaCollection.__init__#for:f in self.formulae {lead}
Now process the formulae into a helpful form.
These dicts are indexed by (p, q).

## FormulaCollection.lookup_origin#if:sizes not in self.symbolic_formulae {lead}
We don't have a concrete formula. Try to instantiate.

## FormulaCollection.lookup_origin#if:sizes not in self.symbolic_formulae/return {trail}
Too bad...

## FormulaCollection.lookup_origin#call:possible.sort {lead}
find the nearest origin

## MeijerFormula {doc}

    This class represents a Meijer G-function formula.

    Its data members are:
    - z, the argument
    - symbols, the free symbols (parameters) in the formula
    - func, the function
    - B, C, M (c/f ordinary Formula)
    

## MeijerFormula.try_instantiate {doc}

        Try to instantiate the current formula to (almost) match func.
        This uses the _matcher passed on init.
        

## MeijerFormulaCollection {doc}

    This class holds a collection of meijer g formulae.
    

## MeijerFormulaCollection.lookup_origin {doc}
 Try to find a formula that matches func. 

## Operator {doc}

    Base class for operators to be applied to our functions.

    Explanation
    ===========

    These operators are differential operators. They are by convention
    expressed in the variable D = z*d/dz (although this base class does
    not actually care).
    Note that when the operator is applied to an object, we typically do
    *not* blindly differentiate but instead use a different representation
    of the z*d/dz operator (see make_derivative_operator).

    To subclass from this, define a __init__ method that initializes a
    self._poly variable. This variable stores a polynomial. By convention
    the generator is z*d/dz, and acts to the right of all coefficients.

    Thus this poly
        x**2 + 2*z*x + 1
    represents the differential operator
        (z*d/dz)**2 + 2*z**2*d/dz.

    This class is used only in the implementation of the hypergeometric
    function expansion algorithm.
    

## MultOperator {doc}
 Simply multiply by a "constant" 

## ShiftA {doc}
 Increment an upper index. 

## ShiftB {doc}
 Decrement a lower index. 

## UnShiftA {doc}
 Decrement an upper index. 

## UnShiftA.__init__ {doc}
 Note: i counts from zero! 

## UnShiftB {doc}
 Increment a lower index. 

## UnShiftB.__init__ {doc}
 Note: i counts from zero! 

## MeijerShiftA {doc}
 Increment an upper b index. 

## MeijerShiftB {doc}
 Decrement an upper a index. 

## MeijerShiftC {doc}
 Increment a lower b index. 

## MeijerShiftD {doc}
 Decrement a lower a index. 

## MeijerUnShiftA {doc}
 Decrement an upper b index. 

## MeijerUnShiftA.__init__ {doc}
 Note: i counts from zero! 

## MeijerUnShiftB {doc}
 Increment an upper a index. 

## MeijerUnShiftB.__init__ {doc}
 Note: i counts from zero! 

## MeijerUnShiftC {doc}
 Decrement a lower b index. 

## MeijerUnShiftC.__init__ {lead}
XXX this is "essentially" the same as MeijerUnShiftA. This "essentially"
    can be made rigorous using the functional equation G(1/z) = G'(z),
    where G' denotes a G function of slightly altered parameters.
    However, sorting out the details seems harder than just coding it
    again.

## MeijerUnShiftC.__init__ {doc}
 Note: i counts from zero! 

## MeijerUnShiftD {doc}
 Increment a lower a index. 

## MeijerUnShiftD.__init__ {lead}
XXX This is essentially the same as MeijerUnShiftA.
    See comment at MeijerUnShiftC.

## MeijerUnShiftD.__init__ {doc}
 Note: i counts from zero! 

## MeijerUnShiftD.__init__#assign:B/arg:'B' {trail}
- this is the shift operator `D_I`

## ReduceOrder {doc}
 Reduce Order by cancelling an upper and a lower index. 

## ReduceOrder.__new__ {doc}
 For convenience if reduction is not possible, return None. 

## ReduceOrder._meijer {doc}
 Cancel b + sign*s and a + sign*s
            This is for meijer G functions. 

## _reduce_order {doc}
 Order reduction algorithm used in Hypergeometric and Meijer G 

## _reduce_order#assign:operators {lead}
we will edit bq in place

## make_derivative_operator {doc}
 Create a derivative operator, to be passed to Operator.apply. 

## apply_operators {doc}

    Apply the list of operators ``ops`` to object ``obj``, substituting
    ``op`` for the generator.
    

## devise_plan.do_shifts_a {doc}
 Shift us from (nal, nbk) to (al, nbk). 

## devise_plan.do_shifts_b {doc}
 Shift us from (nal, nbk) to (nal, bk). 

## devise_plan#for:r in sorted(list(abuckets.keys()) + list(bbuckets.keys()), key=default_sort_key)/if:len(al) == 0/assign:ops {lead}
there can be no complications, just shift the bs as we please

## devise_plan#for:r in sorted(list(abuckets.keys()) + list(bbuckets.keys()), key=default_sort_key)/if:len(al) == 0/elif:len(bk) == 0/assign:ops {lead}
there can be no complications, just shift the as as we please

## devise_plan#for:r in sorted(list(abuckets.keys()) + list(bbuckets.keys()), key=default_sort_key)/if:len(al) == 0/else/if:namax - amax > 0/assign:ops~1 {lead}
we are going to shift down - first do the as, then the bs

## devise_plan#for:r in sorted(list(abuckets.keys()) + list(bbuckets.keys()), key=default_sort_key)/if:len(al) == 0/else/if:namax - amax > 0/else/assign:ops~1 {lead}
we are going to shift up - first do the bs, then the as

## try_shifted_sum {doc}
 Try to recognise a hypergeometric sum that starts from k > 0. 

## try_polynomial {doc}
 Recognise polynomial cases. Returns None if not such a case.
        Requires order to be fully reduced. 

## try_lerchphi {doc}

    Try to find an expression for Hyper_Function ``func`` in terms of Lerch
    Transcendents.

    Return None if no such expression can be found.
    

## try_lerchphi#import:sympy.matrices {lead}
This is actually quite simple, and is described in Roach's paper,
section 18.
We don't need to implement the reduction to polylog here, this
is handled by expand_func.

## try_lerchphi#assign:abuckets, bbuckets {lead}
First we need to figure out if the summation coefficient is a rational
function of the summation index, and construct that rational function.

## try_lerchphi#assign:paired[S.Zero] {lead}
Account for the additional n! in denominator

## try_lerchphi#for:key, (avalue, bvalue) in paired.items()/for:a, b in zip(avalue, bvalue) {lead}
Note that since order has been reduced fully, all the b are
bigger than all the a they differ from by an integer. In particular
if there are any negative b left, this function is not well-defined.

## try_lerchphi#assign:part {lead}
Now do a partial fraction decomposition.
We assemble two structures: a list monomials of pairs (a, b) representing
a*t**b (b a non-negative integer), and a dict terms, where
terms[a] = [(b, c)] means that there is a term b/(t-a)**c.

## try_lerchphi#assign:deriv {lead}
Now that we have this information, assemble our formula. All the
monomials yield rational functions and go into one basis element.
The terms[a] are related by differentiation. If the largest exponent is
n, we need lerchphi(z, k, a) for k = 1, 2, ..., n.
deriv maps a basis to its derivative, expressed as a C(z)-linear
combination of other basis elements.

## build_hypergeometric_formula {doc}

    Create a formula object representing the hypergeometric function ``func``.

    

## build_hypergeometric_formula#import:sympy.matrices.dense {lead}
We know that no `ap` are negative integers, otherwise "detect poly"
would have kicked in. However, `ap` could be empty. In this case we can
use a different basis.
I'm not aware of a basis that works in all cases.

## build_hypergeometric_formula#if:func.ap/else/assign:basis~1 {lead}
Since there are no `ap`, none of the `bq` can be non-positive
integers.

## hyperexpand_special {doc}

    Try to find a closed-form expression for hyper(ap, bq, z), where ``z``
    is supposed to be a "special" value, e.g. 1.

    This function tries various of the classical summation formulae
    (Gauss, Saalschuetz, etc).
    

## hyperexpand_special#assign:p, q {lead}
This code is very ad-hoc. There are many clever algorithms
(notably Zeilberger's) related to this problem.
For now we just want a few simple cases to work.

## hyperexpand_special#if:p == 2 and q == 1/assign:a, b, c {lead}
2F1

## hyperexpand_special#if:p == 2 and q == 1/if:z == 1/return {lead}
Gauss

## hyperexpand_special#if:p == 2 and q == 1/if:z == -1 and simplify(a - b + c) == 1/if:b.is_integer and b.is_negative {lead}
Kummer

## hyperexpand_special#return {lead}
TODO tons of more formulae
     investigate what algorithms exist

## _hyperexpand {doc}

    Try to find an expression for the hypergeometric function ``func``.

    Explanation
    ===========

    The result is expressed in terms of a dummy variable ``z0``. Then it
    is multiplied by ``premult``. Then ``ops0`` is applied.
    ``premult`` must be a*z**prem for some a independent of ``z``.
    

## _hyperexpand#global:_collection {lead}
TODO
The following would be possible:
*) PFD Duplication (see Kelly Roach's paper)
*) In a similar spirit, try_lerchphi() can be generalised considerably.

## _hyperexpand#assign:func, ops {lead}
First reduce order as much as possible.

## _hyperexpand#assign:res~1 {lead}
Now try polynomial cases

## _hyperexpand#assign:p~1 {lead}
Try to recognise a shifted sum.

## _hyperexpand#assign:p~2 {lead}
apply the plan for poly

## _hyperexpand#if:unpolarify(z) in [1, -1] and (len(func.ap), len(func.bq)) == (2, 1) {lead}
Try special expansions early.

## _hyperexpand#assign:formula {lead}
Try to find a formula in our collection

## _hyperexpand#if:formula is None~1 {lead}
Now try a lerch phi formula

## _hyperexpand#assign:ops {lead}
We need to find the operators that convert formula into func.

## _hyperexpand#assign:r {lead}
Now carry out the plan.

## devise_plan_meijer.try_shift {lead}
TODO for now, we use the following simple heuristic: inverse-shift
     when possible, shift otherwise. Give up if we cannot make progress.

## devise_plan_meijer.try_shift {doc}
 Try to apply ``shifter`` in order to bring some element in ``f``
            nearer to its counterpart in ``to``. ``diff`` is +/- 1 and
            determines the effect of ``shifter``. Counter is a list of elements
            blocking the shift.

            Return an operator if change was possible, else None.
        

## _meijergexpand {doc}

    Try to find an expression for the Meijer G function specified
    by the G_Function ``func``. If ``allow_hyper`` is True, then returning
    an expression in terms of hypergeometric functions is allowed.

    Currently this just does Slater's theorem.
    If expansions exist both at zero and at infinity, ``place``
    can be set to ``0`` or ``zoo`` for the preferred choice.
    

## _meijergexpand#assign:z {lead}
We will play games with analytic continuation - rather use a fresh symbol

## _meijergexpand#assign:f {lead}
Try to find a direct formula

## _meijergexpand#if:f is not None/assign:C~1 {lead}
Now carry out the plan.

## _meijergexpand.can_do {lead}
TODO the following would be possible:
*) Paired Index Theorems
*) PFD Duplication
   (See Kelly Roach's paper for details on either.)

TODO Also, we tend to create combinations of gamma functions that can be
     simplified.

## _meijergexpand.can_do {doc}
 Test if slater applies. 

## _meijergexpand.do_slater#import:sympy.series {lead}
zfinal is the value that will eventually be substituted for z.
We pass it to _hyperexpand to improve performance.

## _meijergexpand.do_slater#for:m in pbm/if:len(pbm[m]) == 1/assign:premult {lead}
NOTE even though k "is" +-1, this has to be t/k instead of
     t*k ... we are using polar numbers for consistency!

## _meijergexpand.do_slater#for:m in pbm/if:len(pbm[m]) == 1/else/assign:s {lead}
We first work out the integrand:

## _meijergexpand.do_slater#for:m in pbm/if:len(pbm[m]) == 1/else/assign:integrand~2 {lead}
Now sum the finitely many residues:
XXX This speeds up some cases - is it a good idea?

## _meijergexpand.do_slater#for:m in pbm/if:len(pbm[m]) == 1/else/assign:au {lead}
Now the hypergeometric term.

## _meijergexpand#if:m.delta > 0 or (m.delta == 0 and len(m.ap) == len(m.bq) and (re(m.nu) < -1) is not False and polar_lift(z0) == polar_lift(1))/if:cond1 is not False {lead}
The condition delta > 0 means that the convergence region is
connected. Any expression we find can be continued analytically
to the entire convergence region.
The conditions delta==0, p==q, re(nu) < -1 imply that G is continuous
on the positive reals, so the values at z=1 agree.

## _meijergexpand#if:cond1 is not False and cond2 is not False/if:place == 0 {lead}
If one condition is False, there is no choice.

## _meijergexpand.weight#if:expr.has(oo, zoo, -oo, nan)/assign:c0 {lead}
XXX this actually should not happen, but consider
S('meijerg(((0, -1/2, 0, -1/2, 1/2), ()), ((0,),
  (-1/2, -1/2, -1/2, -1)), exp_polar(I*pi))/4')

## _meijergexpand#assign:r {lead}
We couldn't find an expression without hypergeometric functions.
TODO it would be helpful to give conditions under which the integral
     is known to diverge.
