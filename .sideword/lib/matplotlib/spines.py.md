---
style: numpy
---

## Spine {doc}
an axis spine -- the line noting the data area boundaries

    Spines are the lines connecting the axis tick marks and noting the
    boundaries of the data area. They can be placed at arbitrary
    positions. See function:`~matplotlib.spines.Spine.set_position`
    for more information.

    The default position is ``('outward',0)``.

    Spines are subclasses of class:`~matplotlib.patches.Patch`, and
    inherit much of their behavior.

    Spines draw a line, a circle, or an arc depending if
    function:`~matplotlib.spines.Spine.set_patch_line`,
    function:`~matplotlib.spines.Spine.set_patch_circle`, or
    function:`~matplotlib.spines.Spine.set_patch_arc` has been called.
    Line-like is the default.

    

## Spine.__init__ {doc}

        - *axes* : the Axes instance containing the spine
        - *spine_type* : a string specifying the spine type
        - *path* : the path instance used to draw the spine

        Valid kwargs are:
        %(Patch)s
        

## Spine.__init__#call:self.set_transform/arg:self.axes.transData {trail}
default transform

## Spine._bounds {trail}
default bounds

## Spine._position {lead}
Defer initial position determination. (Not much support for
non-rectangular axes is currently implemented, and this lets
them pass through the spines machinery without errors.)

## Spine._patch_type {lead}
To support drawing both linear and circular spines, this
class implements Patch behavior three ways. If
self._patch_type == 'line', behave like a mpatches.PathPatch
instance. If self._patch_type == 'circle', behave like a
mpatches.Ellipse instance. If self._patch_type == 'arc', behave like
a mpatches.Arc instance.

## Spine._patch_transform {lead}
Behavior copied from mpatches.Ellipse:
Note: This cannot be calculated until this is added to an Axes

## Spine.set_smart_bounds {doc}
Set the spine and associated axis to have smart bounds.

## Spine.set_smart_bounds#if:self.spine_type in ('left', 'right') {lead}
also set the axis if possible

## Spine.get_smart_bounds {doc}
Return whether the spine has smart bounds.

## Spine.set_patch_arc {doc}
Set the spine to be arc-like.

## Spine.set_patch_arc#call:self.set_transform {lead}
arc drawn on axes transform

## Spine.set_patch_circle {doc}
Set the spine to be circular.

## Spine.set_patch_circle#call:self.set_transform {lead}
circle drawn on axes transform

## Spine.set_patch_line {doc}
Set the spine to be linear.

## Spine._recompute_transform {lead}
Behavior copied from mpatches.Ellipse:

## Spine._recompute_transform {doc}
NOTE: This cannot be called until after this has been added
                 to an Axes, otherwise unit conversion will fail. This
                 makes it very important to call the accessor method and
                 not directly access the transformation member variable.
        

## Spine.get_window_extent {doc}

        Return the window extent of the spines in display space, including
        padding for ticks (but not their labels)

        See Also
        --------
        matplotlib.axes.Axes.get_tightbbox
        matplotlib.axes.Axes.get_window_extent

        

## Spine.get_window_extent#call:self._adjust_location {lead}
make sure the location is updated so that transforms etc are
correct:

## Spine.get_window_extent#if:len(self.axis.minorTicks) > 1/call:tickstocheck.append {lead}
only pad for minor ticks if there are more than one
of them.  There is always one...

## Spine._ensure_position_is_set#if:self._position is None/assign:self._position {lead}
default position

## Spine._ensure_position_is_set#if:self._position is None/assign:self._position/item:'outward' {trail}
in points

## Spine.register_axis {doc}
Register an axis.

        An axis should be registered with its corresponding spine from
        the Axes instance. This allows the spine to clear any axis
        properties when needed.
        

## Spine.cla {doc}
Clear the current spine.

## Spine.cla#assign:self._position {trail}
clear position

## Spine.is_frame_like {doc}
Return True if directly on axes frame.

        This is useful for determining if a spine is the edge of an
        old style MPL plot. If so, this function will return True.
        

