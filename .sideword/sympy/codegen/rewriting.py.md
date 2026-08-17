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

## FuncMinusOneOptim.__init__#assign:weight {trail}
<-- this is an arbitrary number (heuristic)

## FuncMinusOneOptim.replace_in_Add {doc}
 passed as second argument to Basic.replace(...) 

## FuncMinusOneOptim.replace_in_Add#for:with_func in terms_with_func/if:coeff is not None and coeff.is_number and sign(coeff) == -sign(numsum)/if:do_substitute {trail}
advantageous substitution

## _matinv_predicate {lead}
Optimization procedures for turning A**(-1) * x into MatrixSolve(A, x)

## _matinv_predicate#if:expr.is_MatMul and len(expr.args) == 2 {lead}
TODO: We should be able to support more than 2 elements

## optims_c99 {lead}
Collections of optimizations:
