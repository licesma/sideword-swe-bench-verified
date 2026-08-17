---
style: plain
---

## <module> {doc}

==================
Fill Betweenx Demo
==================

Using `~.Axes.fill_betweenx` to color along the horizontal direction between
two curves.


## <module>#assign:fig, [ax, ax1] {lead}
\############################################################################
Now fill between x1 and x2 where a logical condition is met. Note this is
different than calling::

  fill_between(y[where], x1[where], x2[where])

because of edge effects over multiple contiguous regions.

## <module>#assign:x2~2 {lead}
Test support for masked arrays.

## <module>#call:plt.show {lead}
\############################################################################
This example illustrates a problem; because of the data gridding, there are
undesired unfilled triangles at the crossover points. A brute-force solution
would be to interpolate all arrays to a very fine grid before plotting.
