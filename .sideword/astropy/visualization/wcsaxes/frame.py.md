---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Spine {doc}

    A single side of an axes.

    This does not need to be a straight line, but represents a 'side' when
    determining which part of the frame to put labels and ticks on.

    Parameters
    ----------
    parent_axes : `~astropy.visualization.wcsaxes.WCSAxes`
        The parent axes
    transform : `~matplotlib.transforms.Transform`
        The transform from data to world
    data_func : callable
        If not ``None``, it should be a function that returns the appropriate spine
        data when called with this object as the sole argument.  If ``None``, the
        spine data must be manually updated in ``update_spines()``.
    

## Spine._update_normal#assign:dx {lead}
Find angle normal to border and inwards, in display coordinate

## Spine._halfway_x_y_angle {doc}

        Return the x, y, normal_angle values halfway along the spine.
        

## Spine._halfway_x_y_angle#assign:d {lead}
Get distance along the path

## Spine._halfway_x_y_angle#assign:imin {lead}
Find segment along which the mid-point lies

## Spine._halfway_x_y_angle#assign:normal_angle {lead}
Find normal of the axis label facing outwards on that segment

## SpineXAligned {doc}

    A single side of an axes, aligned with the X data axis.

    This does not need to be a straight line, but represents a 'side' when
    determining which part of the frame to put labels and ticks on.
    

## BaseFrame {doc}

    Base class for frames, which are collections of
    :class:`~astropy.visualization.wcsaxes.frame.Spine` instances.
    

## BaseFrame.set_color {doc}

        Sets the color of the frame.

        Parameters
        ----------
        color : str
            The color of the frame.
        

## BaseFrame.set_linewidth {doc}

        Sets the linewidth of the frame.

        Parameters
        ----------
        linewidth : float
            The linewidth of the frame in points.
        

## RectangularFrame1D {doc}

    A classic rectangular frame.
    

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
        
