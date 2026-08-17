---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Ticks {doc}

    Ticks are derived from Line2D, and note that ticks themselves
    are markers. Thus, you should use set_mec, set_mew, etc.

    To change the tick size (length), you need to use
    set_ticksize. To change the direction of the ticks (ticks are
    in opposite direction of ticklabels by default), use
    set_tick_out(False).

    Note that Matplotlib's defaults dictionary :data:`~matplotlib.rcParams`
    contains default settings (color, size, width) of the form `xtick.*` and
    `ytick.*`. In a WCS projection, there may not be a clear relationship
    between axes of the projection and 'x' or 'y' axes. For this reason,
    we read defaults from `xtick.*`. The following settings affect the
    default appearance of ticks:

    * `xtick.direction`
    * `xtick.major.size`
    * `xtick.major.width`
    * `xtick.minor.size`
    * `xtick.color`

    Attributes
    ----------
    ticks_locs : dict
        This is set when the ticks are drawn, and is a mapping from axis to
        the locations of the ticks for that axis.
    

## Ticks.set_tick_out {doc}

        set True if tick need to be rotated by 180 degree.
        

## Ticks.get_tick_out {doc}

        Return True if the tick will be rotated by 180 degree.
        

## Ticks.set_ticksize {doc}

        set length of the ticks in points.
        

## Ticks.get_ticksize {doc}

        Return length of the ticks in points.
        

## Ticks.set_minor_ticksize {doc}

        set length of the minor ticks in points.
        

## Ticks.get_minor_ticksize {doc}

        Return length of the minor ticks in points.
        

## Ticks.draw {doc}

        Draw the ticks.
        

## Ticks._draw_ticks {doc}

        Draw the minor ticks.
        

## Ticks._draw_ticks#for:axis in self.get_visible_axes()/for:loc, angle in zip(pixel_array[axis], angle_array[axis])/call:marker_rotation.rotate_deg {lead}
Set the rotation for this tick

## Ticks._draw_ticks#for:axis in self.get_visible_axes()/for:loc, angle in zip(pixel_array[axis], angle_array[axis])/assign:locs {lead}
Draw the markers

## Ticks._draw_ticks#for:axis in self.get_visible_axes()/for:loc, angle in zip(pixel_array[axis], angle_array[axis])/call:marker_rotation.clear {lead}
Reset the tick rotation before moving to the next tick
