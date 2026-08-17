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
You can control the color of the masked region. We copy the default colormap
before modifying it.

## <module>#call:axs[2].pcolormesh {lead}
Or use the default, which is transparent.

## <module>#import:matplotlib~2 {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
