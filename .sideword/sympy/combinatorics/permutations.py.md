---
style: plain
---

## _af_pow#if:n == 1/else/assign:b {lead}
use binary multiplication

## Cycle.__missing__ {doc}
Enter arg into dictionary and return arg.

## Permutation.__new__#assign:ok {lead}
a) ()
b) (1) = identity
c) (1, 2) = cycle
d) ([1, 2, 3]) = array form
e) ([[1, 2]]) = cyclic form
f) (Cycle) = conversion to permutation
g) (Permutation) = adjust size or return copy

## Permutation.__new__#if:not args {trail}
a

## Permutation.__new__#if:not args/elif:len(args) > 1 {trail}
c

## Permutation.__new__#if:len(args) == 1/if:isinstance(a, cls) {trail}
g

## Permutation.__new__#if:len(args) == 1/if:isinstance(a, Cycle) {trail}
f

## Permutation.__new__#if:len(args) == 1/if:not is_sequence(a) {trail}
b

## Permutation.__new__#assign:args {lead}
safe to assume args are valid; this also makes a copy
of the args

## Permutation.__new__#if:is_cycle~1 {trail}
e

## Permutation.__new__#if:is_cycle~1/else {trail}
d

## Permutation.__new__#assign:temp~1 {lead}
if there are n elements present, 0, 1, ..., n-1 should be present
unless a cycle notation has been provided. A 0 will be added
for convenience in case one wants to enter permutations where
counting starts from 1.

## Permutation.__new__#if:is_cycle~2/assign:c {lead}
it's not necessarily canonical so we won't store
it -- use the array form instead

## Permutation.__new__#if:size and size > len(aform)/call:aform.extend {lead}
don't allow for truncation of permutation which
might split a cycle and lead to an invalid aform
but do allow the permutation size to be increased

## Permutation._hashable_content#return {lead}
the array_form (a list) is the Permutation arg, so we need to
return a tuple, instead

## Permutation.list#if:size is not None/if:size > self.size/else/assign:i {lead}
find first value from rhs where rv[i] != i

## Permutation.__sub__ {doc}
Return the permutation that is other lower in rank than self.

        See Also
        ========

        __add__
        

## Permutation.rmul_with_af {doc}

        same as rmul, but the elements of args are Permutation objects
        which have _array_form
        

## Permutation.mul_inv {doc}

        other*~self, self and other have _array_form
        

## Permutation.__rmul__ {doc}
This is needed to coerce other to Permutation in rmul.

## Permutation.__mul__#assign:b {lead}
__rmul__ makes sure the other is a Permutation

## Permutation.__call__#if:len(i) == 1 {lead}
list indices can be Integer or int; leave this
as it is (don't test or convert it) because this
gets called a lot and should be fast

## Permutation.__call__#if:len(i) == 1/if:len(i) != self.size {lead}
P([a, b, c])

## Permutation.__call__#return {lead}
P(1, 2, 3)

## Permutation.apply {doc}
Apply the permutation to an expression.

        Parameters
        ==========

        i : Expr
            It should be an integer between $0$ and $n-1$ where $n$
            is the size of the permutation.

            If it is a symbol or a symbolic expression that can
            have integer values, an ``AppliedPermutation`` object
            will be returned which can represent an unevaluated
            function.

        Notes
        =====

        Any permutation can be defined as a bijective function
        $\sigma : \{ 0, 1, \dots, n-1 \} \rightarrow \{ 0, 1, \dots, n-1 \}$
        where $n$ denotes the size of the permutation.

        The definition may even be extended for any set with distinctive
        elements, such that the permutation can even be applied for
        real numbers or such, however, it is not implemented for now for
        computational reasons and the integrity with the group theory
        module.

        This function is similar to the ``__call__`` magic, however,
        ``__call__`` magic already has some other applications like
        permuting an array or attatching new cycles, which would
        not always be mathematically consistent.

        This also guarantees that the return type is a SymPy integer,
        which guarantees the safety to use assumptions.
        

## Permutation.cycle_structure#return/arg:rv {trail}
make a copy

## Permutation.print_cyclic {lead}
XXX Deprecated flag

## _merge {doc}

    Merges two sorted arrays and calculates the inversion count.

    Helper function for calculating inversions. This method is
    for internal use only.
    
