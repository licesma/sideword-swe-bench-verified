---
style: numpy
---

## <module> {doc}

.. redirect-from:: /tutorials/provisional/mosaic



========================================================
Complex and semantic figure composition (subplot_mosaic)
========================================================

Laying out Axes in a Figure in a non-uniform grid can be both tedious
and verbose.  For dense, even grids we have `.Figure.subplots` but for
more complex layouts, such as Axes that span multiple columns / rows
of the layout or leave some areas of the Figure blank, you can use
`.gridspec.GridSpec` (see :doc:`/tutorials/intermediate/arranging_axes`) or
manually place your axes.  `.Figure.subplot_mosaic` aims to provide an
interface to visually lay out your axes (as either ASCII art or nested
lists) to streamline this process.

This interface naturally supports naming your axes.
`.Figure.subplot_mosaic` returns a dictionary keyed on the
labels used to lay out the Figure.  By returning data structures with
names, it is easier to write plotting code that is independent of the
Figure layout.


This is inspired by a `proposed MEP
<https://github.com/matplotlib/matplotlib/pull/4384>`__ and the
`patchwork <https://github.com/thomasp85/patchwork>`__ library for R.
While we do not implement the operator overloading style, we do
provide a Pythonic API for specifying (nested) Axes layouts.



## identify_axes {lead}
Helper function used for visualization in the following examples

## identify_axes {doc}

    Helper to identify the Axes in the examples below.

    Draws the label in a large font in the center of the Axes.

    Parameters
    ----------
    ax_dict : dict[str, Axes]
        Mapping between the title / label and the Axes.
    fontsize : int, optional
        How big the label should be.
    

## <module>#call:np.random.seed {lead}
\##############################################################################
If we want a 2x2 grid we can use `.Figure.subplots` which returns a 2D array
of `.axes.Axes` which we can index into to do our plotting.

## <module>#assign:fig~2 {lead}
\##############################################################################
Using `.Figure.subplot_mosaic` we can produce the same mosaic but give the
axes semantic names

## <module>#call:print {lead}
\##############################################################################
A key difference between `.Figure.subplots` and
`.Figure.subplot_mosaic` is the return value. While the former
returns an array for index access, the latter returns a dictionary
mapping the labels to the `.axes.Axes` instances created

## mosaic {lead}
\##############################################################################
String short-hand
=================

By restricting our axes labels to single characters we can
"draw" the Axes we want as "ASCII art".  The following

## <module>#assign:fig~3 {lead}
\##############################################################################
will give us 4 Axes laid out in a 2x2 grid and generates the same
figure mosaic as above (but now labeled with ``{"A", "B", "C",
"D"}`` rather than ``{"bar", "plot", "hist", "image"}``).

## <module>#assign:mosaic~2 {lead}
\##############################################################################
Alternatively, you can use the more compact string notation

## <module>#assign:fig~4 {lead}
\##############################################################################
will give you the same composition, where the ``";"`` is used
as the row separator instead of newline.

## axd {lead~1}
\##############################################################################
Axes spanning multiple rows/columns
===================================

Something we can do with `.Figure.subplot_mosaic`, that we cannot
do with `.Figure.subplots`, is to specify that an Axes should span
several rows or columns.

## axd {lead~2}
\##############################################################################
If we want to re-arrange our four Axes to have ``"C"`` be a horizontal
span on the bottom and ``"D"`` be a vertical span on the right we would do

## <module>#assign:axd~2 {lead}
\##############################################################################
If we do not want to fill in all the spaces in the Figure with Axes,
we can specify some spaces in the grid to be blank

## <module>#assign:axd~3 {lead}
\##############################################################################
If we prefer to use another character (rather than a period ``"."``)
to mark the empty space, we can use *empty_sentinel* to specify the
character to use.

## <module>#assign:axd~4 {lead}
\##############################################################################

Internally there is no meaning attached to the letters we use, any
Unicode code point is valid!

## <module>#assign:axd~5 {lead}
\##############################################################################
It is not recommended to use white space as either a label or an
empty sentinel with the string shorthand because it may be stripped
while processing the input.

Controlling mosaic creation
===========================

This feature is built on top of `.gridspec` and you can pass the
keyword arguments through to the underlying `.gridspec.GridSpec`
(the same as `.Figure.subplots`).

In this case we want to use the input to specify the arrangement,
but set the relative widths of the rows / columns.  For convenience,
`.gridspec.GridSpec`'s *height_ratios* and *width_ratios* are exposed in the
`.Figure.subplot_mosaic` calling sequence.

## <module>#assign:axd~5/arg:height_ratios {lead}
set the height ratios between the rows

## <module>#assign:axd~5/arg:width_ratios {lead}
set the width ratios between the columns

## <module>#assign:mosaic~3 {lead}
\##############################################################################
Other `.gridspec.GridSpec` keywords can be passed via *gridspec_kw*.  For
example, use the {*left*, *right*, *bottom*, *top*} keyword arguments to
position the overall mosaic to put multiple versions of the same
mosaic in a figure.

## <module>#assign:mosaic~4 {lead}
\##############################################################################
Alternatively, you can use the sub-Figure functionality:

## <module>#assign:axd~10 {lead}
\##############################################################################
Controlling subplot creation
============================

We can also pass through arguments used to create the subplots
(again, the same as `.Figure.subplots`) which will apply to all
of the Axes created.

## <module>#assign:fig, axd~1 {lead}
\##############################################################################
Per-Axes subplot keyword arguments
----------------------------------

If you need to control the parameters passed to each subplot individually use
*per_subplot_kw* to pass a mapping between the Axes identifiers (or
tuples of Axes identifiers) to dictionaries of keywords to be passed.

.. versionadded:: 3.7


## <module>#assign:fig, axd~2 {lead}
\##############################################################################
If the layout is specified with the string short-hand, then we know the
Axes labels will be one character and can unambiguously interpret longer
strings in *per_subplot_kw* to specify a set of Axes to apply the
keywords to:

## <module>#assign:axd~11 {lead}
\##############################################################################
If *subplot_kw* and *per_subplot_kw* are used together, then they are
merged with *per_subplot_kw* taking priority:

## <module>#assign:axd~12 {lead}
\##############################################################################
Nested list input
=================

Everything we can do with the string shorthand we can also do when
passing in a list (internally we convert the string shorthand to a nested
list), for example using spans, blanks, and *gridspec_kw*:

## inner {lead}
\##############################################################################
In addition, using the list input we can specify nested mosaics.  Any element
of the inner list can be another set of nested lists:

## <module>#assign:mosaic~5 {lead}
\##############################################################################
We can also pass in a 2D NumPy array to do things like
