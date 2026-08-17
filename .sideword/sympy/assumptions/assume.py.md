---
style: plain
---

## AssumptionsContext.add {doc}
Add an assumption.

## AppliedPredicate.is_Atom {trail}
do not attempt to decompose this

## Predicate.eval {doc}

        Evaluate self(expr) under the given assumptions.

        This uses only direct resolution methods, not logical inference.
        

## Predicate.eval#for:handler in self.handlers/for:subclass in mro/if:res is None {lead}
Do not stop if value returned is None
Try to check for higher classes

## Predicate.eval#for:handler in self.handlers/for:subclass in mro/if:_res is None/elif:res is None/assign:res {lead}
since first resolutor was conclusive, we keep that value

## Predicate.eval#for:handler in self.handlers/for:subclass in mro/if:_res is None/else/if:_res != res {lead}
only check consistency if both resolutors have concluded
