---
style: plain
---

## heuristics#if:abs(z0) is S.Infinity/elif:e.is_Mul or e.is_Add or e.is_Pow or e.is_Function/for:a in e.args/if:l.has(S.Infinity) and l.is_finite is None/if:isinstance(e, Add)/if:not isinstance(m, Mul)~1 {trail}
try together

## heuristics#if:abs(z0) is S.Infinity/elif:e.is_Mul or e.is_Add or e.is_Pow or e.is_Function/for:a in e.args/if:l.has(S.Infinity) and l.is_finite is None/if:isinstance(e, Add)/if:not isinstance(m, Mul)~2 {trail}
try factor if the previous methods failed

## Limit.doit {doc}
Evaluates limit

## Limit.doit#if:z0.is_positive {lead}
gruntz fails on factorials but works with the gamma function
If no factorial term is present, e should remain unchanged.
factorial is defined to be zero for negative inputs (which
differs from gamma) so only rewrite for positive z0.

## Limit.doit#try/except:NotImplementedError/if:hints.get('sequence', True) and z0 is S.Infinity {lead}
Trying finding limits of sequences
