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
Returns `True` if there is a chance for isomorphism. 

## field_isomorphism_pslq {doc}
Construct field isomorphism using PSLQ algorithm. 

## field_isomorphism_factor {doc}
Construct field isomorphism via factorization. 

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

## primitive_element#for:ext in extension[1:]/assign:erep/arg:h.gcd(p)/arg:p {trail}
ext as element of K

## primitive_element#for:ext in extension[1:]/assign:ogen {trail}
old gen as element of K
