---
style: plain
---

## <module> {doc}

==============================
Customizing dashed line styles
==============================

The dashing of a line is controlled via a dash sequence. It can be modified
using `.Line2D.set_dashes`.

The dash sequence is a series of on/off lengths in points, e.g.
``[3, 1]`` would be 3pt long lines separated by 1pt spaces.

Some functions like `.Axes.plot` support passing Line properties as keyword
arguments. In such a case, you can already set the dashing when creating the
line.

*Note*: The dash style can also be configured via a
:doc:`property_cycle </tutorials/intermediate/color_cycle>`
by passing a list of dash sequences using the keyword *dashes* to the
cycler. This is not shown within this example.

Other attributes of the dash may also be set either with the relevant method
(`~.Line2D.set_dash_capstyle`, `~.Line2D.set_dash_joinstyle`,
`~.Line2D.set_gapcolor`) or by passing the property through a plotting
function.


## <module>#assign:line1, {lead}
Using set_dashes() and set_capstyle() to modify dashing of an existing line.

## <module>#call:line1.set_dashes/arg:[2, 2, 10, 2]/item:2~1 {trail}
2pt line, 2pt break, 10pt line, 2pt break.

## <module>#assign:line2, {lead}
Using plot(..., dashes=...) to set the dashing when creating a line.

## <module>#assign:line3, {lead}
Using plot(..., dashes=..., gapcolor=...) to set the dashing and
alternating color when creating a line.
