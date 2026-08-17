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
    

## _ask#assign:assumptions {lead}
FactKB which is dict-like and maps facts to their known values:

## _ask#assign:handler_map {lead}
A dict that maps facts to their handlers:

## _ask#assign:facts_to_check {lead}
This is our queue of facts to check:

## _ask#for:fact_i in facts_to_check {lead}
Loop over the queue as it extends

## _ask#for:fact_i in facts_to_check/if:fact_i in assumptions {lead}
If fact_i has already been determined then we don't need to rerun the
handler. There is a potential race condition for multithreaded code
though because it's possible that fact_i was checked in another
thread. The main logic of the loop below would potentially skip
checking assumptions[fact] in this case so we check it once after the
loop to be sure.

## _ask#for:fact_i in facts_to_check/assign:fact_i_value {lead}
Now we call the associated handler for fact_i if it exists.

## _ask#for:fact_i in facts_to_check/if:fact_i_value is not None {lead}
If we get a new value for fact_i then we should update our knowledge
of fact_i as well as any related facts that can be inferred using the
inference rules connecting the fact_i and any other fact values that
are already known.

## _ask#for:fact_i in facts_to_check/assign:fact_value {lead}
Usually if assumptions[fact] is now not None then that is because of
the call to deduce_all_facts above. The handler for fact_i returned
True or False and knowing fact_i (which is equal to fact in the first
iteration) implies knowing a value for fact. It is also possible
though that independent code e.g. called indirectly by the handler or
called in another thread in a multithreaded context might have
resulted in assumptions[fact] being set. Either way we return it.

## _ask#for:fact_i in facts_to_check/assign:new_facts_to_check {lead}
Extend the queue with other facts that might determine fact_i. Here
we randomise the order of the facts that are checked. This should not
lead to any non-determinism if all handlers are logically consistent
with the inference rules for the facts. Non-deterministic assumptions
queries can result from bugs in the handlers that are exposed by this
call to shuffle. These are pushed to the back of the queue meaning
that the inference graph is traversed in breadth-first order.

## _ask#if:fact in assumptions {lead}
The above loop should be able to handle everything fine in a
single-threaded context but in multithreaded code it is possible that
this thread skipped computing a particular fact that was computed in
another thread (due to the continue). In that case it is possible that
fact was inferred and is now stored in the assumptions dict but it wasn't
checked for in the body of the loop. This is an obscure case but to make
sure we catch it we check once here at the end of the loop.

## _ask#call:assumptions._tell {lead}
This query can not be answered. It's possible that e.g. another thread
has already stored None for fact but assumptions._tell does not mind if
we call _tell twice setting the same value. If this raises
InconsistentAssumptions then it probably means that another thread
attempted to compute this and got a value of True or False rather than
None. In that case there must be a bug in at least one of the handlers.
If the handlers are all deterministic and are consistent with the
inference rules then the same value should be computed for fact in all
threads.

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
