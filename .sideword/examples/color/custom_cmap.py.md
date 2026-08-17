---
style: plain
---

## <module> {doc}

=========================================
Creating a colormap from a list of colors
=========================================

For more detail on creating and manipulating colormaps see
:doc:`/tutorials/colors/colormap-manipulation`.

Creating a :doc:`colormap </tutorials/colors/colormaps>` from a list of colors
can be done with the `.LinearSegmentedColormap.from_list` method.  You must
pass a list of RGB tuples that define the mixture of colors from 0 to 1.


Creating custom colormaps
=========================
It is also possible to create a custom mapping for a colormap. This is
accomplished by creating dictionary that specifies how the RGB channels
change from one end of the cmap to the other.

Example: suppose you want red to increase from 0 to 1 over the bottom
half, green to do the same over the middle half, and blue over the top
half.  Then you would use::

    cdict = {
        'red': (
            (0.0,  0.0, 0.0),
            (0.5,  1.0, 1.0),
            (1.0,  1.0, 1.0),
        ),
        'green': (
            (0.0,  0.0, 0.0),
            (0.25, 0.0, 0.0),
            (0.75, 1.0, 1.0),
            (1.0,  1.0, 1.0),
        ),
        'blue': (
            (0.0,  0.0, 0.0),
            (0.5,  0.0, 0.0),
            (1.0,  1.0, 1.0),
        )
    }

If, as in this example, there are no discontinuities in the r, g, and b
components, then it is quite simple: the second and third element of
each tuple, above, is the same -- call it "``y``".  The first element ("``x``")
defines interpolation intervals over the full range of 0 to 1, and it
must span that whole range.  In other words, the values of ``x`` divide the
0-to-1 range into a set of segments, and ``y`` gives the end-point color
values for each segment.

Now consider the green, ``cdict['green']`` is saying that for:

- 0 <= ``x`` <= 0.25, ``y`` is zero; no green.
- 0.25 < ``x`` <= 0.75, ``y`` varies linearly from 0 to 1.
- 0.75 < ``x`` <= 1, ``y`` remains at 1, full green.

If there are discontinuities, then it is a little more complicated. Label the 3
elements in each row in the ``cdict`` entry for a given color as ``(x, y0,
y1)``. Then for values of ``x`` between ``x[i]`` and ``x[i+1]`` the color value
is interpolated between ``y1[i]`` and ``y0[i+1]``.

Going back to a cookbook example::

    cdict = {
        'red': (
            (0.0,  0.0, 0.0),
            (0.5,  1.0, 0.7),
            (1.0,  1.0, 1.0),
        ),
        'green': (
            (0.0,  0.0, 0.0),
            (0.5,  1.0, 0.0),
            (1.0,  1.0, 1.0),
        ),
        'blue': (
            (0.0,  0.0, 0.0),
            (0.5,  0.0, 0.0),
            (1.0,  1.0, 1.0),
        )
    }

and look at ``cdict['red'][1]``; because ``y0 != y1``, it is saying that for
``x`` from 0 to 0.5, red increases from 0 to 1, but then it jumps down, so that
for ``x`` from 0.5 to 1, red increases from 0.7 to 1.  Green ramps from 0 to 1
as ``x`` goes from 0 to 0.5, then jumps back to 0, and ramps back to 1 as ``x``
goes from 0.5 to 1. ::

  row i:   x  y0  y1
                 /
                /
  row i+1: x  y0  y1

Above is an attempt to show that for ``x`` in the range ``x[i]`` to ``x[i+1]``,
the interpolation is between ``y1[i]`` and ``y0[i+1]``.  So, ``y0[0]`` and
``y1[-1]`` are never used.



## x {lead}
Make some illustrative fake data:

## colors {lead}
\##############################################################################
Colormaps from a list
---------------------

## colors#item:(1, 0, 0)/item:1 {trail}
R -> G -> B

## n_bins#item:3 {trail}
Discretizes the interpolation into bins

## cmap {lead}
Create the colormap

## im {lead}
Fewer bins will result in "coarser" colomap interpolation

## cdict1 {lead}
\##############################################################################
Custom colormaps
----------------

## cdict4 {lead}
Make a modified version of cdict3 with some transparency
in the middle of the range.

## cdict4#key:alpha/item:(0.5, 0.3, 0.3) {lead}
(0.25, 1.0, 1.0),

## cdict4#key:alpha/item:(1.0, 1.0, 1.0) {lead}
(0.75, 1.0, 1.0),

## blue_red1 {lead}
\##############################################################################
Now we will use this example to illustrate 2 ways of
handling custom colormaps.
First, the most direct and explicit:

## <module>#call:mpl.colormaps.register~1 {lead}
\##############################################################################
Second, create the map explicitly and register it.
Like the first method, this method works with any kind
of Colormap, not just
a LinearSegmentedColormap:

## <module>#assign:fig, axs~2 {lead}
\##############################################################################
Make the figure, with 4 subplots:

## <module>#assign:plt.rcParams['image.cmap'] {lead}
Now we will set the third cmap as the default.  One would
not normally do this in the middle of a script like this;
it is done here just to illustrate the method.

## <module>#call:axs[1, 1].plot {lead~1}
Or as yet another variation, we can replace the rcParams
specification *before* the imshow with the following *after*
imshow.
This sets the new default *and* sets the colormap of the last
image-like item plotted via pyplot, if any.


## <module>#call:axs[1, 1].plot {lead~2}
Draw a line with low zorder so it will be behind the image.

## <module>#call:im4.set_cmap {lead}
Here it is: changing the colormap for the current image and its
colorbar after they have been plotted.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors`
   - `matplotlib.colors.LinearSegmentedColormap`
   - `matplotlib.colors.LinearSegmentedColormap.from_list`
   - `matplotlib.cm`
   - `matplotlib.cm.ScalarMappable.set_cmap`
   - `matplotlib.cm.register_cmap`
