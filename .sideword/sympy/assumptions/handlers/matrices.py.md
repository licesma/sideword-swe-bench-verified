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

## AskSymmetricHandler.MatrixSymbol#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## AskSymmetricHandler.MatrixSlice#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## AskInvertibleHandler {doc}

    Handler for key 'invertible'
    

## AskOrthogonalHandler {doc}

    Handler for key 'orthogonal'
    

## AskUnitaryHandler {doc}

    Handler for key 'unitary'
    

## AskFullRankHandler {doc}

    Handler for key 'fullrank'
    

## AskPositiveDefiniteHandler {doc}

    Handler for key 'positive_definite'
    

## AskUpperTriangularHandler {doc}

    Handler for key 'upper_triangular'
    

## AskLowerTriangularHandler {doc}

    Handler for key 'lower_triangular'
    

## AskDiagonalHandler {doc}

    Handler for key 'diagonal'
    

## BM_elements {doc}
 Block Matrix elements 

## MS_elements {doc}
 Matrix Slice elements 
