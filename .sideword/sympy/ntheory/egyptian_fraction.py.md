---
style: plain
---

## egyptian_fraction#assign:x, y~1 {lead}
common cases that all methods agree on

## egyptian_fraction#assign:x, y~2 {lead}
work in Python ints

## egyptian_fraction#assign:x, y~2/item:rem.p {post}
assert x < y and gcd(x, y) = 1

## egypt_greedy#if:x == 1 {lead}
assumes gcd(x, y) == 1

## egypt_graham_jewett#assign:l {lead}
assumes gcd(x, y) == 1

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

## egypt_takenouchi#if:x == 3 {lead}
assumes gcd(x, y) == 1
special cases for 3/y

## egypt_golomb#if:x == 1 {lead}
assumes x < y and gcd(x, y) == 1

## egypt_harmonic#assign:rv {lead}
assumes r is Rational
