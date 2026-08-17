---
style: plain
---

## Product._eval_is_zero#if:self.has_finite_limits/return {lead}
A Product is zero only if its term is zero assuming finite limits.

## Product.doit#assign:reps {lead}
first make sure any definite limits have product
variables with matching assumptions

## Product.doit#if:reps/if:isinstance(did, tuple) {trail}
when separate=True

## Product._eval_product#if:definite and (dif < 100)/elif:term.is_Mul/assign:without_k, with_k {lead}
Factor in part without the summation variable and part with

## Product._eval_product#if:definite and (dif < 100)/elif:term.is_Mul/if:len(with_k) >= 2/assign:exclude, include {lead}
More than one term including k, so still a multiplication

## Product._eval_product#if:definite and (dif < 100)/elif:term.is_Mul/if:len(with_k) >= 2/else/assign:p {lead}
Just a single term
