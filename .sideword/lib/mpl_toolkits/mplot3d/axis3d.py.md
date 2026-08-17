---
style: numpy
---

## <module> {lead}
axis3d.py, original mplot3d version by John Porter
Created: 23 Sep 2005
Parts rewritten by Reinier Heeres <reinier@heeres.eu>

## move_from_center {doc}

    For each coordinate where *axmask* is True, move *coord* away from
    *centers* by *deltas*.
    

## _move_from_center {doc}

    For each coordinate where *axmask* is True, move *coord* away from
    *centers* by *deltas*.
    

## tick_update_position {doc}
Update tick line and label position and style.

## _tick_update_position {doc}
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

## Axis._axinfo {lead}
This is a temporary member variable.
Do not depend on this existing in future releases!

## Axis.__init__#call:self._axinfo.update {lead}
Common parts

## Axis.__init__#if:mpl.rcParams['_internal.classic_mode']/call:self._axinfo['tick'].update/arg:{ 'linewidth': { True: mpl.rcParams['lines.linewidth'], False: mpl.rcParams['lines.linewidth'], } }/key:linewidth/key:True {trail}
major

## Axis.__init__#if:mpl.rcParams['_internal.classic_mode']/call:self._axinfo['tick'].update/arg:{ 'linewidth': { True: mpl.rcParams['lines.linewidth'], False: mpl.rcParams['lines.linewidth'], } }/key:linewidth/key:False {trail}
minor

## Axis.__init__#if:mpl.rcParams['_internal.classic_mode']/else/call:self._axinfo['tick'].update/arg:{ 'linewidth': { True: ( mpl.rcParams['xtick.major.width'] if name in 'xz' else mpl.rcParams['ytick.major.width']), False: ( mpl.rcParams['xtick.minor.width'] if name in 'xz' else mpl.rcParams['ytick.minor.width']), } }/key:linewidth/key:True {trail}
major

## Axis.__init__#if:mpl.rcParams['_internal.classic_mode']/else/call:self._axinfo['tick'].update/arg:{ 'linewidth': { True: ( mpl.rcParams['xtick.major.width'] if name in 'xz' else mpl.rcParams['ytick.major.width']), False: ( mpl.rcParams['xtick.minor.width'] if name in 'xz' else mpl.rcParams['ytick.minor.width']), } }/key:linewidth/key:False {trail}
minor

## Axis.__init__#if:"d_intervalx" in params {lead}
data and viewing intervals for this direction

## Axis.__init__#call:self._init3d {trail}
Inline after init3d deprecation elapses.

## Axis.pane {lead}
Store dummy data in Polygon object

## Axis._init3d#assign:self.label._transform {lead}
Need to be able to place the label at the correct location

## Axis.init3d {trail}
After deprecation elapses, inline _init3d to __init__.

## Axis.set_pane_pos {doc}
Set pane position.

## Axis.set_pane_color {doc}

        Set pane color.

        Parameters
        ----------
        color : color
            Color for axis pane.
        alpha : float, optional
            Alpha value for axis pane. If None, base it on *color*.
        

## Axis.set_rotate_label {doc}

        Whether to rotate the axis label: True, False or None.
        If set to None the label will be rotated if longer than 4 chars.
        

## Axis._get_coord_info#assign:centers {lead}
Get the mean value for each bound:

## Axis._get_coord_info#assign:deltas {lead}
Add a small offset between min/max point and the edge of the
plot:

## Axis._get_coord_info#assign:bounds {lead}
Project the bounds along the current position of the cube:

## Axis._get_coord_info#assign:means_z0 {lead}
Determine which one of the parallel planes are higher up:

## Axis._get_coord_info#assign:equals {lead}
Special handling for edge-on views

## Axis._get_coord_info#if:np.sum(equals) == 2/if:vertical == 2 {trail}
looking at XY plane

## Axis._get_coord_info#if:np.sum(equals) == 2/if:vertical == 2/elif:vertical == 1 {trail}
looking at XZ plane

## Axis._get_coord_info#if:np.sum(equals) == 2/if:vertical == 2/elif:vertical == 0 {trail}
looking at YZ plane

## Axis._get_axis_line_edge_points {doc}
Get the edge points for the black bolded axis line.

## Axis._get_axis_line_edge_points#assign:mb {lead}
When changing vertical axis some of the axes has to be
moved to the other plane so it looks the same as if the z-axis
was the vertical axis.

## Axis._get_tickdir {doc}

        Get the direction of the tick.

        Returns
        -------
        tickdir : int
            Index which indicates which coordinate the tick line will
            align with.
        

