---
style: plain
---

## <module> {doc}
Computations with ideals of polynomial rings.

## Ideal._contains_elem {doc}
Implementation of element containment.

## Ideal._contains_ideal {doc}
Implementation of ideal containment.

## Ideal._quotient {doc}
Implementation of ideal quotient.

## Ideal._intersect {doc}
Implementation of ideal intersection.

## Ideal.is_whole_ring {doc}
Return True if ``self`` is the whole ring.

## Ideal.is_zero {doc}
Return True if ``self`` is the zero ideal.

## Ideal._equals {doc}
Implementation of ideal equality.

## Ideal.is_prime {doc}
Return True if ``self`` is a prime ideal.

## Ideal.is_maximal {doc}
Return True if ``self`` is a maximal ideal.

## Ideal.is_radical {doc}
Return True if ``self`` is a radical ideal.

## Ideal.is_primary {doc}
Return True if ``self`` is a primary ideal.

## Ideal.is_principal {doc}
Return True if ``self`` is a principal ideal.

## Ideal.radical {doc}
Compute the radical of ``self``.

## Ideal.depth {doc}
Compute the depth of ``self``.

## Ideal.height {doc}
Compute the height of ``self``.

## Ideal.__init__ {lead~1}
TODO more

## Ideal.__init__ {lead~2}
non-implemented methods end here

## Ideal._check_ideal {doc}
Helper to check ``J`` is an ideal of our ring.

## Ideal.saturate {doc}

        Compute the ideal saturation of ``self`` by ``J``.

        That is, if ``self`` is the ideal `I`, compute the set
        `I : J^\infty = \{x \in R | xJ^n \subset I \text{ for some } n\}`.
        

## Ideal.saturate#raises:NotImplementedError {post}
Note this can be implemented using repeated quotient

## Ideal.reduce_element {doc}

        Reduce the element ``x`` of our ring modulo the ideal ``self``.

        Here "reduce" has no specific meaning: it could return a unique normal
        form, simplify the expression a bit, or just do nothing.
        

## Ideal._first_power#return {lead}
Raising to any power but 1 returns a new instance. So we mult by 1
here so that the first power is no exception.

## ModuleImplementedIdeal {doc}

    Ideal implementation relying on the modules code.

    Attributes:

    - _module - the underlying module
    

## ModuleImplementedIdeal._product {lead}
NOTE this is the only method using the fact that the module is a SubModule
