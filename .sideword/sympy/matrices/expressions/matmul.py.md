---
style: plain
---

## MatMul {lead}
XXX: MatMul should perhaps not subclass directly from Mul

## MatMul.__new__#assign:args~1 {lead}
This must be removed aggressively in the constructor to avoid
TypeErrors from GenericIdentity().shape

## MatMul.__new__#if:not matrices/return {lead}
Should it be

return Basic.__neq__(cls, factor, GenericIdentity()) ?

## MatMul._entry#if:len(matrices) == 1 {trail}
situation like 2*X, matmul is just X

## MatMul._entry#if:not any(isinstance(v, (Integer, int)) for v in ind_ranges) {lead}
Don't waste time in result.doit() if the sum bounds are symbolic

## MatMul.doit#assign:mats {lead}
treat scalar*MatrixSymbol or scalar*MatPow separately

## MatMul.args_cnc {lead}
Needed for partial compatibility with Mul

## validate {doc}
 Checks for valid shapes for args of MatMul 

## newmul {lead}
Rules

## xxinv {doc}
 Y * X * X.I -> Y 

## xxinv#for:i, (X, Y) in enumerate(zip(matrices[:-1], matrices[1:]))/try/except:ValueError {trail}
Y might not be invertible

## remove_ids {doc}
 Remove Identities from a MatMul

    This is a modified version of sympy.strategies.rm_id.
    This is necesssary because MatMul may contain both MatrixExprs and Exprs
    as args.

    See Also
    ========

    sympy.strategies.rm_id
    

## remove_ids#assign:factor, mmul {lead}
Separate Exprs from MatrixExprs in args

## remove_ids#assign:result {lead}
Apply standard rm_id for MatMuls

## remove_ids#if:result != mmul/return/arg:factor {trail}
Recombine and return

## combine_powers#import:sympy.matrices.expressions {lead}
combine consecutive powers with the same base into one
e.g. A*A**2 -> A**3

## only_squares {doc}
factor matrices only if they are square
