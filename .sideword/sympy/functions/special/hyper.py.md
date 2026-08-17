---
style: plain
---

## <module> {doc}
Hypergeometric and Meijer G-functions

## TupleArg.limit {doc}
 Compute limit x->xlim.
        

## _prep_tuple {lead}
TODO should __new__ accept **options?
TODO should constructors should check if parameters are sensible?

## TupleParametersBase {doc}
 Base class that takes care of differentiation, when some of
        the arguments are actually tuples. 

## TupleParametersBase.is_commutative {lead}
This is not deduced automatically since there are Tuples as arguments.

## hyper.__new__#return {lead}
TODO should we check convergence conditions?

## hyper.argument {doc}
 Argument of the hypergeometric function. 

## hyper.ap {doc}
 Numerator parameters of the hypergeometric function. 

## hyper.bq {doc}
 Denominator parameters of the hypergeometric function. 

## hyper.eta {doc}
 A quantity related to the convergence of the series. 

## hyper.radius_of_convergence#if:any(a.is_integer and (a <= 0) == True for a in self.ap + self.bq)/if:aints or popped/return {lead}
There are still non-positive numerator parameters.
This is a polynomial.

## hyper.convergence_statement {doc}
 Return a condition on z under which the series converges. 

## hyper.convergence_statement#assign:e {lead}
The special functions and their approximations, page 44

## meijerg.__new__#return {lead}
TODO should we check convergence conditions?

## meijerg._diff_wrt_parameter#param:self {post}
Differentiation wrt a parameter can only be done in very special
cases. In particular, if we want to differentiate with respect to
`a`, all other gamma factors have to reduce to rational functions.

Let MT denote mellin transform. Suppose T(-s) is the gamma factor
appearing in the definition of G. Then

  MT(log(z)G(z)) = d/ds T(s) = d/da T(s) + ...

Thus d/da G(z) = log(z)G(z) - ...
The ... can be evaluated as a G function under the above conditions,
the formula being most easily derived by using

d  Gamma(s + n)    Gamma(s + n) / 1    1                1     \
-- ------------ =  ------------ | - + ----  + ... + --------- |
ds Gamma(s)        Gamma(s)     \ s   s + 1         s + n - 1 /

which follows from the difference equation of the digamma function.
(There is a similar equation for -n instead of +n).

## meijerg._diff_wrt_parameter#assign:an {lead}
We first figure out how to pair the parameters.

## meijerg._diff_wrt_parameter#assign:res {lead}
Now build the result.

## meijerg.get_period.compute {lead}
This follows from slater's theorem.

## meijerg.get_period.compute#for:i, b in enumerate(l) {lead}
first check that no two differ by an integer

## meijerg._eval_evalf#import:sympy.functions {lead}
The default code is insufficient for polar arguments.
mpmath provides an optional argument "r", which evaluates
G(z**(1/r)). I am not sure what its intended use is, but we hijack it
here in the following way: to evaluate at a number z of |argument|
less than (say) n*pi, we put r=1/n, compute z' = root(z, n)
(carefully so as not to loose the branch information), and evaluate
G(z'**(1/r)) = G(z'**n) = G(z).

## meijerg._eval_evalf#try {lead}
Convert all args to mpf or mpc

## meijerg.integrand {doc}
 Get the defining integrand D(s). 

## meijerg.argument {doc}
 Argument of the Meijer G-function. 

## meijerg.an {doc}
 First set of numerator parameters. 

## meijerg.ap {doc}
 Combined numerator parameters. 

## meijerg.aother {doc}
 Second set of numerator parameters. 

## meijerg.bm {doc}
 First set of denominator parameters. 

## meijerg.bq {doc}
 Combined denominator parameters. 

## meijerg.bother {doc}
 Second set of denominator parameters. 

## meijerg.nu {doc}
 A quantity related to the convergence region of the integral,
            c.f. references. 

## meijerg.delta {doc}
 A quantity related to the convergence region of the integral,
            c.f. references. 

## meijerg.is_number {doc}
 Returns true if expression has numeric data only. 

## HyperRep {doc}

    A base class for "hyper representation functions".

    This is used exclusively in hyperexpand(), but fits more logically here.

    pFq is branched at 1 if p == q+1. For use with slater-expansion, we want
    define an "analytic continuation" to all polar numbers, which is
    continuous on circles and on the ray t*exp_polar(I*pi). Moreover, we want
    a "nice" expression for the various cases.

    This base class contains the core logic, concrete derived classes only
    supply the actual functions.
    

## HyperRep._expr_small {doc}
 An expression for F(x) which holds for |x| < 1. 

## HyperRep._expr_small_minus {doc}
 An expression for F(-x) which holds for |x| < 1. 

## HyperRep._expr_big {doc}
 An expression for F(exp_polar(2*I*pi*n)*x), |x| > 1. 

## HyperRep._expr_big_minus {doc}
 An expression for F(exp_polar(2*I*pi*n + pi*I)*x), |x| > 1. 

## HyperRep_power1 {doc}
 Return a representative for hyper([-a], [], z) == (1 - z)**a. 

## HyperRep_power2 {doc}
 Return a representative for hyper([a, a - 1/2], [2*a], z). 

## HyperRep_log1 {doc}
 Represent -z*hyper([1, 1], [2], z) == log(1 - z). 

## HyperRep_atanh {doc}
 Represent hyper([1/2, 1], [3/2], z) == atanh(sqrt(z))/sqrt(z). 

## HyperRep_asin1 {doc}
 Represent hyper([1/2, 1/2], [3/2], z) == asin(sqrt(z))/sqrt(z). 

## HyperRep_asin2 {doc}
 Represent hyper([1, 1], [3/2], z) == asin(sqrt(z))/sqrt(z)/sqrt(1-z). 

## HyperRep_asin2._expr_small#decorator:classmethod {lead}
TODO this can be nicer

## HyperRep_sqrts1 {doc}
 Return a representative for hyper([-a, 1/2 - a], [1/2], z). 

## HyperRep_sqrts2 {doc}
 Return a representative for
          sqrt(z)/2*[(1-sqrt(z))**2a - (1 + sqrt(z))**2a]
          == -2*z/(2*a+1) d/dz hyper([-a - 1/2, -a], [1/2], z)

## HyperRep_log2 {doc}
 Represent log(1/2 + sqrt(1 - z)/2) == -z/4*hyper([3/2, 1, 1], [2, 2], z) 

## HyperRep_cosasin {doc}
 Represent hyper([a, -a], [1/2], z) == cos(2*a*asin(sqrt(z))). 

## HyperRep_cosasin._expr_small#decorator:classmethod {lead}
Note there are many alternative expressions, e.g. as powers of a sum of
square roots.

## HyperRep_sinasin {doc}
 Represent 2*a*z*hyper([1 - a, 1 + a], [3/2], z)
        == sqrt(z)/sqrt(1-z)*sin(2*a*asin(sqrt(z))) 

## appellf1 {doc}

    This is the Appell hypergeometric function of two variables as:
    .. math ::
        F_1(a,b_1,b_2,c,x,y) = \sum_{m=0}^{\infty} \sum_{n=0}^{\infty}
        \frac{(a)_{m+n} (b_1)_m (b_2)_n}{(c)_{m+n}}
        \frac{x^m y^n}{m! n!}.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Appell_series
    .. [2] http://functions.wolfram.com/HypergeometricFunctions/AppellF1/

    
