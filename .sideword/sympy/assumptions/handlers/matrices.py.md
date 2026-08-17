---
style: plain
---

## <module> {doc}

This module contains query handlers responsible for Matrices queries:
Square, Symmetric, Invertible etc.


## _~1#decorator:SquarePredicate.register {lead}
SquarePredicate

## _~2#decorator:SymmetricPredicate.register {lead}
SymmetricPredicate

## _~2#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## _~3#assign:base, exp {lead}
only for integer powers

## _~5#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## _~8#if:ask(Q.diagonal(expr), assumptions) {lead}
TODO: implement sathandlers system for the matrices.
Now it duplicates the general fact: Implies(Q.diagonal, Q.symmetric).

## _~10#decorator:InvertiblePredicate.register {lead}
InvertiblePredicate

## _~11#assign:base, exp {lead}
only for integer powers

## _~23#decorator:OrthogonalPredicate.register {lead}
OrthogonalPredicate

## _~24#assign:base, exp {lead}
only for integer powers

## _~32#decorator:UnitaryPredicate.register {lead}
UnitaryPredicate

## _~33#assign:base, exp {lead}
only for integer powers

## _~40#decorator:FullRankPredicate.register {lead}
FullRankPredicate

## _~41#assign:base, exp {lead}
only for integer powers

## _~47#decorator:PositiveDefinitePredicate.register {lead}
PositiveDefinitePredicate

## _~48#if:ask(Q.positive_definite(expr.args[0]), assumptions) {lead}
a power of a positive definite matrix is positive definite

## _~56#decorator:UpperTriangularPredicate.register {lead}
UpperTriangularPredicate

## _~58#assign:base, exp {lead}
only for integer powers

## _~66#decorator:LowerTriangularPredicate.register {lead}
LowerTriangularPredicate

## _~68#assign:base, exp {lead}
only for integer powers

## _is_empty_or_1x1 {lead}
DiagonalPredicate

## _~77#assign:base, exp {lead}
only for integer powers

## BM_elements {lead}
IntegerElementsPredicate

## BM_elements {doc}
 Block Matrix elements. 

## MS_elements {doc}
 Matrix Slice elements. 

## _~86#assign:base, exp {lead}
only for integer powers

## _~91#decorator:RealElementsPredicate.register_many {lead}
RealElementsPredicate

## _~92#assign:base, exp {lead}
only for integer powers

## _~96#decorator:ComplexElementsPredicate.register_many {lead}
ComplexElementsPredicate

## _~97#assign:base, exp {lead}
only for integer powers
