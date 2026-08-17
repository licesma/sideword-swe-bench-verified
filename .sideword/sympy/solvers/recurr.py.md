---
style: plain
---

## rsolve_poly#if:N <= r/if:solutions is not None/else/return {trail}
TBD

## rsolve_hyper#for:A, B in factors/for:z in roots(poly, Z).keys()/if:C is not None and C is not S.Zero/assign:n0 {lead}
If there is a nonnegative root in the denominator of the ratio,
this indicates that the term y(n_root) is zero, and one should
start the product with the term y(n_root + 1).

## rsolve#assign:f {lead}
Preprocess user input to allow things like
y(n) + a*(y(n + 1) + y(n - 1))/2
