---
style: plain
---

## <module> {doc}

This module contains the implementation of the 2nd_hypergeometric hint for
dsolve. This is an incomplete implementation of the algorithm described in [1].
The algorithm solves 2nd order linear ODEs of the form

.. math:: y'' + A(x) y' + B(x) y = 0\text{,}

where `A` and `B` are rational functions. The algorithm should find any
solution of the form

.. math:: y = P(x) _pF_q(..; ..;\frac{\alpha x^k + \beta}{\gamma x^k + \delta})\text{,}

where pFq is any of 2F1, 1F1 or 0F1 and `P` is an "arbitrary function".
Currently only the 2F1 case is implemented in SymPy but the other cases are
described in the paper and could be implemented in future (contributions
welcome!).

References
==========

.. [1] L. Chan, E.S. Cheb-Terrab, Non-Liouvillian solutions for second order
       linear ODEs, (2004).
       https://arxiv.org/abs/math-ph/0402063


## equivalence_hypergeometric#assign:x {lead}
This method for finding the equivalence is only for 2F1 type.
We can extend it for 1F1 and 0F1 type also.

## equivalence_hypergeometric#assign:I1 {lead}
making given equation in normal form

## equivalence_hypergeometric#assign:J1 {lead}
computing shifted invariant(J1) of the equation

## equivalence_hypergeometric._power_counting {lead}
this function will compute the different powers of variable(x) in J1.
then it will help in finding value of k. k is power of x such that we can express
J1 = x**k * J0(x**k) then all the powers in J0 become integers.

## equivalence_hypergeometric#assign:I0~1 {lead}
computing I0 of the given equation

## equivalence_hypergeometric#if:not I0.is_rational_function(x) {lead}
Before this point I0, J1 might be functions of e.g. sqrt(x) but replacing
x with x**(1/k) should result in I0 being a rational function of x or
otherwise the hypergeometric solver cannot be used. Note that k can be a
non-integer rational such as 2/7.

## equivalence_hypergeometric#for:arg in dem_args {lead}
calculating singular point of I0.

## equivalence_hypergeometric#for:arg in dem_args/if:arg.has(x)/if:isinstance(arg, Pow)/call:dem_pow.append {lead}
(x-a)**n

## equivalence_hypergeometric#for:arg in dem_args/if:arg.has(x)/if:isinstance(arg, Pow)/else/call:dem_pow.append {lead}
(x-a) type

## equivalence_hypergeometric#call:dem_pow.sort {post}
checking if equivalence is exists or not.

## match_2nd_2F1_hypergeometric#assign:I0 {lead}
I0 of the standerd 2F1 equation.

## match_2nd_2F1_hypergeometric#if:sing_point != [0, 1]/assign:eqs {lead}
If singular point is [0, 1] then we have standerd equation.

## match_2nd_2F1_hypergeometric#if:sing_point != [0, 1]/for:i in range(3) {lead}
making equations for the finding the mobius transformation

## match_2nd_2F1_hypergeometric#if:sing_point != [0, 1]/assign:_beta {lead}
solving above equations for the mobius transformation

## match_2nd_2F1_hypergeometric#assign:I~1 {lead}
applying mobius transformation in I to make it into I0.

## match_2nd_2F1_hypergeometric#assign:dict_I0 {lead}
collecting coeff of (x**2, x), of the standerd equation.
substituting (a-b) = s, (a+b) = r

## match_2nd_2F1_hypergeometric#call:dict_I.update {lead}
collecting coeff of (x**2, x) from I0 of the given equation.

## match_2nd_2F1_hypergeometric#for:key in [x**2, x, 1] {lead}
We are comparing the coeff of powers of different x, for finding the values of
parameters of standerd equation.

## match_2nd_2F1_hypergeometric#assign:_c {lead}
We can have many possible roots for the equation.
I am selecting the root on the basis that when we have
standard equation eq = x*(x-1)*f(x).diff(x, 2) + ((a+b+1)*x-c)*f(x).diff(x) + a*b*f(x)
then root should be a, b, c.

## equivalence#param:max_num_pow {post}
this function is made for checking the equivalence with 2F1 type of equation.
max_num_pow is the value of maximum power of x in numerator
and dem_pow is list of powers of different factor of form (a*x b).
reference from table 1 in paper - "Non-Liouvillian solutions for second order
linear ODEs" by L. Chan, E.S. Cheb-Terrab.
We can extend it for 1F1 and 0F1 type also.

## get_sol_2F1_hypergeometric#if:sol/assign:subs {lead}
applying transformation in the solution
