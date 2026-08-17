---
style: plain
---

## StdFactKB {doc}
A FactKB specialised for the built-in rules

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
    

## _ask#call:assumptions._tell {lead}
Store None into the assumptions so that recursive attempts at
evaluating the same fact don't trigger infinite recursion.

## _ask#try {lead}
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

## ManagedProperties.__init__#for:base in cls.__bases__/try/except:AttributeError/continue {trail}
not an assumption-aware class

## ManagedProperties.__init__#for:fact in _assume_defined {lead}
Finally, add any missing automagic property (e.g. for Basic)