## Spine._adjust_location {doc}
Automatically set spine bounds to the view interval.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/assign:viewlim_low, viewlim_high {lead~1}
attempt to set bounds in sophisticated way

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/assign:viewlim_low, viewlim_high {lead~2}
handle inverted limits

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/assign:ticks {lead}
handle inverted limits

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_low < viewlim_low/assign:low {lead}
Data extends past view. Clip line to view.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_low < viewlim_low/else/assign:cond {lead}
Data ends before view ends.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_low < viewlim_low/else/if:len(tickvals)/assign:low {lead}
A tick is less than or equal to lowest data point.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_low < viewlim_low/else/if:len(tickvals)/else/assign:low {lead}
No tick is available

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_high > viewlim_high/assign:high {lead}
Data extends past view. Clip line to view.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_high > viewlim_high/else/assign:cond {lead}
Data ends before view ends.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_high > viewlim_high/else/if:len(tickvals)/assign:high {lead}
A tick is greater than or equal to highest data
point.

## Spine._adjust_location#if:self._bounds is None/if:self._smart_bounds/if:datalim_high > viewlim_high/else/if:len(tickvals)/else/assign:high {lead}
No tick is available

## Spine._calc_offset_transform {doc}
Calculate the offset transform performed by the spine.

## Spine._spine_transform {lead}
short circuit commonest case

## Spine._calc_offset_transform#if:position_type == 'outward'/if:amount == 0/elif:self.spine_type in ['left', 'right', 'top', 'bottom']/assign:offset_x {lead}
calculate x and y offset in dots

## Spine._calc_offset_transform#if:position_type == 'outward'/elif:position_type == 'axes'/if:self.spine_type in ('left', 'right')/assign:self._spine_transform/item:mtransforms.Affine2D.from_values( 0, 0, 0, 1, amount, 0)/arg:1 {lead}
keep y unchanged, fix x at
amount

## Spine._calc_offset_transform#if:position_type == 'outward'/elif:position_type == 'axes'/if:self.spine_type in ('left', 'right')/elif:self.spine_type in ('bottom', 'top')/assign:self._spine_transform/item:mtransforms.Affine2D.from_values( 1, 0, 0, 0, 0, amount)/arg:1 {lead}
keep x unchanged, fix y at
amount

## Spine._calc_offset_transform#if:position_type == 'outward'/elif:position_type == 'data'/if:self.spine_type in ('right', 'top')/assign:amount {lead}
The right and top spines have a default position of 1 in
axes coordinates.  When specifying the position in data
coordinates, we need to calculate the position relative to 0.

## Spine.set_position {doc}
Set the position of the spine.

        Spine position is specified by a 2 tuple of (position type,
        amount). The position types are:

        * 'outward' : place the spine out from the data area by the
          specified number of points. (Negative values specify placing the
          spine inward.)

        * 'axes' : place the spine at the specified Axes coordinate (from
          0.0-1.0).

        * 'data' : place the spine at the specified data coordinate.

        Additionally, shorthand notations define a special positions:

        * 'center' -> ('axes',0.5)
        * 'zero' -> ('data', 0.0)

        

## Spine.set_position#if:position in ('center', 'zero')/pass {lead}
special positions

## Spine.get_position {doc}
Return the spine position.

## Spine.get_spine_transform {doc}
Return the spine transform.

## Spine.get_spine_transform#if:what == 'data'/assign:data_xform {lead}
special case data based spine locations

## Spine.set_bounds {doc}
Set the bounds of the spine.

## Spine.get_bounds {doc}
Get the bounds of the spine.

## Spine.linear_spine {doc}

        (staticmethod) Returns a linear :class:`Spine`.
        

## Spine.linear_spine#if:spine_type == 'left' {lead}
all values of 0.999 get replaced upon call to set_bounds()

## Spine.arc_spine {doc}

        (classmethod) Returns an arc :class:`Spine`.
        

## Spine.circular_spine {doc}

        (staticmethod) Returns a circular :class:`Spine`.
        

## Spine.set_color {doc}

        Set the edgecolor.

        Parameters
        ----------
        c : color

        Notes
        -----
        This method does not modify the facecolor (which defaults to "none"),
        unlike the `Patch.set_color` method defined in the parent class.  Use
        `Patch.set_facecolor` to set the facecolor.
        
