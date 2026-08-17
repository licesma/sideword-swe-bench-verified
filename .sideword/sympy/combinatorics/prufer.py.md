---
style: plain
---

## Prufer {doc}

    The Prufer correspondence is an algorithm that describes the
    bijection between labeled trees and the Prufer code. A Prufer
    code of a labeled tree is unique up to isomorphism and has
    a length of n - 2.

    Prufer sequences were first used by Heinz Prufer to give a
    proof of Cayley's formula.

    References
    ==========

    .. [1] http://mathworld.wolfram.com/LabeledTree.html

    

## Prufer.to_prufer#for:edge in tree/assign:d[edge[0]] {lead}
Increment the value of the corresponding
node in the degree list as we encounter an
edge involving it.

## Prufer.to_prufer#for:i in range(n - 2)/for:x in range(n) {lead}
find the smallest leaf

## Prufer.to_prufer#for:i in range(n - 2)/assign:y {lead}
find the node it was connected to

## Prufer.to_prufer#for:i in range(n - 2)/call:L.append {lead}
record and update

## Prufer.to_tree#for:i in prufer/for:j in range(n)/if:d[j] == 1 {lead}
find the smallest leaf (degree = 1)

## Prufer.to_tree#for:i in prufer/assign:d[i] {lead}
(i, j) is the new edge that we append to the tree
and remove from the degree dictionary
