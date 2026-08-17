---
style: plain
---

## <module> {doc}

==========
Streamplot
==========

A stream plot, or streamline plot, is used to display 2D vector fields. This
example shows a few features of the `~.axes.Axes.streamplot` function:

* Varying the color along a streamline.
* Varying the density of streamlines.
* Varying the line width along a streamline.
* Controlling the starting points of streamlines.
* Streamlines skipping masked regions and NaN values.
* Unbroken streamlines even when exceeding the limit of lines within a single
  grid cell.


## <module>#call:axs[0].streamplot {lead}
 Varying density along a streamline

## strm {lead}
Varying color along a streamline

## lw {lead}
 Varying line width along a streamline

## seed_points {lead}
Controlling the starting points of the streamlines

## <module>#call:axs[3].plot {lead}
Displaying the starting points with blue symbols.

## mask {lead}
Create a mask

## <module>#call:plt.show {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.streamplot` / `matplotlib.pyplot.streamplot`
   - `matplotlib.gridspec.GridSpec`
