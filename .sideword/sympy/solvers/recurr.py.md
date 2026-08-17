---
style: plain
---

## rsolve_poly#if:N <= r/if:solutions is not None/else/return {trail}
TBD

## rsolve_hyper#if:not f.is_zero/for:i, g in enumerate(inhomogeneous)/assign:R {lead}
FIXME: The call to rsolve_ratio below should suffice (rsolve_poly
call can be removed) but the XFAIL test_rsolve_ratio_missed must
be fixed first.

## rsolve_hyper#for:A, B in factors/for:z in roots(poly, Z).keys()/if:d == 0 and 0 != Add(*[recurr_coeffs[j]*j for j in range(1, r + 1)])/assign:sol {lead}
faster inline check (than calling rsolve_poly) for a
constant solution to a constant coefficient recurrence.

## rsolve_hyper#for:A, B in factors/for:z in roots(poly, Z).keys()/for:C in sol/assign:n0 {lead}
If there is a nonnegative root in the denominator of the ratio,
this indicates that the term y(n_root) is zero, and one should
start the product with the term y(n_root + 1).

## rsolve_hyper#if:hints.get('symbols', False)/assign:symbols {lead}
XXX: This returns the symbols in a non-deterministic order

## rsolve#assign:f {lead}
Preprocess user input to allow things like
y(n) + a*(y(n + 1) + y(n - 1))/2
