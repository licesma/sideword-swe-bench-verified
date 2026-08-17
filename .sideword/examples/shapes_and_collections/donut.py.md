---
style: plain
---

## <module> {doc}

=============
Mmh Donuts!!!
=============

Draw donuts (miam!) using `~.path.Path`\s and `~.patches.PathPatch`\es.
This example shows the effect of the path's orientations in a compound path.


## vertices {lead}
Concatenate the inside and outside subpaths together, changing their
order as needed

## <module>#for:i, (inside, outside) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)))/assign:vertices[:, 0] {lead}
Shift the path

## all_codes {lead}
The codes will be all "LINETO" commands, except for "MOVETO"s at the
beginning of each subpath

## path {lead}
Create the Path object

## patch {lead}
Add plot it

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.path`
   - `matplotlib.path.Path`
   - `matplotlib.patches`
   - `matplotlib.patches.PathPatch`
   - `matplotlib.patches.Circle`
   - `matplotlib.axes.Axes.add_patch`
   - `matplotlib.axes.Axes.annotate`
   - `matplotlib.axes.Axes.set_aspect`
   - `matplotlib.axes.Axes.set_xlim`
   - `matplotlib.axes.Axes.set_ylim`
   - `matplotlib.axes.Axes.set_title`
