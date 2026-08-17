---
style: plain
---

## <module> {doc}

======================
transforms.offset_copy
======================

This illustrates the use of `.transforms.offset_copy` to
make a transform that positions a drawing element such as
a text string at a specified offset in screen coordinates
(dots or inches) relative to a location given in any
coordinates.

Every Artist (Text, Line2D, etc.) has a transform that can be
set when the Artist is created, such as by the corresponding
pyplot function.  By default, this is usually the Axes.transData
transform, going from data units to screen pixels.  We can
use the `.offset_copy` function to make a modified copy of
this transform, where the modification consists of an
offset.


## trans_offset {lead}
If we want the same offset for each text instance,
we only need to make one transform.  To get the
transform argument to offset_copy, we need to make the axes
first; the subplot function above is one way to do this.

## <module>#assign:ax~2 {lead}
offset_copy works for polar plots also.
