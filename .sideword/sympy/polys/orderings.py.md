---
style: plain
---

## <module> {doc}
Definitions of monomial orderings. 

## MonomialOrder {doc}
Base class for monomial orderings. 

## LexOrder {doc}
Lexicographic order of monomials. 

## GradedLexOrder {doc}
Graded lexicographic order of monomials. 

## ReversedGradedLexOrder {doc}
Reversed graded lexicographic order of monomials. 

## monomial_key {doc}

    Return a function defining admissible order on monomials.

    The result of a call to :func:`monomial_key` is a function which should
    be used as a key to :func:`sorted` built-in function, to provide order
    in a set of monomials of the same length.

    Currently supported monomial orderings are:

    1. lex       - lexicographic order (default)
    2. grlex     - graded lexicographic order
    3. grevlex   - reversed graded lexicographic order
    4. ilex, igrlex, igrevlex - the corresponding inverse orders

    If the ``order`` input argument is not a string but has ``__call__``
    attribute, then it will pass through with an assumption that the
    callable object defines an admissible order on monomials.

    If the ``gens`` input argument contains a list of generators, the
    resulting key function can be used to sort SymPy ``Expr`` objects.

    

## _ItemGetter {doc}
Helper class to return a subsequence of values.
