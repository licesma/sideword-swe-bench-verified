---
style: plain
---

## <module> {doc}

Autoscaling
===========

The limits on an axis can be set manually (e.g. ``ax.set_xlim(xmin, xmax)``)
or Matplotlib can set them automatically based on the data already on the axes.
There are a number of options to this autoscaling behaviour, discussed below.


## <module>#import:numpy {lead}
\##############################################################################
We will start with a simple line plot showing that autoscaling
extends the axis limits 5% beyond the data limits (-2π, 2π).

## <module>#call:ax.margins~1 {lead}
\##############################################################################
Margins
-------
The default margin around the data limits is 5%:

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
The margins can be made larger using `~matplotlib.axes.Axes.margins`:

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
In general, margins can be in the range (-0.5, ∞), where negative margins set
the axes limits to a subrange of the data range, i.e. they clip data.
Using a single number for margins affects both axes, a single margin can be
customized using keyword arguments ``x`` or ``y``, but positional and keyword
interface cannot be combined.

## <module>#assign:xx, yy {lead}
\##############################################################################
Sticky edges
------------
There are plot elements (`.Artist`\s) that are usually used without margins.
For example false-color images (e.g. created with `.Axes.imshow`) are not
considered in the margins calculation.


## <module>#assign:fig, ax~5 {lead}
\##############################################################################
This override of margins is determined by "sticky edges", a
property of `.Artist` class that can suppress adding margins to axis
limits. The effect of sticky edges can be disabled on an Axes by changing
`~matplotlib.axes.Axes.use_sticky_edges`.
Artists have a property `.Artist.sticky_edges`, and the values of
sticky edges can be changed by writing to ``Artist.sticky_edges.x`` or
``Artist.sticky_edges.y``.

The following example shows how overriding works and when it is needed.

## <module>#assign:fig, ax~6 {lead}
\##############################################################################
We can see that setting ``use_sticky_edges`` to *False* renders the image
with requested margins.

While sticky edges don't increase the axis limits through extra margins,
negative margins are still taken into account. This can be seen in
the reduced limits of the third image.

Controlling autoscale
---------------------

By default, the limits are
recalculated every time you add a new curve to the plot:

## <module>#assign:fig, ax~7 {lead}
\##############################################################################
However, there are cases when you don't want to automatically adjust the
viewport to new data.

One way to disable autoscaling is to manually set the
axis limit. Let's say that we want to see only a part of the data in
greater detail. Setting the ``xlim`` persists even if we add more curves to
the data. To recalculate the new limits  calling `.Axes.autoscale` will
toggle the functionality manually.

## <module>#call:print~1 {lead}
\##############################################################################
We can check that the first plot has autoscale disabled and that the second
plot has it enabled again by using `.Axes.get_autoscale_on()`:

## <module>#call:print~1/arg:ax[0].get_autoscale_on() {trail}
False means disabled

## <module>#call:print~2/arg:ax[1].get_autoscale_on() {trail}
True means enabled -> recalculated

## <module>#assign:fig, ax~8 {lead}
\##############################################################################
Arguments of the autoscale function give us precise control over the process
of autoscaling. A combination of arguments ``enable``, and ``axis`` sets the
autoscaling feature for the selected axis (or both). The argument ``tight``
sets the margin of the selected axis to zero. To preserve settings of either
``enable`` or ``tight`` you can set the opposite one to *None*, that way
it should not be modified. However, setting ``enable`` to *None* and tight
to *True* affects both axes regardless of the ``axis`` argument.

## <module>#assign:fig, ax~9 {lead}
\##############################################################################
Working with collections
------------------------

Autoscale works out of the box for all lines, patches, and images added to
the axes. One of the artists that it won't work with is a `.Collection`.
After adding a collection to the axes, one has to manually trigger the
`~matplotlib.axes.Axes.autoscale_view()` to recalculate
axes limits.

## collection#arg:[250, ]/item:250 {trail}
five point star, zero angle, size 250px

## collection#arg:offsets/arg:[x, y]/item:x {trail}
Set the positions

## collection#arg:offset_transform {trail}
Propagate transformations of the Axes
