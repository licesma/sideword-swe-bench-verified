---
style: plain
---

## <module> {doc}
Symbolic inner product.

## InnerProduct {lead}
InnerProduct is not an QExpr because it is really just a regular commutative
number. We have gone back and forth about this, but we gain a lot by having
it subclass Expr. The main challenges were getting Dagger to work
(we use _eval_conjugate) and represent (we can use atoms and subs). Having
it be an Expr, mean that there are no commutative QExpr subclasses,
which simplifies the design of everything.

## InnerProduct._pretty#assign:bra {lead}
Print state contents

## InnerProduct._pretty#assign:height {lead}
Print brackets

## InnerProduct._pretty#assign:pform~1 {lead}
Build innerproduct
