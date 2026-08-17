---
style: plain
---

## <module> {doc}

General binary relations.


## BinaryRelation._compare_reflexive#param:self {post}
quick exit for structurally same arguments
do not check != here because it cannot catch the
equivalent arguements with different structures.

## BinaryRelation._compare_reflexive#if:lhs is S.NaN or rhs is S.NaN {lead}
reflexivity does not hold to NaN

## BinaryRelation.eval#assign:ret~1 {lead}
quick exit for structurally same arguments

## BinaryRelation.eval#assign:lhs, rhs {lead}
don't perform simplify on args here. (done by AppliedBinaryRelation._eval_ask)
evaluate by multipledispatch

## BinaryRelation.eval#if:self.is_reflexive {lead}
check reversed order if the relation is reflexive

## AppliedBinaryRelation {doc}

    The class of expressions resulting from applying ``BinaryRelation``
    to the arguments.

    

## AppliedBinaryRelation.lhs {doc}
The left-hand side of the relation.

## AppliedBinaryRelation.rhs {doc}
The right-hand side of the relation.

## AppliedBinaryRelation.reversed {doc}

        Try to return the relationship with sides reversed.
        

## AppliedBinaryRelation.reversedsign {doc}

        Try to return the relationship with signs reversed.
        

## AppliedBinaryRelation._eval_ask#if:any(rel in conj_assumps for rel in (self, self.reversed)) {lead}
After CNF in assumptions module is modified to take polyadic
predicate, this will be removed

## AppliedBinaryRelation._eval_ask#assign:ret {lead}
evaluation using multipledispatching

## AppliedBinaryRelation._eval_ask#assign:args {lead}
simplify the args and try again
