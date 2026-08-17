---
style: plain
---

## egypt_graham_jewett#while:len(l) != len(set(l)) {lead}
l is now a list of integers whose reciprocals sum to x/y.
we shall now proceed to manipulate the elements of l without
changing the reciprocated sum until all elements are unique.

## egypt_graham_jewett#while:len(l) != len(set(l))/call:l.sort {trail}
so the list has duplicates. find a smallest pair

## egypt_graham_jewett#while:len(l) != len(set(l))/assign:l[i + 1] {lead}
we have now identified a pair of identical
elements: l[i] and l[i + 1].
now comes the application of the result of graham and jewett:

## egypt_graham_jewett#while:len(l) != len(set(l))/call:l.append {lead}
and we just iterate that until the list has no duplicates.
