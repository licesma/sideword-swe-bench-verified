---
style: plain
---

## assumptions {doc}
return the T/F assumptions of ``expr``

## assumptions#if:n.is_Symbol/assign:rv {trail}
are any important ones missing?

## common_assumptions#assign:assume {lead}
get all assumptions for each

## common_assumptions#for:i, e in enumerate(assume) {lead}
focus on those of interest that are True

## common_assumptions#assign:common {lead}
what assumptions are in common?

## common_assumptions#assign:a {lead}
which ones hold the same value

## failing_assumptions#return {trail}
{} or {assumption: value != desired}

## StdFactKB {doc}
A FactKB specialized for the built-in rules

    This is the only kind of FactKB that Basic objects should use.
    

## StdFactKB.__init__#if:not facts {lead}
save a copy of the facts dict

## as_property {doc}
Convert a fact name to the name of the corresponding property

## make_property {doc}
Create the automagic property corresponding to a fact.

## _ask {doc}

    Find the truth value for a property of an object.

    This function is called when a request is made to see what a fact
    value is.

    For this we use several techniques:

    First, the fact-evaluation function is tried, if it exists (for
    example _eval_is_integer). Then we try related facts. For example

        rational   -->   integer

    another example is joined rule:

        integer & !odd  --> even

    so in the latter case if we are looking at what 'even' value is,
    'integer' and 'odd' facts will be asked.

    In all cases, when we settle on some fact value, its implications are
    deduced, and the result is cached in ._assumptions.
    

## _ask#try~1 {lead}
Store None into the assumptions so that recursive attempts at
evaluating the same fact don't trigger infinite recursion.

Potentially in a multithreaded context it is possible that the
assumptions query for fact was already resolved in another thread. If
that happens and the query was resolved as True or False then
assumptions._tell will raise InconsistentAssumptions because of the
attempt to replace True/False with None. In that case it should be safe
to catch the exception and return the result that was computed in the
other thread.

XXX: Ideally this call to assumptions._tell would be removed. Its purpose
is to guard against infinite recursion if a query for one fact attempts
to evaluate a related fact for the same object. However really this is
just masking bugs because a query for a fact about obj should only query
the properties of obj.args and not obj itself. This is not easy to change
though because it requires fixing all of the buggy _eval_is_* handlers.

## _ask#try~2 {lead}
First try the assumption evaluation function if it exists

## _ask#assign:prereq {lead}
Try assumption's prerequisites

## _ask#for:pk in prereq/if:pk in handler_map/assign:ret_val {lead}
we might have found the value of fact

## _ask#return {lead}
Note: the result has already been cached

## ManagedProperties {doc}
Metaclass for classes with old-style assumptions

## ManagedProperties.__init__#for:k, v in cls.default_assumptions.items() {lead}
Put definite results directly into the class dict, for speed

## ManagedProperties.__init__#assign:derived_from_bases {lead}
protection e.g. for Integer.is_even=F <- (Rational.is_integer=F)

## ManagedProperties.__init__#for:base in cls.__bases__/if:default_assumptions is not None {lead}
is an assumption-aware class

## ManagedProperties.__init__#for:fact in _assume_defined {lead}
Finally, add any missing automagic property (e.g. for Basic)
