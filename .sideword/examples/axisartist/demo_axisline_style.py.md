---
style: plain
---

## <module> {doc}

================
Axis line styles
================

This example shows some configurations for axis style.


## <module>#for:direction in ["xzero", "yzero"]/call:ax.axis[direction].set_axisline_style {lead}
adds arrows at the ends of each axis

## <module>#for:direction in ["xzero", "yzero"]/call:ax.axis[direction].set_visible {lead}
adds X and Y-axis from the origin

## <module>#for:direction in ["left", "right", "bottom", "top"]/call:ax.axis[direction].set_visible {lead}
hides borders
