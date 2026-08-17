---
style: plain
---

## <module> {doc}
 Helpers for randomized testing 

## random_complex_number {doc}

    Return a random complex number.

    To reduce chance of hitting branch cuts or anything, we guarantee
    b <= Im z <= d, a <= Re z <= c

    When rational is True, a rational approximation to a random number
    is obtained within specified tolerance, if any.
    

## _randrange#if:seed is None/elif:is_sequence(seed)/assign:seed/arg:seed {trail}
make a copy

## _randint#if:seed is None/elif:is_sequence(seed)/assign:seed/arg:seed {trail}
make a copy
