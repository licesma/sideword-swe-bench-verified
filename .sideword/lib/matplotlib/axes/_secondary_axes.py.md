---
style: numpy
---

## _make_secondary_locator {doc}

    Helper function to locate the secondary axes.

    A locator gets used in `Axes.set_aspect` to override the default
    locations...  It is a function that takes an axes object and
    a renderer and tells `set_aspect` where it is to be placed.

    This locator make the transform be in axes-relative co-coordinates
    because that is how we specify the "location" of the secondary axes.

    Here *rect* is a rectangle [l, b, w, h] that specifies the
    location for the axes in the transform given by *trans* on the
    *parent*.
    

## _make_secondary_locator.secondary_locator#assign:bb~1 {lead}
delay evaluating transform until draw time because the
parent transform may have changed (i.e. if window reesized)

## SecondaryAxis {doc}

    General class to hold a Secondary_X/Yaxis.
    

## SecondaryAxis.__init__ {doc}

        See `.secondary_xaxis` and `.secondary_yaxis` for the doc string.
        While there is no need for this to be private, it should really be
        called by those higher level functions.
        

## SecondaryAxis._layoutbox {lead}
this gets positioned w/o constrained_layout so exclude:

## SecondaryAxis.__init__#if:self._orientation == 'x'~2 {lead}
styling:

## SecondaryAxis.__init__#if:self._pos < 0.5/assign:self._locstrings {lead}
flip the location strings...

## SecondaryAxis.set_alignment {doc}

        Set if axes spine and labels are drawn at top or bottom (or left/right)
        of the axes.

        Parameters
        ----------
        align :: string
            either 'top' or 'bottom' for orientation='x' or
            'left' or 'right' for orientation='y' axis

        

## SecondaryAxis.set_alignment#if:align in self._locstrings/if:align == self._locstrings[1]/assign:self._locstrings {lead}
need to change the orientation.

## SecondaryAxis.set_location {doc}

        Set the vertical or horizontal location of the axes in
        parent-normalized co-ordinates.

        Parameters
        ----------
        location : string or scalar
            The position to put the secondary axis.  Strings can be 'top' or
            'bottom' for orientation='x' and 'right' or 'left' for
            orientation='y', scalar can be a float indicating the relative
            position on the parent axes to put the new axes, 0.0 being the
            bottom (or left) and 1.0 being the top (or right).
        

## SecondaryAxis.set_location#if:isinstance(location, str) {lead}
This puts the rectangle into figure-relative coordinates.

## SecondaryAxis.set_location#call:self.set_axes_locator {lead}
this locator lets the axes move in the parent axes coordinates.
so it never needs to know where the parent is explicitly in
figure co-ordinates.
it gets called in `ax.apply_aspect() (of all places)

## SecondaryAxis.set_ticks {doc}

        Set the x ticks with list of *ticks*

        Parameters
        ----------
        ticks : list
            List of x-axis tick locations.

        minor : bool, optional
            If ``False`` sets major ticks, if ``True`` sets minor ticks.
            Default is ``False``.
        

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

        

## SecondaryAxis.set_functions#if:parent_scale == 'log' {lead}
we need to use a modified scale so the scale can receive the
transform.  Only types supported are linear and log10 for now.
Probably possible to add other transforms as a todo...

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
        

## SecondaryAxis._set_scale#if:self._ticks_set~2 {lead}
OK, set_scale sets the locators, but if we've called
axsecond.set_ticks, we want to keep those.

## SecondaryAxis._set_lims {doc}

        Set the limits based on parent limits and the convert method
        between the parent and this secondary axes
        

## SecondaryAxis._set_lims#if:neworder != order/assign:lims {lead}
flip because the transform will take care of the flipping..

## SecondaryAxis.get_tightbbox {doc}

        Return the tight bounding box of the axes.
        The dimension of the Bbox in canvas coordinate.

        If *call_axes_locator* is *False*, it does not call the
        _axes_locator attribute, which is necessary to get the correct
        bounding box. ``call_axes_locator==False`` can be used if the
        caller is only intereted in the relative size of the tightbbox
        compared to the axes bbox.
        

## SecondaryAxis.set_aspect {doc}

        Secondary axes cannot set the aspect ratio, so calling this just
        sets a warning.
        

## SecondaryAxis.set_xlabel {doc}

        Set the label for the x-axis.

        Parameters
        ----------
        xlabel : str
            The label text.

        labelpad : scalar, optional, default: None
            Spacing in points between the label and the x-axis.

        Other Parameters
        ----------------
        **kwargs : `.Text` properties
            `.Text` properties control the appearance of the label.

        See also
        --------
        text : for information on how override and the optional args work
        

## SecondaryAxis.set_ylabel {doc}

        Set the label for the x-axis.

        Parameters
        ----------
        ylabel : str
            The label text.

        labelpad : scalar, optional, default: None
            Spacing in points between the label and the x-axis.

        Other Parameters
        ----------------
        **kwargs : `.Text` properties
            `.Text` properties control the appearance of the label.

        See also
        --------
        text : for information on how override and the optional args work
        

## SecondaryAxis.set_color {doc}

        Change the color of the secondary axes and all decorators
        Parameters
        ----------
        color : Matplotlib color
        
