---
style: plain
---

## <module> {doc}

Functions in ``polys.numberfields.subfield`` solve the "Subfield Problem" and
allied problems, for algebraic number fields.

Following Cohen (see [Cohen93]_ Section 4.5), we can define the main problem as
follows:

* **Subfield Problem:**

  Given two number fields $\mathbb{Q}(\alpha)$, $\mathbb{Q}(\beta)$
  via the minimal polynomials for their generators $\alpha$ and $\beta$, decide
  whether one field is isomorphic to a subfield of the other.

From a solution to this problem flow solutions to the following problems as
well:

* **Primitive Element Problem:**

  Given several algebraic numbers
  $\alpha_1, \ldots, \alpha_m$, compute a single algebraic number $\theta$
  such that $\mathbb{Q}(\alpha_1, \ldots, \alpha_m) = \mathbb{Q}(\theta)$.

* **Field Isomorphism Problem:**

  Decide whether two number fields
  $\mathbb{Q}(\alpha)$, $\mathbb{Q}(\beta)$ are isomorphic.

* **Field Membership Problem:**

  Given two algebraic numbers $\alpha$,
  $\beta$, decide whether $\alpha \in \mathbb{Q}(\beta)$, and if so write
  $\alpha = f(\beta)$ for some $f(x) \in \mathbb{Q}[x]$.


## is_isomorphism_possible {doc}
Necessary but not sufficient test for isomorphism. 

## field_isomorphism_pslq {doc}
Construct field isomorphism using PSLQ algorithm. 

## field_isomorphism_pslq#for:i in range(1, 5)/if:coeffs is None/break {lead}
PSLQ can't find an integer linear combination. Give up.

## field_isomorphism_pslq#for:i in range(1, 5)/if:coeffs != prev/else/break {lead}
Increasing precision didn't produce anything new. Give up.

## field_isomorphism_pslq#for:i in range(1, 5)/assign:coeffs~2 {lead}
We have
  c0 + c1*B + c2*B^2 + ... + cm-1*B^(m-1) - cm*A ~ 0.
So bring cm*A to the other side, and divide through by cm,
for an approximate representation of A as a polynomial in B.
(We know cm != 0 since `b.minpoly` is irreducible.)

## field_isomorphism_pslq#for:i in range(1, 5)/while:not coeffs[-1] {lead}
Throw away leading zeros.

## field_isomorphism_pslq#for:i in range(1, 5)/if:f.compose(h).rem(g).is_zero {lead}
We only have A ~ h(B). We must check whether the relation is exact.

## field_isomorphism_pslq#for:i in range(1, 5)/if:f.compose(h).rem(g).is_zero/return {lead}
Now we know that h(b) is in fact equal to _some conjugate of_ a.
But from the very precise approximation A ~ h(B) we can assume
the conjugate is a itself.

## field_isomorphism_factor {doc}
Construct field isomorphism via factorization. 

## field_isomorphism_factor#for:f, _ in factors/if:f.degree() == 1/assign:c {lead}
Any linear factor f(x) represents some conjugate of a in QQ(b).
We want to know whether this linear factor represents a itself.
Let f = x - c

## field_isomorphism_factor#for:f, _ in factors/if:f.degree() == 1/assign:coeffs {lead}
Write c as polynomial in b

## field_isomorphism_factor#for:f, _ in factors/if:f.degree() == 1/if:a.minpoly.same_root(r, a) {lead}
Check whether we got the number a

## field_isomorphism_factor#return {lead}
If none of the linear factors represented a in QQ(b), then in fact a is
not an element of QQ(b).

## _switch_domain#assign:frep {lead}
An algebraic relation f(a, b) = 0 over Q can also be written
g(b) = 0 where g is in Q(a)[x] and h(a) = 0 where h is in Q(b)[x].
This function transforms g into h where Q(b) = K.

## _linsolve#assign:c, d {lead}
Compute root of linear polynomial.

## primitive_element#assign:K/arg:(f, gen)/item:f {trail}
incrementally constructed field

## primitive_element#assign:reps/item:K.unit {trail}
representations of extension elements in K

## primitive_element#for:ext in extension[1:]/if:ext.is_Rational/call:coeffs.append/arg:0 {trail}
rational ext is not included in the expression of a primitive element

## primitive_element#for:ext in extension[1:]/if:ext.is_Rational/call:reps.append/arg:K.convert(ext)/arg:ext {trail}
but it is included in reps

## primitive_element#for:ext in extension[1:]/assign:erep/arg:h.gcd(p)/arg:p {trail}
ext as element of K

## primitive_element#for:ext in extension[1:]/assign:ogen {trail}
old gen as element of K

## primitive_element#if:K.ext.root.is_Rational {trail}
all extensions are rational
