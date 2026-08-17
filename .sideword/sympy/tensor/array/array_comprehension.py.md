---
style: plain
---

## ArrayComprehension.bound_symbols {doc}
The list of dummy variables.

        Note
        ====

        Note that all variables are dummy variables since a limit without
        lower bound or upper bound is not accepted.
        

## ArrayComprehension._check_limits_validity#assign:new_limits {lead}
limits = sympify(limits)

## ArrayComprehension._check_limits_validity#for:var, inf, sup in limits/if:isinstance(sup, list) {lead}
since this is stored as an argument, it should be
a Tuple
