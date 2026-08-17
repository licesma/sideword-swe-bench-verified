---
style: plain
---

## MutablePolyDenseMatrix.__new__#if:not args/if:ring is None {lead}
PolyMatrix(ring=QQ[x])

## MutablePolyDenseMatrix.__new__#if:not args/elif:isinstance(args[0], list)/if:not elements/assign:rows, cols, items {lead}
PolyMatrix([])

## MutablePolyDenseMatrix.__new__#if:not args/elif:isinstance(args[0], list)/if:not elements/elif:isinstance(elements[0], (list, tuple))/assign:rows, cols {lead}
PolyMatrix([[1, 2]], x)

## MutablePolyDenseMatrix.__new__#if:not args/elif:isinstance(args[0], list)/if:not elements/else/assign:rows, cols {lead}
PolyMatrix([1, 2], x)

## MutablePolyDenseMatrix.__new__#if:not args/elif:[type(a) for a in args[:3]] == [int, int, list]/assign:rows, cols, items, gens {lead}
PolyMatrix(2, 2, [1, 2, 3, 4], x)

## MutablePolyDenseMatrix.__new__#if:not args/elif:[type(a) for a in args[:3]] == [int, int, type(lambda: 0)]/assign:rows, cols, func, gens {lead}
PolyMatrix(2, 2, lambda i, j: i+j, x)

## MutablePolyDenseMatrix.__new__#if:len(gens) == 1 and isinstance(gens[0], tuple) {lead}
PolyMatrix([[1]], x, y) vs PolyMatrix([[1]], (x, y))

## MutablePolyDenseMatrix.__new__#if:len(gens) == 1 and isinstance(gens[0], tuple)/assign:gens {post}
gens is now a tuple (x, y)

## MutablePolyDenseMatrix.from_list#assign:items {lead}
items can be Expr, Poly, or a mix of Expr and Poly

## MutablePolyDenseMatrix.from_list#if:ring is not None {lead}
Identify the ring for the polys

## MutablePolyDenseMatrix.from_list#if:ring is not None/if:isinstance(ring, str) {lead}
Parse a domain string like 'QQ[x]'

## MutablePolyDenseMatrix.from_list#if:polys {lead}
Efficiently convert when all elements are Poly

## MutablePolyDenseMatrix.from_list#assign:elements_lol {lead}
Convert to domain elements and construct DomainMatrix

## MutablePolyDenseMatrix.rref#if:not (self.domain.is_Field and all(p.is_ground for p in self)) {lead}
If this is K[x] then computes RREF in ground field K.

## MutablePolyDenseMatrix.nullspace#if:not (self.domain.is_Field and all(p.is_ground for p in self)) {lead}
If this is K[x] then computes nullspace in ground field K.
