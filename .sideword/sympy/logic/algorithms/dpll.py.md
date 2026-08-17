---
style: plain
---

## <module> {doc}
Implementation of DPLL algorithm

Further improvements: eliminate calls to pl_true, implement branching rules,
efficient unit propagation.

References:
  - https://en.wikipedia.org/wiki/DPLL_algorithm
  - https://www.researchgate.net/publication/242384772_Implementations_of_the_DPLL_Algorithm


## dpll#assign:P, value~1 {lead}
compute DP kernel

## dpll#assign:unknown_clauses {lead}
end DP kernel

## dpll_int_repr#assign:P, value~1 {lead}
compute DP kernel

## dpll_int_repr#assign:unknown_clauses {lead}
end DP kernel

## pl_true_int_repr {lead}
\## helper methods for DPLL
