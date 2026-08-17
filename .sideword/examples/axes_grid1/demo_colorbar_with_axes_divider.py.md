---
style: plain
---

## <module> {doc}

============================
Colorbar with `.AxesDivider`
============================

The `.axes_divider.make_axes_locatable` function takes an existing axes, adds
it to a new `.AxesDivider` and returns the `.AxesDivider`.  The `.append_axes`
method of the `.AxesDivider` can then be used to create a new axes on a given
side ("top", "right", "bottom", or "left") of the original axes. This example
uses `.append_axes` to add colorbars next to axes.


## cax1 {lead}
Add an Axes to the right of the main Axes.

## cax2 {lead}
Add an Axes above the main Axes.

## <module>#call:cax2.xaxis.set_ticks_position {lead}
Change tick position to top (with the default tick position "bottom", ticks
overlap the image).
