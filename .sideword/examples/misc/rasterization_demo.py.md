---
style: plain
---

## <module> {doc}

=================================
Rasterization for vector graphics
=================================

Rasterization converts vector graphics into a raster image (pixels). It can
speed up rendering and produce smaller files for large data sets, but comes
at the cost of a fixed resolution.

Whether rasterization should be used can be specified per artist.  This can be
useful to reduce the file size of large artists, while maintaining the
advantages of vector graphics for other artists such as the axes
and text.  For instance a complicated `~.Axes.pcolormesh` or
`~.Axes.contourf` can be made significantly simpler by rasterizing.
Setting rasterization only affects vector backends such as PDF, SVG, or PS.

Rasterization is disabled by default. There are two ways to enable it, which
can also be combined:

- Set `~.Artist.set_rasterized` on individual artists, or use the keyword
  argument *rasterized* when creating the artist.
- Set `.Axes.set_rasterization_zorder` to rasterize all artists with a zorder
  less than the given value.

The storage size and the resolution of the rasterized artist is determined by
its physical size and the value of the ``dpi`` parameter passed to
`~.Figure.savefig`.

.. note::

    The image of this example shown in the HTML documentation is not a vector
    graphic. Therefore, it cannot illustrate the rasterization effect. Please
    run this example locally and check the generated graphics files.



## d#arg:100 {trail}
the values to be color-mapped

## xx {trail}
rotate x by -theta

## yy {trail}
rotate y by -theta

## <module>#call:ax1.set_aspect {lead}
pcolormesh without rasterization

## <module>#call:ax2.set_aspect {lead}
pcolormesh with rasterization; enabled by keyword argument

## <module>#call:ax3.set_aspect {lead}
pcolormesh with an overlaid text without rasterization

## <module>#call:ax4.set_aspect {lead}
pcolormesh with an overlaid text without rasterization; enabled by zorder.
Setting the rasterization zorder threshold to 0 and a negative zorder on the
pcolormesh rasterizes it. All artists have a non-negative zorder by default,
so they (e.g. the text here) are not affected.

## <module>#call:plt.savefig~1 {lead}
Save files in pdf and eps format

## <module>#if:not plt.rcParams["text.usetex"]/call:plt.savefig/arg:"test_rasterization.svg" {post}
svg backend currently ignores the dpi

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.artist.Artist.set_rasterized`
   - `matplotlib.axes.Axes.set_rasterization_zorder`
   - `matplotlib.axes.Axes.pcolormesh` / `matplotlib.pyplot.pcolormesh`
