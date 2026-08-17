---
style: plain
---

## <module> {doc}

Colormap Normalization
======================

Objects that use colormaps by default linearly map the colors in the
colormap from data values *vmin* to *vmax*.  For example::

    pcm = ax.pcolormesh(x, y, Z, vmin=-1., vmax=1., cmap='RdBu_r')

will map the data in *Z* linearly from -1 to +1, so *Z=0* will
give a color at the center of the colormap *RdBu_r* (white in this
case).

Matplotlib does this mapping in two steps, with a normalization from
the input data to [0, 1] occurring first, and then mapping onto the
indices in the colormap.  Normalizations are classes defined in the
:func:`matplotlib.colors` module.  The default, linear normalization
is :func:`matplotlib.colors.Normalize`.

Artists that map data to color pass the arguments *vmin* and *vmax* to
construct a :func:`matplotlib.colors.Normalize` instance, then call it:

.. ipython::

   In [1]: import matplotlib as mpl

   In [2]: norm = mpl.colors.Normalize(vmin=-1, vmax=1)

   In [3]: norm(0)
   Out[3]: 0.5

However, there are sometimes cases where it is useful to map data to
colormaps in a non-linear fashion.

Logarithmic
-----------

One of the most common transformations is to plot data by taking its logarithm
(to the base-10).  This transformation is useful to display changes across
disparate scales.  Using `.colors.LogNorm` normalizes the data via
:math:`log_{10}`.  In the example below, there are two bumps, one much smaller
than the other. Using `.colors.LogNorm`, the shape and location of each bump
can clearly be seen:



## Z1 {lead}
A low hump with a spike coming out of the top right.  Needs to have
z/colour axis on a log scale so we see both hump and spike.  linear
scale only shows the spike.

## delta {lead}
\##############################################################################
Centered
--------

In many cases, data is symmetrical around a center, for example, positive and
negative anomalies around a center 0. In this case, we would like the center
to be mapped to 0.5 and the datapoint with the largest deviation from the
center to be mapped to 1.0, if its value is greater than the center, or 0.0
otherwise. The norm `.colors.CenteredNorm` creates such a mapping
automatically. It is well suited to be combined with a divergent colormap
which uses different colors edges that meet in the center at an unsaturated
color.

If the center of symmetry is different from 0, it can be set with the
*vcenter* argument. For logarithmic scaling on both sides of the center, see
`.colors.SymLogNorm` below; to apply a different mapping above and below the
center, use `.colors.TwoSlopeNorm` below.

## cmap {lead}
select a divergent colormap

## <module>#assign:N~2 {lead}
\##############################################################################
Symmetric logarithmic
---------------------

Similarly, it sometimes happens that there is data that is positive
and negative, but we would still like a logarithmic scaling applied to
both.  In this case, the negative numbers are also scaled
logarithmically, and mapped to smaller numbers; e.g., if ``vmin=-vmax``,
then the negative numbers are mapped from 0 to 0.5 and the
positive from 0.5 to 1.

Since the logarithm of values close to zero tends toward infinity, a
small range around zero needs to be mapped linearly.  The parameter
*linthresh* allows the user to specify the size of this range
(-*linthresh*, *linthresh*).  The size of this range in the colormap is
set by *linscale*.  When *linscale* == 1.0 (the default), the space used
for the positive and negative halves of the linear range will be equal
to one decade in the logarithmic range.

## <module>#assign:N~3 {lead}
\##############################################################################
Power-law
---------

Sometimes it is useful to remap the colors onto a power-law
relationship (i.e. :math:`y=x^{\gamma}`, where :math:`\gamma` is the
power).  For this we use the `.colors.PowerNorm`.  It takes as an
argument *gamma* (*gamma* == 1.0 will just yield the default linear
normalization):

.. note::

   There should probably be a good reason for plotting the data using
   this type of transformation.  Technical viewers are used to linear
   and logarithmic axes and data transformations.  Power laws are less
   common, and viewers should explicitly be made aware that they have
   been used.

## <module>#assign:N~4 {lead}
\##############################################################################
Discrete bounds
---------------

Another normalization that comes with Matplotlib is `.colors.BoundaryNorm`.
In addition to *vmin* and *vmax*, this takes as arguments boundaries between
which data is to be mapped.  The colors are then linearly distributed between
these "bounds".  It can also take an *extend* argument to add upper and/or
lower out-of-bounds values to the range over which the colors are
distributed. For instance:

.. ipython::

  In [2]: import matplotlib.colors as colors

  In [3]: bounds = np.array([-0.25, -0.125, 0, 0.5, 1])

  In [4]: norm = colors.BoundaryNorm(boundaries=bounds, ncolors=4)

  In [5]: print(norm([-0.2, -0.15, -0.02, 0.3, 0.8, 0.99]))
  [0 0 1 2 3 3]

Note: Unlike the other norms, this norm returns values from 0 to *ncolors*-1.

## <module>#assign:pcm~7 {lead}
Default norm:

## bounds {lead}
Even bounds give a contour-like effect:

## <module>#assign:bounds~2 {lead}
Bounds may be unevenly spaced:

## <module>#assign:bounds~3 {lead}
With out-of-bounds colors:

## <module>#call:fig.colorbar~12 {lead}
The colorbar inherits the "extend" argument from BoundaryNorm.

## dem {lead}
\##############################################################################
TwoSlopeNorm: Different mapping on either side of a center
----------------------------------------------------------

Sometimes we want to have a different colormap on either side of a
conceptual center point, and we want those two colormaps to have
different linear scales.  An example is a topographic map where the land
and ocean have a center at zero, but land typically has a greater
elevation range than the water has depth range, and they are often
represented by a different colormap.

## colors_undersea {lead}
make a colormap that has land and ocean clearly delineated and of the
same length (256 + 256)

## divnorm {lead}
make the norm:  Note the center is offset so that the land has more
dynamic range:

## <module>#call:ax.set_aspect~1 {lead}
Simple geographic plot, set aspect ratio because distance between lines of
longitude depends on latitude.

## _forward {lead}
\##############################################################################
FuncNorm: Arbitrary function normalization
------------------------------------------

If the above norms do not provide the normalization you want, you can use
`~.colors.FuncNorm` to define your own.  Note that this example is the same
as `~.colors.PowerNorm` with a power of 0.5:

## MidpointNormalize {lead}
\##############################################################################
Custom normalization: Manually implement two linear ranges
----------------------------------------------------------

The `.TwoSlopeNorm` described above makes a useful example for
defining your own norm.  Note for the colorbar to work, you must
define an inverse for your norm:

## MidpointNormalize.__call__#assign:x, y {lead}
I'm ignoring masked values and all kinds of edge cases to make a
simple example...
Note also that we must extrapolate beyond vmin/vmax
