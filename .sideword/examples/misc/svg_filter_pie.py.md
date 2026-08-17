---
style: plain
---

## <module> {doc}

==============
SVG filter pie
==============

Demonstrate SVG filtering effects which might be used with Matplotlib.
The pie chart drawing code is borrowed from pie_demo.py

Note that the filtering effects are only effective if your SVG renderer
support it.


## fig {lead}
make a square figure and axes

## pies {lead}
We want to draw the shadow for each pie, but we will not use "shadow"
option as it doesn't save the references to the shadow patches.

## <module>#for:w in pies[0]~1/call:w.set_gid {lead}
set the id with the label.

## <module>#for:w in pies[0]~1/call:w.set_edgecolor {lead}
we don't want to draw the edge of the pie

## s {lead}
create shadow patch

## f {lead}
save

## filter_def {lead~1}
Filter definition for shadow using a gaussian blur and lighting effect.
The lighting filter is copied from http://www.w3.org/TR/SVG/filters.html

## filter_def {lead~2}
I tested it with Inkscape and Firefox3. "Gaussian blur" is supported
in both, but the lighting effect only in Inkscape. Also note
that, Inkscape's exporting also may not support it.

## <module>#call:tree.insert {lead}
insert the filter definition in the svg dom tree.
