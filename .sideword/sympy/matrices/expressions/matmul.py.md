---
style: plain
---

## MatMul {lead}
XXX: MatMul should perhaps not subclass directly from Mul

## MatMul.__new__#assign:args {lead}
This must be removed aggressively in the constructor to avoid
TypeErrors from GenericIdentity().shape

## MatMul.__new__#if:not matrices/return {lead}
Should it be

return Basic.__neq__(cls, factor, GenericIdentity()) ?

## MatMul._entry#import:sympy.concrete.summations {lead}
Avoid cyclic imports

## MatMul._entry#if:len(matrices) == 1 {trail}
situation like 2*X, matmul is just X

## MatMul._entry#if:not any(isinstance(v, (Integer, int)) for v in ind_ranges) {lead}
Don't waste time in result.doit() if the sum bounds are symbolic

## MatMul._eval_transpose {doc}
Transposition of matrix multiplication.

        Notes
        =====

        The following rules are applied.

        Transposition for matrix multiplied with another matrix:
        `\\left(A B\\right)^{T} = B^{T} A^{T}`

        Transposition for matrix multiplied with scalar:
        `\\left(c A\\right)^{T} = c A^{T}`

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Transpose
        

## MatMul.doit#assign:expr {lead}
treat scalar*MatrixSymbol or scalar*MatPow separately

## MatMul.args_cnc {lead}
Needed for partial compatibility with Mul

## validate {doc}
 Checks for valid shapes for args of MatMul 

## newmul {lead}
Rules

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

## combine_powers {doc}
Combine consecutive powers with the same base into one, e.g.
    $$A \times A^2 \Rightarrow A^3$$

    This also cancels out the possible matrix inverses using the
    knowledgebase of :class:`~.Inverse`, e.g.,
    $$ Y \times X \times X^{-1} \Rightarrow Y $$
    

## combine_permutations {doc}
Refine products of permutation matrices as the products of cycles.
    

## combine_one_matrices {doc}

    Combine products of OneMatrix

    e.g. OneMatrix(2, 3) * OneMatrix(3, 4) -> 3 * OneMatrix(2, 4)
    

## distribute_monom {doc}

    Simplify MatMul expressions but distributing
    rational term to MatMul.

    e.g. 2*(A+B) -> 2*A + 2*B
    

## only_squares {doc}
factor matrices only if they are square
