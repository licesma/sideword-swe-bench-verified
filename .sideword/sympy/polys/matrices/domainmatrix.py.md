---
style: plain
---

## <module> {doc}


Module for the DomainMatrix class.

A DomainMatrix represents a matrix with elements that are in a particular
Domain. Each DomainMatrix internally wraps a DDM which is used for the
lower-level operations. The idea is that the DomainMatrix class provides the
convenience routines for converting between Expr and the poly domains as well
as unifying matrices with different domains.



## DomainMatrix.__mul__ {doc}
A * B

## DomainMatrix.__pow__ {doc}
A ** n

## DomainMatrix.__eq__ {doc}
A == B
