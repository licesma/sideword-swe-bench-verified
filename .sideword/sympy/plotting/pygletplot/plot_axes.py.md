---
style: plain
---

## PlotAxes.__init__#assign:style {lead}
initialize style parameter

## PlotAxes.__init__#if:kwargs.pop('none', None) is not None {lead}
allow alias kwargs to override style kwarg

## PlotAxes.__init__#assign:stride {lead}
initialize stride parameter

## PlotAxes._origin {lead}
setup bounding box and ticks

## PlotAxes.visible {lead}
initialize remaining parameters

## PlotAxes.font_face {lead}
setup label font

## PlotAxes.__init__#call:self.reset_resources {lead}
this is also used to reinit the
font on window close/reopen

## PlotAxesBase.draw_background#pass {trail}
optional

## PlotAxesOrdinate.draw_axis#assign:axis_lines {lead}
calculate the vector for this axis

## PlotAxesOrdinate.draw_axis#assign:pos_z {lead}
calculate angle to the z direction vector

## PlotAxesOrdinate.draw_axis#assign:labels_visible {lead}
don't draw labels if we're looking down the axis

## PlotAxesOrdinate.draw_axis#for:tick in ticks {lead}
draw the ticks and labels

## PlotAxesOrdinate.draw_axis#call:self.draw_axis_line {lead}
draw the axis line and labels
