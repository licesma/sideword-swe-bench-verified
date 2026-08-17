---
style: plain
---

## <module> {doc}
Sparse rational function fields. 

## field {doc}
Construct new rational function field returning (field, x1, ..., xn). 

## xfield {doc}
Construct new rational function field returning (field, (x1, ..., xn)). 

## vfield {doc}
Construct new rational function field and inject generators into global namespace. 

## sfield#if:opt.domain is None/assign:coeffs {lead}
NOTE: this is inefficient because construct_domain() automatically
performs conversion to the target domain. It shouldn't do this.

## FracField {doc}
Multivariate distributed rational function field. 

## FracField._gens {doc}
Return a list of polynomial generators. 

## FracField._rebuild_expr._rebuild#if:generator is not None/elif:expr.is_Pow or isinstance(expr, (ExpBase, Exp1))/for:gen, (bg, eg) in powers {lead}
look for bg**eg whose integer power may be b**e

## FracElement {doc}
Element of multivariate distributed rational function field. 

## FracElement.__pos__ {doc}
Negate all coefficients in ``f``. 

## FracElement.__neg__ {doc}
Negate all coefficients in ``f``. 

## FracElement.__add__ {doc}
Add rational functions ``f`` and ``g``. 

## FracElement.__sub__ {doc}
Subtract rational functions ``f`` and ``g``. 

## FracElement.__mul__ {doc}
Multiply rational functions ``f`` and ``g``. 

## FracElement.__truediv__ {doc}
Computes quotient of fractions ``f`` and ``g``. 

## FracElement.__pow__ {doc}
Raise ``f`` to a non-negative power ``n``. 
