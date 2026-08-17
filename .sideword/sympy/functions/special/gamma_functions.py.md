---
style: plain
---

## gamma {lead}
\##############################################################################
\########################### COMPLETE GAMMA FUNCTION ##########################
\##############################################################################

## gamma._eval_as_leading_term#return {lead}
\###################################################
The correct result here should be 'None'.        #
Indeed arg in not bounded as x tends to 0.       #
Consequently the series expansion does not admit #
the leading term.                                #
For compatibility reasons, the return value here #
is the original function, i.e. gamma(arg),       #
instead of None.                                 #
\###################################################

## lowergamma {lead}
\##############################################################################
\################# LOWER and UPPER INCOMPLETE GAMMA FUNCTIONS #################
\##############################################################################

## lowergamma.eval#import:sympy {lead}
For lack of a better place, we use this one to extract branching
information. The following can be
found in the literature (c/f references given above), albeit scattered:
1) For fixed x != 0, lowergamma(s, x) is an entire function of s
2) For fixed positive integers s, lowergamma(s, x) is an entire
   function of x.
3) For fixed non-positive integers s,
   lowergamma(s, exp(I*2*pi*n)*x) =
             2*pi*I*n*(-1)**(-s)/factorial(-s) + lowergamma(s, x)
   (this follows from lowergamma(s, x).diff(x) = x**(s-1)*exp(-x)).
4) For fixed non-integral s,
   lowergamma(s, x) = x**s*gamma(s)*lowergamma_unbranched(s, x),
   where lowergamma_unbranched(s, x) is an entire function (in fact
   of both s and x), i.e.
   lowergamma(s, exp(2*I*pi*n)*x) = exp(2*pi*I*n*a)*lowergamma(a, x)

## lowergamma.eval#if:a.is_Number {lead}
Special values.

## lowergamma._eval_is_meromorphic#assign:s, z {lead}
By https://en.wikipedia.org/wiki/Incomplete_gamma_function#Holomorphic_extension,
   lowergamma(s, z) = z**s*gamma(s)*gammastar(s, z),
where gammastar(s, z) is holomorphic for all s and z.
Hence the singularities of lowergamma are z = 0  (branch
point) and nonpositive integer values of s (poles of gamma(s)).

## uppergamma.eval#assign:nx, n {lead}
We extract branching information here. C/f lowergamma.

## uppergamma.eval#if:a.is_Number {lead}
Special values.

## polygamma {lead}
\##############################################################################
\##################### POLYGAMMA and LOGGAMMA FUNCTIONS #######################
\##############################################################################

## polygamma._eval_evalf#if:n.is_number and n.is_real {lead}
the mpmath polygamma implementation valid only for nonnegative integers

## polygamma._eval_aseries#if:N == 0/assign:r {lead}
digamma function series
Abramowitz & Stegun, p. 259, 6.3.18

## polygamma._eval_aseries#if:N == 0/else/assign:fac {lead}
proper polygamma function
Abramowitz & Stegun, p. 260, 6.4.10
We return terms to order higher than O(x**n) on purpose
-- otherwise we would not be able to return any terms for
   quite a long time!

## polygamma.eval#if:n.is_zero/if:z is S.NaN/elif:z.is_Rational/if:q <= 5 {lead}
only expand for small denominators to avoid creating long expressions

## polygamma.eval#if:n.is_zero {post}
TODO n == 1 also can do some rational z

## polygamma._eval_expand_func#if:n == 0 and z.is_Rational/assign:part_1 {lead}
Reference:
  Values of the polygamma functions at rational arguments, J. Choi, 2007

## loggamma.eval#if:z.is_integer/elif:z.is_rational/if:p.is_positive and q == 2 {lead}
Half-integral values:

## loggamma._eval_expand_func#if:z.is_Rational/assign:n {lead}
General rational arguments (u + p/q)
Split z as n + p/q with p < q

## loggamma._eval_aseries#return {lead}
It is very inefficient to first add the order and then do the nseries

## multigamma {lead}
\##############################################################################
\#################### COMPLETE MULTIVARIATE GAMMA FUNCTION ####################
\##############################################################################
