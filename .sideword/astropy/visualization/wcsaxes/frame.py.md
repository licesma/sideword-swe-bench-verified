---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Spine {doc}

    A single side of an axes.

    This does not need to be a straight line, but represents a 'side' when
    determining which part of the frame to put labels and ticks on.
    

## Spine._update_normal#assign:dx {lead}
Find angle normal to border and inwards, in display coordinate

## BaseFrame {doc}

    Base class for frames, which are collections of
    :class:`~astropy.visualization.wcsaxes.frame.Spine` instances.
    

## BaseFrame.set_color {doc}

        Sets the color of the frame.

        Parameters
        ----------
        color : string
            The color of the frame.
        

## BaseFrame.set_linewidth {doc}

        Sets the linewidth of the frame.

        Parameters
        ----------
        linewidth : float
            The linewidth of the frame in points.
        

## RectangularFrame {doc}

    A classic rectangular frame.
    

## EllipticalFrame {doc}

    An elliptical frame.
    

## EllipticalFrame._update_patch_path {doc}
Override path patch to include only the outer ellipse,
        not the major and minor axes in the middle.

## EllipticalFrame.draw {doc}
Override to draw only the outer ellipse,
        not the major and minor axes in the middle.

        FIXME: we may want to add a general method to give the user control
        over which spines are drawn.
