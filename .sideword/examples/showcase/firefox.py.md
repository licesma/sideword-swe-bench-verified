---
style: plain
---

## <module> {doc}

=======
Firefox
=======

This example shows how to create the Firefox logo with path and patches.


## firefox {lead}
From: https://dmitrybaranovskiy.github.io/raphael/icons/#firefox

## svg_parse#assign:cmd_values/arg:"([A-Za-z])" {trail}
Split over commands.

## svg_parse#for:cmd, values in zip(cmd_values[::2], cmd_values[1::2])/assign:points~1 {lead}
Numbers are separated either by commas, or by +/- signs (but not at
the beginning of the string).

## svg_parse#for:cmd, values in zip(cmd_values[::2], cmd_values[1::2])/assign:points~1 {trail}
Only for "z/Z" (CLOSEPOLY).

## <module>#assign:codes, verts {lead}
SVG to Matplotlib

## fig#arg:figsize/item:5~1 {trail}
gray background

## ax#arg:xlim/item:xmin {trail}
centering

## ax#arg:ylim/item:ymax {trail}
centering, upside down

## ax#arg:xticks {trail}
no ticks

## <module>#call:ax.add_patch~1 {lead}
White outline (width = 6)

## <module>#call:ax.add_patch~2 {lead}
Actual shape with black outline

## <module>#call:plt.show {trail}
Display
