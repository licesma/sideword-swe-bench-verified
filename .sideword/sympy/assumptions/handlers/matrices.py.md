---
style: plain
---

## <module> {doc}

This module contains query handlers responsible for calculus queries:
infinitesimal, bounded, etc.


## AskSquareHandler {doc}

    Handler for key 'square'
    

## AskSymmetricHandler {doc}

    Handler for key 'symmetric'
    

## AskSymmetricHandler.MatMul#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## AskSymmetricHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskSymmetricHandler.MatrixSymbol#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## AskSymmetricHandler.MatrixSlice#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## AskInvertibleHandler {doc}

    Handler for key 'invertible'
    

## AskInvertibleHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskOrthogonalHandler {doc}

    Handler for key 'orthogonal'
    

## AskOrthogonalHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskUnitaryHandler {doc}

    Handler for key 'unitary'
    

## AskUnitaryHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskFullRankHandler {doc}

    Handler for key 'fullrank'
    

## AskFullRankHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskPositiveDefiniteHandler {doc}

    Handler for key 'positive_definite'
    

## AskPositiveDefiniteHandler.MatPow#if:ask(Q.positive_definite(expr.args[0]), assumptions) {lead}
a power of a positive definite matrix is positive definite

## AskUpperTriangularHandler {doc}

    Handler for key 'upper_triangular'
    

## AskUpperTriangularHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskLowerTriangularHandler {doc}

    Handler for key 'lower_triangular'
    

## AskLowerTriangularHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskDiagonalHandler {doc}

    Handler for key 'diagonal'
    

## AskDiagonalHandler.MatPow#assign:base, exp {lead}
only for integer powers

## BM_elements {doc}
 Block Matrix elements 

## MS_elements {doc}
 Matrix Slice elements 

## AskIntegerElementsHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskRealElementsHandler.MatPow#assign:base, exp {lead}
only for integer powers

## AskComplexElementsHandler.MatPow#assign:base, exp {lead}
only for integer powers
