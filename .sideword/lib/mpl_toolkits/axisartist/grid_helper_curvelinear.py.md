---
style: plain
---

## <module> {doc}

An experimental support for curvilinear grid.


## FixedAxisArtistHelper {doc}

    Helper class for a fixed axis.
    

## FixedAxisArtistHelper.__init__ {doc}

        nth_coord = along which coordinate value varies.
         nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
        

## FixedAxisArtistHelper.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label

## FloatingAxisArtistHelper.__init__ {doc}

        nth_coord = along which coordinate value varies.
         nth_coord = 0 ->  x axis, nth_coord = 1 -> y axis
        

## FloatingAxisArtistHelper._get_line_path {trail}
a method that returns a Path.

## FloatingAxisArtistHelper._line_num_points {trail}
number of points to create a line

## FloatingAxisArtistHelper.update_lim#assign:e1, e2 {trail}
ranges of other coordinates

## FloatingAxisArtistHelper.get_axislabel_transform#return {trail}
axes.transData

## FloatingAxisArtistHelper.get_tick_transform#return {trail}
axes.transData

## FloatingAxisArtistHelper.get_tick_iterators {doc}
tick_loc, tick_angle, tick_label, (optionally) tick_label

## FloatingAxisArtistHelper.get_tick_iterators#if:self.nth_coord == 0~1/assign:yy0 {lead}
xx0, yy0 = xx0[mask], yy0[mask]

## FloatingAxisArtistHelper.get_tick_iterators#if:self.nth_coord == 0~1/elif:self.nth_coord == 1/assign:xx0 {lead}
xx0, yy0 = xx0[mask], yy0[mask]

## FloatingAxisArtistHelper.get_tick_iterators#if:self.nth_coord == 0~2 {lead}
find angles

## FloatingAxisArtistHelper.get_tick_iterators.f1#assign:dd/arg:yy1b-yy1a {trail}
angle normal

## FloatingAxisArtistHelper.get_tick_iterators.f1#assign:dd2/arg:yy2b-yy2a {trail}
angle tangent

## FloatingAxisArtistHelper.get_tick_iterators.f1#assign:mm {trail}
mask where dd1 is not defined

## GridHelperCurveLinear.__init__ {doc}

        aux_trans : a transform from the source (curved) coordinate to
        target (rectilinear) coordinate. An instance of MPL's Transform
        (inverse transform should be defined) or a tuple of two callable
        objects which defines the transform and its inverse. The callables
        need take two arguments of array of source coordinates and
        should return two target coordinates.

        e.g., ``x2, y2 = trans(x1, y1)``
        

## GridHelperCurveLinear._aux_trans {lead}
self._grid_params = dict()

## GridHelperCurveLinear._update {doc}
bbox in 0-based image coordinates

## GridHelperCurveLinear._update#param:self {post}
update wcsgrid

## GridHelperCurveLinear.new_fixed_axis#assign:_helper/arg:nth_coord_ticks {lead}
nth_coord,

## GridHelperCurveLinear.new_floating_axis#call:axisline.line.set_clip_on {lead~1}
_helper = FloatingAxisArtistHelper(self, nth_coord,
                                   value,
                                   label_direction=label_direction,
                                   )

## GridHelperCurveLinear.new_floating_axis#call:axisline.line.set_clip_on {lead~2}
axisline = AxisArtistFloating(axes, _helper,
                              axis_direction=axis_direction)

## GridHelperCurveLinear.new_floating_axis#call:axisline.line.set_clip_box/arg:axisline.axes.bbox {post}
axisline.major_ticklabels.set_visible(True)
axisline.minor_ticklabels.set_visible(False)

## GridHelperCurveLinear.new_floating_axis#return {lead}
axisline.major_ticklabels.set_rotate_along_line(True)
axisline.set_rotate_label_along_line(True)

## GridHelperCurveLinear.get_tick_iterator#assign:angle_tangent {lead}
axisnr = dict(left=0, bottom=1, right=2, top=3)[axis_side]

## GridHelperCurveLinear.get_tick_iterator#assign:lon_or_lat {lead}
angle = [0, 90, 180, 270][axisnr]

## GridHelperCurveLinear.get_tick_iterator#if:not minor {trail}
major ticks

## GridHelperCurveLinear.get_tick_iterator#if:not minor/else/for:(xy, a), l in zip(self.grid_info[lon_or_lat]["tick_locs"][axis_side], self.grid_info[lon_or_lat]["tick_labels"][axis_side]) {post}
for xy, a, l in self.grid_info[lon_or_lat]["ticks"][axis_side]:
    yield xy, a, ""
