---
style: plain
---

## <module> {doc}

=============
QuadMesh Demo
=============

`~.axes.Axes.pcolormesh` uses a `~matplotlib.collections.QuadMesh`,
a faster generalization of `~.axes.Axes.pcolor`, but with some restrictions.

This demo illustrates a bug in quadmesh with masked data.


## Zm {lead}
The color array can include masked values.

## cmap {lead}
You can control the color of the masked region.

## <module>#call:axs[2].pcolormesh {lead}
Or use the default, which is transparent.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pcolormesh` / `matplotlib.pyplot.pcolormesh`
