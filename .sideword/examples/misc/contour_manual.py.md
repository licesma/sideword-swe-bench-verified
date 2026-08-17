---
style: plain
---

## <module> {doc}

==============
Manual Contour
==============

Example of displaying your own contour lines and polygons using ContourSet.


## lines0 {lead}
\##############################################################################
Contour lines for each level are a list/tuple of polygons.

## lines2#item:[[3, 0], [3, 2]]/item:[3, 0]/item:3 {trail}
Note two lines.

## filled01 {lead}
\##############################################################################
Filled contours between two levels are also a list/tuple of polygons.
Points can be ordered clockwise or anticlockwise.

## filled12#item:[[2, 0], [3, 0], [3, 2], [1, 3], [1, 2]]/item:[2, 0]/item:2 {trail}
Note two polygons.

## <module>#assign:fig, ax~1 {lead}
\##############################################################################

## cs {lead}
Filled contours using filled=True.

## lines {lead}
Contour lines (non-filled).

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
Multiple filled contour lines can be specified in a single list of polygon
vertices along with a list of vertex kinds (code types) as described in the
Path class.  This is particularly useful for polygons with holes.
Here a code type of 1 is a MOVETO, and 2 is a LINETO.
