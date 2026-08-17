---
style: plain
---

## <module> {doc}

==========================================
Blend transparency with color in 2D images
==========================================

Blend transparency with color to highlight parts of data with imshow.

A common use for `matplotlib.pyplot.imshow` is to plot a 2D statistical
map. The function makes it easy to visualize a 2D matrix as an image and add
transparency to the output. For example, one can plot a statistic (such as a
t-statistic) and color the transparency of each pixel according to its p-value.
This example demonstrates how you can achieve this effect.

First we will generate some data, in this case, we'll create two 2D "blobs"
in a 2D grid. One blob will be positive, and the other negative.


## <module>#assign:xmin, xmax, ymin, ymax {lead}
Generate the space in which the blobs will live

## means_high {lead}
Generate the blobs. The range of the values is roughly -.0002 to .0002

## greys {lead}
We'll also create a grey background into which the pixels will fade

## vmax {lead}
First we'll plot these blobs using ``imshow`` without transparency.

## alphas {lead~1}
\##############################################################################
Blending in transparency
========================

The simplest way to include transparency when plotting data with
`matplotlib.pyplot.imshow` is to pass an array matching the shape of
the data to the ``alpha`` argument. For example, we'll create a gradient
moving from left to right below.

## alphas {lead~2}
Create an alpha channel of linearly increasing values moving to the right.

## <module>#assign:fig, ax~2 {lead}
Create the figure and image
Note that the absolute values may be slightly different

## <module>#assign:alphas~2 {lead~1}
\##############################################################################
Using transparency to highlight values with high amplitude
==========================================================

Finally, we'll recreate the same plot, but this time we'll use transparency
to highlight the extreme values in the data. This is often used to highlight
data points with smaller p-values. We'll also add in contour lines to
highlight the image values.

## <module>#assign:alphas~2 {lead~2}
Create an alpha channel based on weight values
Any value whose absolute value is > .0001 will have zero transparency

## <module>#assign:alphas~3/arg:alphas {trail}
alpha value clipped at the bottom at .4

## <module>#assign:fig, ax~3 {lead}
Create the figure and image
Note that the absolute values may be slightly different

## <module>#call:ax.contour~1 {lead}
Add contour lines to further highlight different levels.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.colors.Normalize`
   - `matplotlib.axes.Axes.set_axis_off`
