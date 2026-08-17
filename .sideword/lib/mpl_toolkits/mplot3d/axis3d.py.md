---
style: plain
---

## <module> {lead}
axis3d.py, original mplot3d version by John Porter
Created: 23 Sep 2005
Parts rewritten by Reinier Heeres <reinier@heeres.eu>

## move_from_center {doc}
Return a coordinate that is moved by "deltas" away from the center.

## tick_update_position {doc}
Update tick line and label position and style.

## Axis {doc}
An Axis class for the 3D plots. 

## Axis._PLANES {lead}
These points from the unit cube make up the x, y and z-planes

## Axis._PLANES#item:(0, 3, 7, 4)/item:0 {trail}
yz planes

## Axis._PLANES#item:(0, 1, 5, 4)/item:0 {trail}
xz planes

## Axis._PLANES#item:(0, 1, 2, 3)/item:0 {trail}
xy planes

## Axis._AXINFO {lead}
Some properties for the axes

## Axis.adir {lead}
adir identifies which axes this is

## Axis._axinfo {lead}
This is a temporary member variable.
Do not depend on this existing in future releases!

## Axis.__init__#assign:self.d_interval {lead}
data and viewing intervals for this direction

## Axis.pane {lead}
Store dummy data in Polygon object

## Axis.init3d#assign:self.label._transform {lead}
Need to be able to place the label at the correct location

## Axis.set_pane_color {doc}
Set pane color to a RGBA tuple.

## Axis.set_rotate_label {doc}

        Whether to rotate the axis label: True, False or None.
        If set to None the label will be rotated if longer than 4 chars.
        

## Axis.draw#assign:minmax {lead}
Determine grid lines

## Axis.draw#assign:juggled {lead}
Draw main axis line

## Axis.draw#assign:xyz0 {lead}
Grid points where the planes meet

## Axis.draw#assign:peparray {lead}
Draw labels

## Axis.draw#assign:dx, dy {lead}
The transAxes transform is used because the Text object
rotates the text relative to the display coordinate system.
Therefore, if we want the labels to remain parallel to the
axis regardless of the aspect ratio, we need to convert the
edge points of the plane to display coordinates and calculate
an angle from that.
TODO: Maybe Text objects should handle this themselves?

## Axis.draw#assign:ax_scale {lead}
A rough estimate; points are ambiguous since 3D plots rotate

## Axis.draw#if:juggled[2] == 2 {lead~1}
Draw Offset text

## Axis.draw#if:juggled[2] == 2 {lead~2}
Which of the two edge points do we want to
use for locating the offset text?

## Axis.draw#call:self.offsetText.set_rotation_mode {lead}
Must set rotation mode to "anchor" so that
the alignment point is used as the "fulcrum" for rotation.

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex] {lead}
----------------------------------------------------------------------
Note: the following statement for determining the proper alignment of
the offset text. This was determined entirely by trial-and-error
and should not be in any way considered as "the way".  There are
still some edge cases where alignment is not quite right, but this
seems to be more of a geometry issue (in other words, I might be
using the wrong reference points).

(TT, FF, TF, FT) are the shorthand for the tuple of
  (centpt[info['tickdir']] <= peparray[info['tickdir'], outerindex],
   centpt[index] <= peparray[index, outerindex])

Three-letters (e.g., TFT, FTT) are short-hand for the array of bools
from the variable 'highs'.
---------------------------------------------------------------------

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/if:centpt[index] <= peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0 {lead}
if FT and if highs has an even number of Trues

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/if:centpt[index] <= peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0/if:highs.tolist() == [False, True, True] and index in (1, 2) {lead}
Usually, this means align right, except for the FTT case,
in which offset for axis 1 and 2 are aligned left.

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/if:centpt[index] <= peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0/else/assign:align {lead}
The FF case

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/else/if:centpt[index] > peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0 {lead}
if TF and if highs has an even number of Trues

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/else/if:centpt[index] > peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0/if:index == 2 {lead}
Usually mean align left, except if it is axis 2

## Axis.draw#if:centpt[info['tickdir']] > peparray[info['tickdir'], outerindex]/else/if:centpt[index] > peparray[index, outerindex] and len(highs.nonzero()[0]) % 2 == 0/else/assign:align {lead}
The TT case

## Axis.draw#if:len(xyz0) > 0 {lead}
Draw grid lines

## Axis.draw#if:len(xyz0) > 0/assign:xyz1 {lead}
Grid points at end of one plane

## Axis.draw#if:len(xyz0) > 0/assign:xyz2 {lead}
Grid points at end of the other plane

## Axis.draw#assign:tickdir {lead}
Draw ticks

## Axis.draw#for:tick in ticks~2/assign:pos~1 {lead}
Get tick line positions

## Axis.draw#for:tick in ticks~2/assign:default_offset {lead}
Get position of label

## Axis.draw#for:tick in ticks~2/assign:default_offset {trail}
A rough estimate

## Axis.get_tightbbox {lead}
TODO: Get this to work properly when mplot3d supports
      the transforms framework.

## Axis.get_tightbbox#return {lead}
Currently returns None so that Axis.get_tightbbox
doesn't return junk info.

## XAxis {lead}
Use classes to look at different data limits
