---
style: plain
---

## <module> {doc}

===========================
Centered spines with arrows
===========================

This example shows a way to draw a "math textbook" style plot, where the
spines ("axes lines") are drawn at ``x = 0`` and ``y = 0``, and have arrows at
their ends.


## <module>#call:ax.spines[["left", "bottom"]].set_position {lead}
Move the left and bottom spines to x = 0 and y = 0, respectively.

## <module>#call:ax.spines[["top", "right"]].set_visible {lead}
Hide the top and right spines.

## <module>#call:ax.plot~1 {lead}
Draw arrows (as black triangles: ">k"/"^k") at the end of the axes.  In each
case, one of the coordinates (0) is a data coordinate (i.e., y = 0 or x = 0,
respectively) and the other one (1) is an axes coordinate (i.e., at the very
right/top of the axes).  Also, disable clipping (clip_on=False) as the marker
actually spills out of the axes.

## x {lead}
Some sample data.
