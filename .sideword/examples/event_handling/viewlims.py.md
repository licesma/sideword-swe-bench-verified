---
style: plain
---

## <module> {doc}

========
Viewlims
========

Creates two identical panels.  Zooming in on the right panel will show
a rectangle in the first panel, denoting the zoomed region.


## UpdatingRect {lead}
We just subclass Rectangle so that it can be called with an Axes
instance, causing the rectangle to update its shape to match the
bounds of the Axes

## MandelbrotDisplay {lead}
A class that will regenerate a fractal set as we zoom in, so that you
can actually see the increasing detail.  A box in the left panel will show
the area to which we are zoomed.

## MandelbrotDisplay.ax_update#call:ax.set_autoscale_on/arg:False {trail}
Otherwise, infinite loop

## MandelbrotDisplay.ax_update#assign:dims {lead}
Get the number of points from the number of pixels in the window

## MandelbrotDisplay.ax_update#assign:xstart, ystart, xdelta, ydelta {lead}
Get the range for the new area

## MandelbrotDisplay.ax_update#assign:im {lead}
Update the image object with our new data and extent

## <module>#call:ax2.callbacks.connect~1 {lead}
Connect for changing the view limits