## Axis._get_tickdir#assign:tickdirs_base {lead}
TODO: Move somewhere else where it's triggered less:

## Axis._get_tickdir#assign:tickdir {lead}
tickdir = [[1, 2, 1], [2, 2, 0], [1, 0, 0]][i]

## Axis.draw_pane {doc}

        Draw pane.

        Parameters
        ----------
        renderer : `~matplotlib.backend_bases.RendererBase` subclass
        

## Axis.draw#assign:info {lead}
Get general axis information:

## Axis.draw#assign:edgep1, edgep2 {lead}
Create edge points for the black bolded axis line:

## Axis.draw#assign:pep~1 {lead}
Project the edge points along the current position and
create the line:

## Axis.draw#assign:dx, dy {lead}
Draw labels
The transAxes transform is used because the Text object
rotates the text relative to the display coordinate system.
Therefore, if we want the labels to remain parallel to the
axis regardless of the aspect ratio, we need to convert the
edge points of the plane to display coordinates and calculate
an angle from that.
TODO: Maybe Text objects should handle this themselves?

## Axis.draw#assign:reltoinches {lead}
A rough estimate; points are ambiguous since 3D plots rotate

## Axis.draw#if:juggled[2] == 2 {lead~1}
Draw Offset text

## Axis.draw#if:juggled[2] == 2 {lead~2}
Which of the two edge points do we want to
use for locating the offset text?

## Axis.draw#call:self.offsetText.set_rotation_mode {lead}
Must set rotation mode to "anchor" so that
the alignment point is used as the "fulcrum" for rotation.

## Axis.draw#assign:centpt {lead}
----------------------------------------------------------------------
Note: the following statement for determining the proper alignment of
the offset text. This was determined entirely by trial-and-error
and should not be in any way considered as "the way".  There are
still some edge cases where alignment is not quite right, but this
seems to be more of a geometry issue (in other words, I might be
using the wrong reference points).

(TT, FF, TF, FT) are the shorthand for the tuple of
  (centpt[info['tickdir']] <= pep[info['tickdir'], outerindex],
   centpt[index] <= pep[index, outerindex])

Three-letters (e.g., TFT, FTT) are short-hand for the array of bools
from the variable 'highs'.
---------------------------------------------------------------------

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/if:centpt[index] <= pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0 {lead}
if FT and if highs has an even number of Trues

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/if:centpt[index] <= pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0/if:highs.tolist() == [False, True, True] and index in (1, 2) {lead}
Usually, this means align right, except for the FTT case,
in which offset for axis 1 and 2 are aligned left.

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/if:centpt[index] <= pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0/else/assign:align {lead}
The FF case

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/else/if:centpt[index] > pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0 {lead}
if TF and if highs has an even number of Trues

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/else/if:centpt[index] > pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0/assign:align {lead}
Usually mean align left, except if it is axis 2

## Axis.draw#if:centpt[info['tickdir']] > pep[info['tickdir'], outerindex]/else/if:centpt[index] > pep[index, outerindex] and np.count_nonzero(highs) % 2 == 0/else/assign:align {lead}
The TT case

## Axis.draw#if:self.axes._draw_grid and len(ticks)/assign:xyz0 {lead}
Grid points where the planes meet

## Axis.draw#if:self.axes._draw_grid and len(ticks)/assign:lines {lead}
Grid lines go from the end of one plane through the plane
intersection (at xyz0) to the end of the other plane.  The first
point (0) differs along dimension index-2 and the last (2) along
dimension index-1.

## Axis.draw#assign:tickdir {lead}
Draw ticks:

## Axis.draw#assign:default_label_offset {trail}
A rough estimate

## Axis.draw#for:tick in ticks/assign:pos~1 {lead}
Get tick line positions

## Axis.draw#for:tick in ticks/assign:labeldeltas {lead}
Get position of label

## Axis.get_tightbbox {lead}
TODO: Get this to work (more) properly when mplot3d supports the
      transforms framework.

## Axis.get_tightbbox#if:not self.get_visible() {lead}
docstring inherited

## Axis.get_tightbbox#assign:major_locs {lead}
We have to directly access the internal data structures
(and hope they are up to date) because at draw time we
shift the ticks and their labels around in (x, y) space
based on the projection, the current view port, and their
position in 3D space.  If we extend the transforms framework
into 3D we would not need to do this different book keeping
than we do in the normal axis

## Axis.get_tightbbox#for:tick in ticks/try/except:AssertionError/pass {lead}
Transform.transform doesn't allow masked values but
some scales might make them, so we need this try/except.
