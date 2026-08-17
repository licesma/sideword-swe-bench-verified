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

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/assign:sargs {lead}
[A + B, C]  ->  [A, C] + [B, C]

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(B, Add)/assign:sargs {lead}
[A, B + C]  ->  [A, B] + [A, C]

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(A, Mul)/assign:a {lead}
[A*B, C] -> A*[B, C] + [A, C]*B

## Commutator._eval_expand_commutator#if:isinstance(A, Add)/elif:isinstance(B, Mul)/assign:a {lead}
[A, B*C] -> [A, B]*C + B*[A, C]

## Commutator._eval_expand_commutator#return {lead}
No changes, so return self

## Commutator.doit {doc}
 Evaluate commutator 
