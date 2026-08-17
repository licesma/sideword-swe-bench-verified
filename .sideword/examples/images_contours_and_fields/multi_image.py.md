---
style: plain
---

## <module> {doc}

===============
Multiple images
===============

Make a set of images with a single colormap, norm, and colorbar.


## data {lead}
Generate data with a range that varies from one plot to the next.

## vmin {lead}
Find the min and max of all colors for use in setting the color scale.

## update {lead}
Make images respond to changes in the norm of other images (e.g. via the
"edit axis, curves and images parameters" GUI on Qt), but be careful not to
recurse infinitely!

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.Normalize`
   - `matplotlib.cm.ScalarMappable.set_cmap`
   - `matplotlib.cm.ScalarMappable.set_norm`
   - `matplotlib.cm.ScalarMappable.set_clim`
   - `matplotlib.cbook.CallbackRegistry.connect`
