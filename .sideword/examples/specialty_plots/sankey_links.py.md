---
style: plain
---

## <module> {doc}

======================================
Long chain of connections using Sankey
======================================

Demonstrate/test the Sankey class by producing a long chain of connections.


## side {doc}
Generate a side chain.

## corner {doc}
Generate a corner link.

## <module>#call:sankey.finish {post}
Notice:
1. The alignment doesn't drift significantly (if at all; with 16007
   subdiagrams there is still closure).
2. The first diagram is rotated 45 deg, so all other diagrams are rotated
   accordingly.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.sankey`
   - `matplotlib.sankey.Sankey`
   - `matplotlib.sankey.Sankey.add`
   - `matplotlib.sankey.Sankey.finish`
