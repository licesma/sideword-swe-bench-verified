---
style: plain
---

## <module> {doc}

=====================
Interactive functions
=====================

This provides examples of uses of interactive functions, such as ginput,
waitforbuttonpress and manual clabel placement.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## <module>#call:plt.figure {lead}
\#################################################
Define a triangle by clicking three points

## <module>#while:True~1/while:len(pts) < 3/if:len(pts) < 3/call:time.sleep/arg:1 {trail}
Wait a second

## <module>#while:True~1/for:p in ph {lead}
Get rid of fill

## f {lead~1}
\#################################################
Now contour according to distance from triangle
corners - just an example

## f {lead~2}
Define a nice function of distance from individual pts

## <module>#call:tellme~3 {lead}
\#################################################
Now do a zoom
