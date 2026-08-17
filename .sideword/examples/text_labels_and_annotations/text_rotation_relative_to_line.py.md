---
style: plain
---

## <module> {doc}

==============================
Text Rotation Relative To Line
==============================

Text objects in matplotlib are normally rotated with respect to the
screen coordinate system (i.e., 45 degrees rotation plots text along a
line that is in between horizontal and vertical no matter how the axes
are changed).  However, at times one wants to rotate text with respect
to something on the plot.  In this case, the correct angle won't be
the angle of that object in the plot coordinate system, but the angle
that that object APPEARS in the screen coordinate system.  This angle
can be determined automatically by setting the parameter
*transform_rotates_text*, as shown in the example below.


## h {lead}
Plot diagonal line (45 degrees)

## <module>#call:ax.set_xlim {lead}
set limits so that it no longer looks on screen to be 45 degrees

## l1 {lead}
Locations to plot text

## angle {lead}
Rotate angle

## th1 {lead}
Plot text
