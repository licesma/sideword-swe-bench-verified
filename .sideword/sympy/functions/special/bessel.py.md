---
style: plain
---

## BesselBase {lead}
TODO
o Scorer functions G1 and G2
o Asymptotic expansions
  These are possible, e.g. for fixed order, but since the bessel type
  functions are oscillatory they are not actually tractable at
  infinity, so this is not particularly useful right now.
o Nicer series expansions.
o More rewriting.
o Add solvers to ode.py (or rather add solvers for the hypergeometric equation).

## BesselBase {doc}

    Abstract base class for Bessel-type functions.

    This class is meant to reduce code duplication.
    All Bessel-type functions can 1) be differentiated, with the derivatives
    expressed in terms of similar functions, and 2) be rewritten in terms
    of other Bessel-type functions.

    Here, Bessel-type functions are assumed to have one complex parameter.

    To use this base class, define class attributes ``_a`` and ``_b`` such that
    ``2*F_n' = -_a*F_{n+1} + b*F_{n-1}``.

    

## BesselBase.order {doc}
 The order of the Bessel-type function. 

## BesselBase.argument {doc}
 The argument of the Bessel-type function. 

## besselj.eval#if:nu.is_integer~1/if:newz {trail}
NOTE we don't want to change the function if z==0

## besselj.eval#import:sympy.functions.elementary.complexes {lead}
branch handling:

## besselj._eval_nseries#try {lead}
In case of powers less than 1, number of terms need to be computed
separately to avoid repeated callings of _eval_nseries with wrong n

## bessely._eval_nseries#try {lead}
In case of powers less than 1, number of terms need to be computed
separately to avoid repeated callings of _eval_nseries with wrong n

## bessely._eval_nseries#if:exp.is_positive and nu.is_integer/return {trail}
Order term comes from a

## besseli.eval#if:nu.is_integer~1/if:newz {trail}
NOTE we don't want to change the function if z==0

## besseli.eval#import:sympy.functions.elementary.complexes {lead}
branch handling:

## SphericalBesselBase {doc}

    Base class for spherical Bessel functions.

    These are thin wrappers around ordinary Bessel functions,
    since spherical Bessel functions differ from the ordinary
    ones just by a slight change in order.

    To use this class, define the ``_eval_evalf()`` and ``_expand()`` methods.

    

## SphericalBesselBase._expand {doc}
 Expand self into a polynomial. Nu is guaranteed to be Integer. 

## _yn#return {lead}
(-1)**(n + 1) * _jn(-n - 1, z)

## SphericalHankelBase._eval_rewrite_as_besselj#assign:hks {lead}
jn +- I*yn
jn as beeselj: sqrt(pi/(2*z)) * besselj(nu + S.Half, z)
yn as besselj: (-1)**(nu+1) * sqrt(pi/(2*z)) * besselj(-nu - S.Half, z)

## SphericalHankelBase._eval_rewrite_as_bessely#assign:hks {lead}
jn +- I*yn
jn as bessely: (-1)**nu * sqrt(pi/(2*z)) * bessely(-nu - S.Half, z)
yn as bessely: sqrt(pi/(2*z)) * bessely(nu + S.Half, z)

## SphericalHankelBase._expand#return {lead}
fully expanded version
return ((fn(n, z) * sin(z) +
         (-1)**(n + 1) * fn(-n - 1, z) * cos(z)) +  # jn
        (hks * I * (-1)**(n + 1) *
         (fn(-n - 1, z) * hk * I * sin(z) +
          (-1)**(-n) * fn(n, z) * I * cos(z)))  # +-I*yn
        )

## jn_zeros#assign:root~1 {lead}
we need to approximate the position of the first root:

## jn_zeros#assign:root~2 {lead}
determine the first root exactly:

## jn_zeros#for:i in range(k - 1)/assign:root {lead}
estimate the position of the next root using the last root + pi:

## AiryBase {doc}

    Abstract base class for Airy functions.

    This class is meant to reduce code duplication.

    

## airyai._eval_expand_func#if:len(symbs) == 1/if:M is not None/if:(3*m).is_integer {lead}
The transformation is given by 03.05.16.0001.01
http://functions.wolfram.com/Bessel-TypeFunctions/AiryAi/16/01/01/0001/

## airybi._eval_expand_func#if:len(symbs) == 1/if:M is not None/if:(3*m).is_integer {lead}
The transformation is given by 03.06.16.0001.01
http://functions.wolfram.com/Bessel-TypeFunctions/AiryBi/16/01/01/0001/

## airyaiprime._eval_expand_func#if:len(symbs) == 1/if:M is not None/if:(3*m).is_integer {lead}
The transformation is in principle
given by 03.07.16.0001.01 but note
that there is an error in this formula.
http://functions.wolfram.com/Bessel-TypeFunctions/AiryAiPrime/16/01/01/0001/

## airybiprime._eval_expand_func#if:len(symbs) == 1/if:M is not None/if:(3*m).is_integer {lead}
The transformation is in principle
given by 03.08.16.0001.01 but note
that there is an error in this formula.
http://functions.wolfram.com/Bessel-TypeFunctions/AiryBiPrime/16/01/01/0001/
