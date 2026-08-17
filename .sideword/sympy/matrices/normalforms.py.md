---
style: plain
---

## <module> {doc}
Functions returning normal forms of matrices

## _to_domain {doc}
Convert Matrix to DomainMatrix

## _to_domain#assign:ring {lead}
XXX: deprecated support for RawMatrix:

## invariant_factors {doc}

    Return the tuple of abelian invariants for a matrix `m`
    (as in the Smith-Normal form)

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Smith_normal_form#Algorithm
    .. [2] http://sierra.nmsu.edu/morandi/notes/SmithNormalForm.pdf

    

## invariant_factors#if:hasattr(m, "ring") {lead}
XXX: deprecated.

## hermite_normal_form#if:D is not None and not ZZ.of_type(D) {lead}
Accept any of Python int, SymPy Integer, and ZZ itself:
