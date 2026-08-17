---
style: plain
---

## MatMul._entry#if:len(matrices) == 1 {trail}
situation like 2*X, matmul is just X

## MatMul._entry#try/if:not X.cols.is_number/assign:expand {lead}
Don't waste time in result.doit() if the sum bounds are symbolic

## MatMul.args_cnc {lead}
Needed for partial compatibility with Mul

## MatMul.args_cnc#assign:coeff_c, coeff_nc {lead}
I don't know how coeff could have noncommutative factors, but this
handles it.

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
    --------
        sympy.strategies.rm_id
    

## remove_ids#assign:factor, mmul {lead}
Separate Exprs from MatrixExprs in args

## remove_ids#assign:result {lead}
Apply standard rm_id for MatMuls

## remove_ids#if:result != mmul/return/arg:factor {trail}
Recombine and return

## only_squares {doc}
 factor matrices only if they are square 
