---
style: plain
---

## Optimization {doc}
 Abstract base class for rewriting optimization.

    Subclasses should implement ``__call__`` taking an expression
    as argument.

    Parameters
    ==========
    cost_function : callable returning number
    priority : number

    

## log2_opt#arg:cost_function {lead~1}
division & eval of transcendentals are expensive floating point operations...

## log2_opt#arg:cost_function {lead~2}
division

## log2_opt#arg:cost_function {lead~3}
transcendental

## _matinv_predicate {lead}
Optimization procedures for turning A**(-1) * x into MatrixSolve(A, x)

## _matinv_predicate#if:expr.is_MatMul and len(expr.args) == 2 {lead}
TODO: We should be able to support more than 2 elements

## optims_c99 {lead}
Collections of optimizations:
