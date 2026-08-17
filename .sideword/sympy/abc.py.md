---
style: plain
---

## <module>#assign:a, b, c, d, e, f, g, h, i, j {lead~1}
\#### Symbol definitions #####

## <module>#assign:a, b, c, d, e, f, g, h, i, j {lead~2}
Implementation note: The easiest way to avoid typos in the symbols()
parameter is to copy it from the left-hand side of the assignment.

## _latin {lead~1}
\#### Clashing-symbols diagnostics #####

## _latin {lead~2}
We want to know which names in SymPy collide with those in here.
This is mostly for diagnosing SymPy's namespace during SymPy development.

## _greek {lead}
OSINEQ should not be imported as they clash; gamma, pi and zeta clash, too

## _greek#arg:greeks {trail}
make a copy, so we can mutate it

## <module>#call:_greek.remove {lead}
Note: We import lamda since lambda is a reserved keyword in Python
