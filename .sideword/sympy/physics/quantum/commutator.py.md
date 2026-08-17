---
style: plain
---

## <module> {doc}
The commutator: [A,B] = A*B - B*A.

## Commutator {lead}
-----------------------------------------------------------------------------
Commutator
-----------------------------------------------------------------------------

## Commutator.eval#assign:ca, nca {lead}
[xA,yB]  ->  xy*[A,B]

## Commutator.eval#if:a.compare(b) == 1 {lead}
Canonical ordering of arguments
The Commutator [A, B] is in canonical form if A < B.

## Commutator._expand_pow#if:not exp.is_integer or not exp.is_constant() or abs(exp) <= 1/return {lead}
nothing to do

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/assign:sargs {lead}
[A + B, C]  ->  [A, C] + [B, C]

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(B, Add)/assign:sargs {lead}
[A, B + C]  ->  [A, B] + [A, C]

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(A, Mul)/assign:a {lead}
[A*B, C] -> A*[B, C] + [A, C]*B

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(B, Mul)/assign:a {lead}
[A, B*C] -> [A, B]*C + B*[A, C]

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(A, Pow)/return {lead}
[A**n, C] -> A**(n - 1)*[A, C] + A**(n - 2)*[A, C]*A + ... + [A, C]*A**(n-1)

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(B, Pow)/return {lead}
[A, C**n] -> C**(n - 1)*[C, A] + C**(n - 2)*[C, A]*C + ... + [C, A]*C**(n-1)

## Commutator._eval_expand_commutator#return {lead}
No changes, so return self

## Commutator.doit {doc}
 Evaluate commutator 
