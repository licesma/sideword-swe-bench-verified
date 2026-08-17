---
style: plain
---

## <module> {doc}

===========================================
Blend transparency with color in 2-D images
===========================================

Blend transparency with color to highlight parts of data with imshow.

A common use for :func:`matplotlib.pyplot.imshow` is to plot a 2-D statistical
map. While ``imshow`` makes it easy to visualize a 2-D matrix as an image,
it doesn't easily let you add transparency to the output. For example, one can
plot a statistic (such as a t-statistic) and color the transparency of
each pixel according to its p-value. This example demonstrates how you can
achieve this effect using :class:`matplotlib.colors.Normalize`. Note that it is
not possible to directly pass alpha values to :func:`matplotlib.pyplot.imshow`.

First we will generate some data, in this case, we'll create two 2-D "blobs"
in a 2-D grid. One blob will be positive, and the other negative.


## <module>#assign:xmin, xmax, ymin, ymax {lead}
Generate the space in which the blobs will live

## means_high {lead}
Generate the blobs. The range of the values is roughly -.0002 to .0002

## greys {lead}
We'll also create a grey background into which the pixels will fade

## vmax {lead}
First we'll plot these blobs using only ``imshow``.

## alphas {lead~1}
\##############################################################################
Blending in transparency
========================

The simplest way to include transparency when plotting data with
:func:`matplotlib.pyplot.imshow` is to convert the 2-D data array to a
3-D image array of rgba values. This can be done with
:class:`matplotlib.colors.Normalize`. For example, we'll create a gradient
moving from left to right below.

## alphas {lead~2}
Create an alpha channel of linearly increasing values moving to the right.

## colors {lead}
Normalize the colors b/w 0 and 1, we'll then pass an MxNx4 array to imshow

## <module>#assign:colors[..., -1]~1 {lead}
Now set the alpha channel to the one we created above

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

## <module>#assign:colors~3 {lead}
Normalize the colors b/w 0 and 1, we'll then pass an MxNx4 array to imshow

## <module>#assign:colors[..., -1]~2 {lead}
Now set the alpha channel to the one we created above

## <module>#assign:fig, ax~3 {lead}
Create the figure and image
Note that the absolute values may be slightly different

## <module>#call:ax.contour~1 {lead}
Add contour lines to further highlight different levels.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
