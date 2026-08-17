---
style: plain
---

## <module> {doc}

===============================
Demo Colorbar with Axes Divider
===============================

The make_axes_locatable function (part of the axes_divider module) takes an
existing axes, creates a divider for it and returns an instance of the
AxesLocator class. The append_axes method of this AxesLocator can then be used
to create a new axes on a given side ("top", "right", "bottom", or "left") of
the original axes. This example uses Axes Divider to add colorbars next to
axes.


## cax1 {lead}
add an axes to the right of the main axes.

## cax2 {lead}
add an axes above the main axes.

## <module>#call:cax2.xaxis.set_ticks_position {lead}
change tick position to top. Tick position defaults to bottom and overlaps
the image.
