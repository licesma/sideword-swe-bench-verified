---
style: plain
---

## <module> {doc}

=====================
Interactive functions
=====================

This provides examples of uses of interactive functions, such as ginput,
waitforbuttonpress and manual clabel placement.

This script must be run interactively using a backend that has a
graphical user interface (for example, using GTK3Agg backend, but not
PS backend).



## <module>#call:plt.clf {lead}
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
