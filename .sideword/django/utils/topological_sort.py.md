---
style: plain
---

## topological_sort_as_sets {doc}

    Variation of Kahn's algorithm (1962) that returns sets.

    Take a dependency graph as a dictionary of node => dependencies.

    Yield sets of items in topological order, where the first set contains
    all nodes without dependencies, and each following set contains all
    nodes that may depend on the nodes only in the previously yielded sets.
    

## topological_sort_as_sets#while:todo/assign:todo {lead}
remove current from todo's nodes & dependencies
