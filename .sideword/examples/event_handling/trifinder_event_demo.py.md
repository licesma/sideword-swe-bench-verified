---
style: plain
---

## <module> {doc}

====================
Trifinder Event Demo
====================

Example showing the use of a TriFinder object.  As the mouse is moved over the
triangulation, the triangle under the cursor is highlighted and the index of
the triangle is displayed in the plot title.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## n_angles {lead}
Create a Triangulation.

## trifinder {lead}
Use the triangulation's default TriFinder object.

## <module>#assign:fig, ax {lead}
Setup plot and callbacks.

## polygon#arg:[[0, 0], [0, 0]]/item:[0, 0]~1/item:0~1 {trail}
dummy data for (xs, ys)
