---
style: plain
---

## <module> {doc}

==================
Colormap reference
==================

Reference for colormaps included with Matplotlib.

A reversed version of each of these colormaps is available by appending
``_r`` to the name, as shown in :ref:`reverse-cmap`.

See :doc:`/tutorials/colors/colormaps` for an in-depth discussion about
colormaps, including colorblind-friendliness, and
:doc:`/tutorials/colors/colormap-manipulation` for a guide to creating
colormaps.


## plot_color_gradients#assign:nrows {lead}
Create figure and adjust figure height to number of colormaps

## plot_color_gradients#for:ax in axs {lead}
Turn off *all* ticks & spines, not just the ones with colormaps.

## <module>#call:plot_color_gradients {lead}
\##############################################################################
.. _reverse-cmap:

Reversed colormaps
------------------

Append ``_r`` to the name of any built-in colormap to get the reversed
version:

## <module>#call:plot_color_gradients/arg:['viridis', 'viridis_r']/item:'viridis' {post}
The built-in reversed colormaps are generated using `.Colormap.reversed`.
For an example, see :ref:`reversing-colormap`

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.colors`
   - `matplotlib.axes.Axes.imshow`
   - `matplotlib.figure.Figure.text`
   - `matplotlib.axes.Axes.set_axis_off`
