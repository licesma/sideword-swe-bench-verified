---
style: plain
---

## <module> {doc}

=====================
Hatch style reference
=====================

Hatches can be added to most polygons in Matplotlib, including `~.Axes.bar`,
`~.Axes.fill_between`, `~.Axes.contourf`, and children of `~.patches.Polygon`.
They are currently supported in the PS, PDF, SVG, OSX, and Agg backends. The WX
and Cairo backends do not currently support hatching.

See also :doc:`/gallery/images_contours_and_fields/contourf_hatching` for
an example using `~.Axes.contourf`, and
:doc:`/gallery/shapes_and_collections/hatch_demo` for more usage examples.



## <module>#assign:fig, axs~2 {lead}
\##############################################################################
Hatching patterns can be repeated to increase the density.

## <module>#assign:fig, axs~3 {lead}
\##############################################################################
Hatching patterns can be combined to create additional patterns.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches`
   - `matplotlib.patches.Rectangle`
   - `matplotlib.axes.Axes.add_patch`
   - `matplotlib.axes.Axes.text`
