---
style: plain
---

## change_mul#assign:c, nc {lead}
Sorting is needed so that we consistently collapse the same delta;
However, we must preserve the ordering of non-commutative terms

## change_mul#if:not dirac {trail}
there was no simple dirac

## change_mul#if:not dirac/if:new_args != sorted_args/else {trail}
if the node didn't change there is nothing to do

## deltaintegrate#if:f.func == DiracDelta {lead}
g(x) = DiracDelta(h(x))

## deltaintegrate#if:f.func == DiracDelta/if:h == f {trail}
can't simplify the expression

## deltaintegrate#if:f.func == DiracDelta/if:h == f/if:f.is_simple(x) {lead}
FIXME: the second term tells whether is DeltaDirac or Derivative
For integrating derivatives of DiracDelta we need the chain rule

## deltaintegrate#if:f.func == DiracDelta/if:h == f/else {trail}
let's try to integrate the simplified expression

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow {trail}
g(x) = a*b*c*f(DiracDelta(h(x)))*d*e

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow/if:f != g {trail}
the expansion worked

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow/if:f != g/else/assign:deltaterm, rest_mult {lead}
no expansion performed, try to extract a simple DiracDelta term

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow/if:f != g/else/if:not deltaterm/else/if:deltaterm.is_Mul {trail}
Take out any extracted factors

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow/if:f != g/else/if:not deltaterm/else/assign:n {lead}
Return the largest hyperreal term left after
repeated integration by parts.  For example,

  integrate(y*DiracDelta(x, 1),x) == y*DiracDelta(x,0),  not 0

This is so Integral(y*DiracDelta(x).diff(x),x).doit()
will return y*DiracDelta(x) instead of 0 or DiracDelta(x),
both of which are correct everywhere the value is defined
but give wrong answers for nested integration.

## deltaintegrate#if:f.func == DiracDelta/elif:f.is_Mul or f.is_Pow/if:f != g/else/if:not deltaterm/else/return {lead}
In some very weak sense, x=0 is still a singularity,
but we hope will not be of any practical consequence.
