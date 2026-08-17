---
style: plain
---

## _roots {doc}
 like roots, but works on higher-order polynomials. 

## TransferFunction.__truediv__#if:isinstance(other, Parallel) and len(other.args) == 2 and isinstance(other.args[0], TransferFunction) and isinstance(other.args[1], (Series, TransferFunction))/if:other.args[1] == self/return {lead}
plant and controller with unit feedback.

## Feedback.doit#assign:F_n, tf {lead}
F_n and F_d are resultant TFs of num and den of Feedback.
