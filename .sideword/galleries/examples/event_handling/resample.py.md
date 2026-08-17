---
style: plain
---

## <module> {doc}

===============
Resampling Data
===============

Downsampling lowers the sample rate or sample size of a signal. In
this tutorial, the signal is downsampled when the plot is adjusted
through dragging and zooming.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## DataDisplayDownsampler {lead}
A class that will downsample the data and recompute when zoomed.

## DataDisplayDownsampler.downsample#assign:mask~1 {lead}
get the points in the view range

## DataDisplayDownsampler.downsample#assign:mask~2 {lead}
dilate the mask by one to catch the points just outside
of the view range to not truncate the line

## DataDisplayDownsampler.downsample#assign:ratio {lead}
sort out how many points to drop

## DataDisplayDownsampler.downsample#assign:xdata~1 {lead}
mask data

## DataDisplayDownsampler.downsample#assign:xdata~2 {lead}
downsample data

## DataDisplayDownsampler.update#assign:lims {lead}
Update the line

## xdata {lead}
Create a signal

## <module>#assign:d.line, {lead}
Hook up the line

## <module>#call:ax.set_autoscale_on/arg:False {trail}
Otherwise, infinite loop

## <module>#call:ax.callbacks.connect {lead}
Connect for changing the view limits
