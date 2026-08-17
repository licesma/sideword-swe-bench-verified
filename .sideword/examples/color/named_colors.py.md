---
style: plain
---

## <module> {doc}

====================
List of named colors
====================

This plots a list of the named colors supported in matplotlib. Note that
:ref:`xkcd colors <xkcd-colors>` are supported as well, but are not listed here
for brevity.

For more information on colors in matplotlib see

* the :doc:`/tutorials/colors/colors` tutorial;
* the `matplotlib.colors` API;
* the :doc:`/gallery/color/color_demo`.


## plot_colortable#if:sort_colors is True {lead}
Sort colors by hue, saturation, value and name.

## <module>#call:plt.show {lead}
Optionally plot the XKCD colors (Caution: will produce large figure)
xkcd_fig = plot_colortable(mcolors.XKCD_COLORS, "XKCD Colors")
xkcd_fig.savefig("XKCD_Colors.png")

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
