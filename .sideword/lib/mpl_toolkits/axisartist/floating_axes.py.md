---
style: numpy
---

## <module> {doc}

An experimental support for curvilinear grid.


## <module>#import:functools {lead}
TODO :
see if tick_iterator method can be simplified by reusing the parent method.

## FixedAxisArtistHelper.__init__ {doc}

        nth_coord = along which coordinate value varies.
         nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
        

## FixedAxisArtistHelper.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label, (optionally) tick_label

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:dd/arg:yy1b - yy1a {trail}
angle normal

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:dd2/arg:yy2b - yy2a {trail}
angle tangent

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:mm {trail}
mask not defined dd

## ExtremeFinderFixed.__init__ {lead}
docstring inherited

## ExtremeFinderFixed.__init__ {doc}

        This subclass always returns the same bounding box.

        Parameters
        ----------
        extremes : (float, float, float, float)
            The bounding box that this helper always returns.
        

## ExtremeFinderFixed.__call__#return {lead}
docstring inherited

## GridHelperCurveLinear._extremes {lead}
docstring inherited

## GridHelperCurveLinear.get_data_boundary {doc}

        Return v=0, nth=1.
        

## GridHelperCurveLinear.new_fixed_axis#assign:_helper {lead}
This is not the same as the FixedAxisArtistHelper class used by
grid_helper_curvelinear.GridHelperCurveLinear.new_fixed_axis!

## GridHelperCurveLinear.new_fixed_axis#call:axisline.line.set_clip_on {lead}
Perhaps should be moved to the base class?

## GridHelperCurveLinear._update_grid {lead~1}
new_floating_axis will inherit the grid_helper's extremes.

## GridHelperCurveLinear._update_grid {lead~2}
def new_floating_axis(self, nth_coord,
                      value,
                      axes=None,
                      axis_direction="bottom"
                      ):

## GridHelperCurveLinear._update_grid {lead~3}
    axis = super(GridHelperCurveLinear,
                 self).new_floating_axis(nth_coord,
                                         value, axes=axes,
                                         axis_direction=axis_direction)

## GridHelperCurveLinear._update_grid {lead~4}
    # set extreme values of the axis helper
    if nth_coord == 1:
        axis.get_helper().set_extremes(*self._extremes[:2])
    elif nth_coord == 0:
        axis.get_helper().set_extremes(*self._extremes[2:])

## GridHelperCurveLinear._update_grid {lead~5}
    return axis

## GridHelperCurveLinear._update_grid#assign:grid_info["extremes"]/item:lon_min {trail}
extremes

## GridHelperCurveLinear._update_grid#assign:lon_lines, lat_lines~2/arg:*extremes {lead}
lon_min, lon_max, lat_min, lat_max)

## GridHelperCurveLinear.get_boundary {doc}

        Return (N, 2) array of (x, y) coordinate of the boundary.
        

## FloatingAxesBase._gen_axes_patch#assign:(x0, _), (x1, _), (y0, _), (y1, _) {lead}
docstring inherited
Using a public API to access _extremes.

## FloatingAxesBase.clear#assign:orig_patch {lead}
The original patch is not in the draw tree; it is only used for
clipping purposes.

## FloatingAxesBase.adjust_axes_lim#assign:bbox~1/arg:self.patch.get_transform() - self.transData {lead}
First transform to pixel coords, then to parent data coords.
