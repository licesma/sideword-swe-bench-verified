---
style: plain
---

## <module> {doc}

================
Annotating Plots
================

The following examples show how it is possible to annotate plots in Matplotlib.
This includes highlighting specific points of interest and using various
visual tools to call attention to this point. For a more complete and in-depth
description of the annotation and text tools in Matplotlib, see the
:doc:`tutorial on annotation </tutorials/text/annotations>`.


## <module>#assign:fig, ax~1 {lead~1}
\##############################################################################
Specifying text points and annotation points
--------------------------------------------

You must specify an annotation point ``xy=(x, y)`` to annotate this point.
Additionally, you may specify a text point ``xytext=(x, y)`` for the location
of the text for this annotation.  Optionally, you can specify the coordinate
system of *xy* and *xytext* with one of the following strings for *xycoords*
and *textcoords* (default is 'data')::

 'figure points'   : points from the lower left corner of the figure
 'figure pixels'   : pixels from the lower left corner of the figure
 'figure fraction' : (0, 0) is lower left of figure and (1, 1) is upper right
 'axes points'     : points from lower left corner of axes
 'axes pixels'     : pixels from lower left corner of axes
 'axes fraction'   : (0, 0) is lower left of axes and (1, 1) is upper right
 'offset points'   : Specify an offset (in points) from the xy value
 'offset pixels'   : Specify an offset (in pixels) from the xy value
 'data'            : use the axes data coordinate system

Note: for physical coordinate systems (points or pixels) the origin is the
(bottom, left) of the figure or axes.

Optionally, you can specify arrow properties which draws and arrow
from the text to the annotated point by giving a dictionary of arrow
properties

Valid keys are::

  width : the width of the arrow in points
  frac  : the fraction of the arrow length occupied by the head
  headwidth : the width of the base of the arrow head in points
  shrink : move the tip and base some percent away from the
           annotated point and text
  any key for matplotlib.patches.polygon  (e.g., facecolor)

## <module>#assign:fig, ax~1 {lead~2}
Create our figure and data we'll use for plotting

## <module>#assign:line,~1 {lead}
Plot a line and add some simple annotations

## <module>#call:ax.annotate~4 {lead}
The following examples show off how these arrows are drawn.

## <module>#call:ax.annotate~6 {lead}
You may also use negative points or pixels to specify from (right, top).
E.g., (-10, 10) is 10 points to the left of the right side of the axes and 10
points above the bottom

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Using multiple coordinate systems and axis types
------------------------------------------------

You can specify the *xypoint* and the *xytext* in different positions and
coordinate systems, and optionally turn on a connecting line and mark the
point with a marker.  Annotations work on polar axes too.

In the example below, the *xy* point is in native coordinates (*xycoords*
defaults to 'data').  For a polar axes, this is in (theta, radius) space.
The text in the example is placed in the fractional figure coordinate system.
Text keyword arguments like horizontal and vertical alignment are respected.

## <module>#call:ax.annotate~7/arg:xy/item:thistheta {trail}
theta, radius

## <module>#call:ax.annotate~7/arg:xytext/item:0.05~1 {trail}
fraction, fraction

## el {lead}
\############################################################################
You can also use polar notation on a cartesian axes.  Here the native
coordinate system ('data') is cartesian, so you need to specify the
xycoords and textcoords as 'polar' if you want to use (theta, radius).

## <module>#call:ax.annotate~8/arg:xy/item:np.pi/2. {trail}
theta, radius

## <module>#call:ax.annotate~8/arg:xytext/item:np.pi/3 {trail}
theta, radius

## <module>#call:ax.annotate~8/arg:clip_on {trail}
clip to the axes bounding box

## <module>#assign:fig, ax~4 {lead}
\##############################################################################
Customizing arrow and bubble styles
-----------------------------------

The arrow between *xytext* and the annotation point, as well as the bubble
that covers the annotation text, are highly customizable. Below are a few
parameter options as well as their resulting output.

## <module>#call:ax.annotate~18 {lead}
You can pass an empty string to get only annotation arrows rendered

## <module>#assign:fig, ax~5 {lead}
\############################################################################
We'll create another figure so that it doesn't get too cluttered

## <module>#call:ax.annotate~20/arg:arrowprops {lead}
bbox=dict(boxstyle="round", fc="0.8"),

## <module>#call:ax.annotate~21/arg:arrowprops {lead}
bbox=dict(boxstyle="round", fc="0.8"),

## <module>#call:ax.annotate~22/arg:arrowprops {lead}
bbox=dict(boxstyle="round", fc="0.8"),

## <module>#assign:fig, (ax1, ax2) {lead}
\##############################################################################
More examples of coordinate systems
-----------------------------------

Below we'll show a few more examples of coordinate systems and how the
location of annotations may be specified.

## <module>#call:ax1.annotate~1 {lead}
Here we'll demonstrate the extents of the coordinate system and how
we place annotating text.

## an1 {lead}
It is also possible to generate draggable annotations

## text {lead}
Finally we'll show off some more complex annotation and placement
