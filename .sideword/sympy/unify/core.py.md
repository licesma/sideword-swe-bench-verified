---
style: plain
---

## <module> {doc}
 Generic Unification algorithm for expression trees with lists of children

This implementation is a direct translation of

Artificial Intelligence: A Modern Approach by Stuart Russel and Peter Norvig
Second edition, section 9.2, page 276

It is modified in the following ways:

1.  We allow associative and commutative Compound expressions. This results in
    combinatorial blowup.
2.  We explore the tree lazily.
3.  We provide generic interfaces to symbolic algebra libraries in Python.

A more traditional version can be found here
http://aima.cs.berkeley.edu/python/logic.html


## Compound {doc}
 A little class to represent an interior node in the tree

    This is analogous to SymPy.Basic for non-Atoms
    

## Variable {doc}
 A Wild token 

## CondVariable {doc}
 A wild token that matches conditionally.

    arg   - a wild token.
    valid - an additional constraining function on a match.
    

## occur_check {doc}
 var occurs in subtree owned by x? 

## assoc {doc}
 Return copy of d with key associated to val 

## is_args {doc}
 Is x a traditional iterable? 
