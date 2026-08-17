---
style: plain
---

## <module> {doc}

===============
SVG Filter Line
===============

Demonstrate SVG filtering effects which might be used with mpl.

Note that the filtering effects are only effective if your svg renderer
support it.


## <module>#assign:l1, {lead}
draw lines

## xx {lead}
draw shadows with same lines with slight offset and gray colors.

## <module>#for:l in [l1, l2]~1/call:shadow.set_color {lead}
adjust color

## <module>#for:l in [l1, l2]~1/call:shadow.set_zorder {lead}
adjust zorder of the shadow lines so that it is drawn below the
original lines

## ot {lead}
offset transform

## <module>#for:l in [l1, l2]~1/call:shadow.set_gid {lead}
set the id for a later use

## <module>#import:io {lead}
save the figure as a bytes string in the svg format.

## filter_def {lead}
filter definition for a gaussian blur

## <module>#assign:tree, xmlid {lead}
read in the saved svg

## <module>#call:tree.insert {lead}
insert the filter definition in the svg dom tree.

## shadow {lead}
pick up the svg element with given id

## <module>#for:l in [l1, l2]~2/call:shadow.set {lead}
apply shadow filter
