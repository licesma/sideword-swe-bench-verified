---
style: plain
---

## Trace._eval_derivative#if:isinstance(expr, Trace)/raise:NotImplementedError {lead}
Avoid looping infinitely:

## Trace._eval_derivative_matrix_lines#for:lr in r/if:lr.higher == 1/else/assign:lr.higher {lead}
This is not a matrix line:

## Trace.doit#if:kwargs.get('deep', True)/else/if:isinstance(self.arg, MatrixBase) {lead}
_eval_trace would go too deep here
