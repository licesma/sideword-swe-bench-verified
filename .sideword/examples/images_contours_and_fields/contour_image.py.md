---
style: plain
---

## <module> {doc}

=============
Contour Image
=============

Test combinations of contouring, filled contouring, and image plotting.
For contour labelling, see also the :doc:`contour demo example
</gallery/images_contours_and_fields/contour_demo>`.

The emphasis in this demo is on showing how to make contours register
correctly on images, and on how to get both of them oriented as desired.
In particular, note the usage of the :doc:`"origin" and "extent"
</tutorials/intermediate/imshow_extent>` keyword arguments to imshow and
contour.


## delta {lead}
Default delta is large because that makes it fast, and it illustrates
the correct registration between image and contours.

## levels {lead}
Boost the upper limit to avoid truncation errors.

## cset1 {post}
It is not necessary, but for the colormap, we need only the
number of levels minus 1.  To avoid discretization error, use
either this number or a large number such as the default (256).

## cset2 {lead}
If we want lines as well as filled regions, we need to call
contour separately; don't try to change the edgecolor or edgewidth
of the polygons in the collections returned by contourf.
Use levels output from previous call to guarantee they are the same.

## <module>#for:c in cset2.collections {lead}
We don't really need dashed contour lines to indicate negative
regions, so let's turn them off.

## cset3 {lead}
It is easier here to make a separate call to contour than
to set up an array of colors and linewidths.
We are making a thick green line as a zero contour.
Specify the zero level as a tuple with only 0 in it.

## im {lead}
We will use the interpolation "nearest" here to show the actual
image pixels.
Note that the contour lines don't extend to the edge of the box.
This is intentional. The Z values are defined at the center of each
image pixel (each color block on the following subplot), so the
domain that is contoured does not extend beyond these pixel centers.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.contour` / `matplotlib.pyplot.contour`
   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colors.Normalize`
