---
style: numpy
---

## Spine {doc}

    An axis spine -- the line noting the data area boundaries.

    Spines are the lines connecting the axis tick marks and noting the
    boundaries of the data area. They can be placed at arbitrary
    positions. See `~.Spine.set_position` for more information.

    The default position is ``('outward', 0)``.

    Spines are subclasses of `.Patch`, and inherit much of their behavior.

    Spines draw a line, a circle, or an arc depending if
    `~.Spine.set_patch_line`, `~.Spine.set_patch_circle`, or
    `~.Spine.set_patch_arc` has been called. Line-like is the default.

    For examples see :ref:`spines_examples`.
    

## Spine.__init__ {doc}

        Parameters
        ----------
        axes : `~matplotlib.axes.Axes`
            The `~.axes.Axes` instance containing the spine.
        spine_type : str
            The spine type.
        path : `~matplotlib.path.Path`
            The `.Path` instance used to draw the spine.

        Other Parameters
        ----------------
        **kwargs
            Valid keyword arguments are:

            %(Patch:kwdoc)s
        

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

        Notes
        -----
        This cannot be called until after this has been added to an Axes,
        otherwise unit conversion will fail. This makes it very important to
        call the accessor method and not directly access the transformation
        member variable.
        

## Spine.get_window_extent {doc}

        Return the window extent of the spines in display space, including
        padding for ticks (but not their labels)

        See Also
        --------
        matplotlib.axes.Axes.get_tightbbox
        matplotlib.axes.Axes.get_window_extent
        

## Spine.get_window_extent#call:self._adjust_location {lead}
make sure the location is updated so that transforms etc are correct:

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
        

## Spine.clear {doc}
Clear the current spine.

## Spine.clear#assign:self._position {trail}
clear position

## Spine._adjust_location {doc}
Automatically set spine bounds to the view interval.

## Spine.set_position {doc}

        Set the position of the spine.

        Spine position is specified by a 2 tuple of (position type,
        amount). The position types are:

        * 'outward': place the spine out from the data area by the specified
          number of points. (Negative values place the spine inwards.)
        * 'axes': place the spine at the specified Axes coordinate (0 to 1).
        * 'data': place the spine at the specified data coordinate.

        Additionally, shorthand notations define a special positions:

        * 'center' -> ('axes', 0.5)
        * 'zero' -> ('data', 0.0)
        

## Spine.set_position#if:position in ('center', 'zero') {trail}
special positions

## Spine.get_position {doc}
Return the spine position.

## Spine.get_spine_transform {doc}
Return the spine transform.

## Spine.get_spine_transform#if:position_type == 'outward'/if:amount == 0 {trail}
short circuit commonest case

## Spine.get_spine_transform#if:position_type == 'outward'/if:amount == 0/else/assign:offset_dots {lead}
calculate x and y offset in dots

## Spine.get_spine_transform#if:position_type == 'outward'/elif:position_type == 'axes'/if:self.spine_type in ['left', 'right']/return {lead}
keep y unchanged, fix x at amount

## Spine.get_spine_transform#if:position_type == 'outward'/elif:position_type == 'axes'/if:self.spine_type in ['left', 'right']/elif:self.spine_type in ['bottom', 'top']/return {lead}
keep x unchanged, fix y at amount

## Spine.get_spine_transform#if:position_type == 'outward'/elif:position_type == 'data'/if:self.spine_type in ('right', 'top')/assign:amount {lead}
The right and top spines have a default position of 1 in
axes coordinates.  When specifying the position in data
coordinates, we need to calculate the position relative to 0.

## Spine.set_bounds {doc}

        Set the spine bounds.

        Parameters
        ----------
        low : float or None, optional
            The lower spine bound. Passing *None* leaves the limit unchanged.

            The bounds may also be passed as the tuple (*low*, *high*) as the
            first positional argument.

            .. ACCEPTS: (low: float, high: float)

        high : float or None, optional
            The higher spine bound. Passing *None* leaves the limit unchanged.
        

## Spine.get_bounds {doc}
Get the bounds of the spine.

## Spine.linear_spine {doc}
Create and return a linear `Spine`.

## Spine.linear_spine#if:spine_type == 'left' {lead}
all values of 0.999 get replaced upon call to set_bounds()

## Spine.arc_spine {doc}
Create and return an arc `Spine`.

## Spine.circular_spine {doc}
Create and return a circular `Spine`.

## Spine.set_color {doc}

        Set the edgecolor.

        Parameters
        ----------
        c : color

        Notes
        -----
        This method does not modify the facecolor (which defaults to "none"),
        unlike the `.Patch.set_color` method defined in the parent class.  Use
        `.Patch.set_facecolor` to set the facecolor.
        

## SpinesProxy {doc}

    A proxy to broadcast ``set_*`` method calls to all contained `.Spines`.

    The proxy cannot be used for any other operations on its members.

    The supported methods are determined dynamically based on the contained
    spines. If not all spines support a given method, it's executed only on
    the subset of spines that support it.
    

## Spines {doc}

    The container of all `.Spine`\s in an Axes.

    The interface is dict-like mapping names (e.g. 'left') to `.Spine` objects.
    Additionally it implements some pandas.Series-like features like accessing
    elements by attribute::

        spines['top'].set_visible(False)
        spines.top.set_visible(False)

    Multiple spines can be addressed simultaneously by passing a list::

        spines[['top', 'right']].set_visible(False)

    Use an open slice to address all spines::

        spines[:].set_visible(False)

    The latter two indexing methods will return a `SpinesProxy` that broadcasts
    all ``set_*`` calls to its members, but cannot be used for any other
    operation.
    

## Spines.__setitem__#assign:self._dict[key] {lead}
TODO: Do we want to deprecate adding spines?

## Spines.__delitem__#del:self._dict[key] {lead}
TODO: Do we want to deprecate deleting spines?
