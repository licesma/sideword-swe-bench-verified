---
style: plain
---

## <module> {doc}

==================
Animated histogram
==================

Use a path patch to draw a bunch of rectangles for an animated histogram.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## data {lead}
histogram our data with numpy

## left {lead}
get the corners of the rectangles for the histogram

## nverts {lead}
\##############################################################################
Here comes the tricky part -- we have to set up the vertex and path codes
arrays using ``plt.Path.MOVETO``, ``plt.Path.LINETO`` and
``plt.Path.CLOSEPOLY`` for each rect.

* We need 1 ``MOVETO`` per rectangle, which sets the initial point.
* We need 3 ``LINETO``'s, which tell Matplotlib to draw lines from
  vertex 1 to vertex 2, v2 to v3, and v3 to v4.
* We then need one ``CLOSEPOLY`` which tells Matplotlib to draw a line from
  the v4 to our initial vertex (the ``MOVETO`` vertex), in order to close the
  polygon.

.. note::

  The vertex for ``CLOSEPOLY`` is ignored, but we still need a placeholder
  in the ``verts`` array to keep the codes aligned with the vertices.

## patch {lead}
\##############################################################################
To animate the histogram, we need an ``animate`` function, which generates
a random set of numbers and updates the locations of the vertices for the
histogram (in this case, only the heights of each rectangle). ``patch`` will
eventually be a ``Patch`` object.

## animate#assign:data {lead}
simulate new data coming in

## <module>#assign:fig, ax {lead}
\##############################################################################
And now we build the `Path` and `Patch` instances for the histogram using
our vertices and codes. We add the patch to the `Axes` instance, and setup
the `FuncAnimation` with our animate function.
