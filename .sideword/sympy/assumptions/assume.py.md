---
style: plain
---

## <module> {doc}
A module which implements predicates and assumption context.

## AssumptionsContext.add {doc}
Add an assumption.

## AppliedPredicate.is_Atom {trail}
do not attempt to decompose this

## AppliedPredicate.arg#assign:args {lead}
Will be deprecated

## AppliedPredicate.arg#if:len(args) == 2/return {lead}
backwards compatibility

## AppliedPredicate.args#return {lead}
Will be deprecated and return normal Basic.func

## AppliedPredicate.func#return {lead}
Will be deprecated and return normal Basic.func

## AppliedPredicate.function {doc}

        Return the predicate.
        

## AppliedPredicate.function#return {lead}
Will be changed to self.args[0] after args overridding is removed

## AppliedPredicate.arguments {doc}

        Return the arguments which are applied to the predicate.
        

## AppliedPredicate.arguments#return {lead}
Will be changed to self.args[1:] after args overridding is removed

## PredicateMeta.__new__#if:"handler" not in dct {lead}
If handler is not defined, assign empty dispatcher.

## PredicateMeta.__doc__#if:cls is not Predicate and handler is not None/assign:docs {lead}
Append the handler's doc without breaking sphinx documentation.

## Predicate.name#return {lead}
May be overridden

## Predicate.register {doc}

        Register the signature to the handler.
        

## Predicate.register_many {doc}

        Register multiple signatures to same handler.
        

## Predicate.register_many._#for:t in types/if:not is_sequence(t)/assign:t/item:t {trail}
for convenience, allow passing `type` to mean `(type,)`

## Predicate.eval {doc}

        Evaluate ``self(*args)`` under the given assumptions.

        This uses only direct resolution methods, not logical inference.
        

## UndefinedPredicate.__new__#if:not isinstance(name, Str) {lead}
"handlers" parameter supports old design

## UndefinedPredicate.eval#call:SymPyDeprecationWarning( feature="Evaluating UndefinedPredicate", useinstead="multipledispatch handler of Predicate", issue=20873, deprecated_since_version="1.8" ).warn {lead}
Support for deprecated design
When old design is removed, this will always return None

## UndefinedPredicate.eval#for:handler in self.handlers/for:subclass in mro/if:res is None {lead}
Do not stop if value returned is None
Try to check for higher classes

## UndefinedPredicate.eval#for:handler in self.handlers/for:subclass in mro/if:_res is None/elif:res is None/assign:res {lead}
since first resolutor was conclusive, we keep that value

## UndefinedPredicate.eval#for:handler in self.handlers/for:subclass in mro/if:_res is None/else/if:_res != res {lead}
only check consistency if both resolutors have concluded
