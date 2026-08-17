---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## AxisLabels.draw#for:axis in self.get_visible_axes()/assign:ticklabels_bbox_list {lead}
Flatten the bboxes for all coords and all axes

## AxisLabels.draw#for:axis in self.get_visible_axes()/assign:x_disp, y_disp {lead}
Find position of the axis label. For now we pick the mid-point
along the path but in future we could allow this to be a
parameter.

## AxisLabels.draw#for:axis in self.get_visible_axes()/assign:imin {lead}
Find segment along which the mid-point lies

## AxisLabels.draw#for:axis in self.get_visible_axes()/assign:normal_angle {lead}
Find normal of the axis label facing outwards on that segment

## AxisLabels.draw#for:axis in self.get_visible_axes()/if:isinstance(self._frame, RectangularFrame) {lead}
Find label position by looking at the bounding box of ticks'
labels and the image. It sets the default padding at 1 times the
axis label font size which can also be changed by setting
the minpad parameter.

## AxisLabels.draw#for:axis in self.get_visible_axes()/if:isinstance(self._frame, RectangularFrame)/else {trail}
arbitrary axis
