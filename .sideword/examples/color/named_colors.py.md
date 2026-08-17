---
style: plain
---

## <module> {doc}

====================
List of named colors
====================

This plots a list of the named colors supported in matplotlib.
For more information on colors in matplotlib see

* the :doc:`/tutorials/colors/colors` tutorial;
* the `matplotlib.colors` API;
* the :doc:`/gallery/color/color_demo`.

----------------------------
Helper Function for Plotting
----------------------------
First we define a helper function for making a table of colors, then we use it
on some common color categories.


## plot_colortable#if:sort_colors is True {lead}
Sort colors by hue, saturation, value and name.

## <module>#call:plot_colortable~1 {lead}
\############################################################################
-----------
Base colors
-----------

## <module>#call:plot_colortable~2 {lead}
\############################################################################
---------------
Tableau Palette
---------------

## <module>#call:plot_colortable~3 {lead}
\############################################################################
----------
CSS Colors
----------

## <module> {post}
\############################################################################
-----------
XKCD Colors
-----------
XKCD colors are supported, but they produce a large figure, so we skip them
for now. You can use the following code if desired::

    xkcd_fig = plot_colortable(mcolors.XKCD_COLORS, "XKCD Colors")
    xkcd_fig.savefig("XKCD_Colors.png")

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.colors`
   - `matplotlib.colors.rgb_to_hsv`
   - `matplotlib.colors.to_rgba`
   - `matplotlib.figure.Figure.get_size_inches`
   - `matplotlib.figure.Figure.subplots_adjust`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.patches.Rectangle`
