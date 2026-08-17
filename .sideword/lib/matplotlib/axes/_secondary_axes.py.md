---
style: numpy
---

## SecondaryAxis {doc}

    General class to hold a Secondary_X/Yaxis.
    

## SecondaryAxis.__init__ {doc}

        See `.secondary_xaxis` and `.secondary_yaxis` for the doc string.
        While there is no need for this to be private, it should really be
        called by those higher level functions.
        

## SecondaryAxis.__init__#if:self._orientation == 'x'/else {trail}
'y'

## SecondaryAxis._parentscale {post}
this gets positioned w/o constrained_layout so exclude:

## SecondaryAxis.__init__#assign:otheraxis {lead}
styling:

## SecondaryAxis.__init__#if:self._pos < 0.5/assign:self._locstrings {lead}
flip the location strings...

## SecondaryAxis.set_alignment {doc}

        Set if axes spine and labels are drawn at top or bottom (or left/right)
        of the axes.

        Parameters
        ----------
        align : {'top', 'bottom', 'left', 'right'}
            Either 'top' or 'bottom' for orientation='x' or
            'left' or 'right' for orientation='y' axis.
        

## SecondaryAxis.set_alignment#if:align == self._locstrings[1] {trail}
Need to change the orientation.

## SecondaryAxis.set_location {doc}

        Set the vertical or horizontal location of the axes in
        parent-normalized coordinates.

        Parameters
        ----------
        location : {'top', 'bottom', 'left', 'right'} or float
            The position to put the secondary axis.  Strings can be 'top' or
            'bottom' for orientation='x' and 'right' or 'left' for
            orientation='y'. A float indicates the relative position on the
            parent axes to put the new axes, 0.0 being the bottom (or left)
            and 1.0 being the top (or right).
        

## SecondaryAxis.set_location#if:isinstance(location, str) {lead}
This puts the rectangle into figure-relative coordinates.

## SecondaryAxis.set_location#if:self._orientation == 'x'/assign:bounds {lead}
An x-secondary axes is like an inset axes from x = 0 to x = 1 and
from y = pos to y = pos + eps, in the parent's transAxes coords.

## SecondaryAxis.set_location#if:self._orientation == 'x'/else {trail}
'y'

## SecondaryAxis.set_location#call:self.set_axes_locator {lead}
this locator lets the axes move in the parent axes coordinates.
so it never needs to know where the parent is explicitly in
figure coordinates.
it gets called in ax.apply_aspect() (of all places)

## SecondaryAxis.apply_aspect#call:self._set_lims {lead}
docstring inherited.

## SecondaryAxis.set_functions {doc}

        Set how the secondary axis converts limits from the parent axes.

        Parameters
        ----------
        functions : 2-tuple of func, or `Transform` with an inverse.
            Transform between the parent axis values and the secondary axis
            values.

            If supplied as a 2-tuple of functions, the first function is
            the forward transform function and the second is the inverse
            transform.

            If a transform is supplied, then the transform must have an
            inverse.
        

## SecondaryAxis.set_functions#if:isinstance(functions, tuple) and len(functions) == 2 and callable(functions[0]) and callable(functions[1])/assign:self._functions {lead}
make an arbitrary convert from a two-tuple of functions
forward and inverse.

## SecondaryAxis.draw {doc}

        Draw the secondary axes.

        Consults the parent axes for its limits and converts them
        using the converter specified by
        `~.axes._secondary_axes.set_functions` (or *functions*
        parameter when axes initialized.)
        

## SecondaryAxis.draw#call:self._set_scale {lead}
this sets the scale in case the parent has set its scale.

## SecondaryAxis._set_scale {doc}

        Check if parent has set its scale
        

## SecondaryAxis._set_scale#if:self._orientation == 'x'/else {trail}
'y'

## SecondaryAxis._set_scale#call:set_scale {lead}
need to invert the roles here for the ticks to line up.

## SecondaryAxis._set_scale#if:self._ticks_set~2 {lead}
OK, set_scale sets the locators, but if we've called
axsecond.set_ticks, we want to keep those.

## SecondaryAxis._set_scale#assign:self._parentscale {lead}
If the parent scale doesn't change, we can skip this next time.

## SecondaryAxis._set_lims {doc}

        Set the limits based on parent limits and the convert method
        between the parent and this secondary axes.
        

## SecondaryAxis._set_lims#if:self._orientation == 'x'/else {trail}
'y'

## SecondaryAxis._set_lims#if:neworder != order/assign:lims {lead}
Flip because the transform will take care of the flipping.

## SecondaryAxis.set_aspect {doc}

        Secondary axes cannot set the aspect ratio, so calling this just
        sets a warning.
        

## SecondaryAxis.set_color {doc}

        Change the color of the secondary axes and all decorators.

        Parameters
        ----------
        color : color
        

## SecondaryAxis.set_color#if:self._orientation == 'x'/else {trail}
'y'
