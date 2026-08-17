---
style: plain
---

## <module> {doc}

An experimental support for curvilinear grid.


## <module>#import:numpy {lead}
TODO :
see if tick_iterator method can be simplified by reusing the parent method.

## FixedAxisArtistHelper.__init__ {doc}

        nth_coord = along which coordinate value varies.
         nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
        

## FixedAxisArtistHelper.__init__#assign:value, nth_coord/arg:side {trail}
return v= 0 , nth=1, extremes of the other coordinate.

## FixedAxisArtistHelper.get_tick_transform#return {trail}
axes.transData

## FixedAxisArtistHelper.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label, (optionally) tick_label

## FixedAxisArtistHelper.get_tick_iterators#if:self.nth_coord == 0~2 {lead}
find angles

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:dd/arg:yy1b-yy1a {trail}
angle normal

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:dd2/arg:yy2b-yy2a {trail}
angle tangent

## FixedAxisArtistHelper.get_tick_iterators.f1#assign:mm {trail}
mask where dd1 is not defined

## ExtremeFinderFixed.__call__ {doc}

        get extreme values.

        x1, y1, x2, y2 in image coordinates (0-based)
        nx, ny : number of division in each axis
        

## ExtremeFinderFixed.__call__#return {lead}
lon_min, lon_max, lat_min, lat_max = self._extremes

## GridHelperCurveLinear.__init__ {doc}

        aux_trans : a transform from the source (curved) coordinate to
        target (rectilinear) coordinate. An instance of MPL's Transform
        (inverse transform should be defined) or a tuple of two callable
        objects which defines the transform and its inverse. The callables
        need take two arguments of array of source coordinates and
        should return two target coordinates:
        e.g., *x2, y2 = trans(x1, y1)*
        

## GridHelperCurveLinear.get_data_boundary {lead~1}
def update_grid_finder(self, aux_trans=None, **kw):
    if aux_trans is not None:
        self.grid_finder.update_transform(aux_trans)
    self.grid_finder.update(**kw)
    self.invalidate()

## GridHelperCurveLinear.get_data_boundary {lead~2}
def _update(self, x1, x2, y1, y2):
    "bbox in 0-based image coordinates"
    # update wcsgrid
    if self.valid() and self._old_values == (x1, x2, y1, y2):
        return
    self._update_grid(x1, y1, x2, y2)
    self._old_values = (x1, x2, y1, y2)
    self._force_update = False

## GridHelperCurveLinear.get_data_boundary {doc}

        return v= 0 , nth=1
        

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

## GridHelperCurveLinear._update_grid#if:self.grid_info is None {lead}
self.grid_info = self.grid_finder.get_grid_info(x1, y1, x2, y2)

## GridHelperCurveLinear._update_grid#assign:grid_info["extremes"]/item:lon_min {trail}
extremes

## GridHelperCurveLinear._update_grid#assign:lon_lines, lat_lines~2 {post}
lon_min, lon_max, lat_min, lat_max)

## GridHelperCurveLinear.get_boundary {doc}

        return Nx2 array of x,y coordinate of the boundary
        

## FloatingAxesBase._gen_axes_patch {doc}

        Returns the patch used to draw the background of the axes.  It
        is also used as the clipping path for any data elements on the
        axes.

        In the standard axes, this is a rectangle, but in other
        projections it may not be.

        .. note::
            Intended to be overridden by new projection types.
        

## FloatingAxesBase.cla#call:self.patch.set_transform {lead}
HostAxes.cla(self)
