---
style: plain
---

## <module> {doc}

==========
Arrow Demo
==========

Arrow drawing example for the new fancy_arrow facilities.

Code contributed by: Rob Knight <rob@spot.colorado.edu>

usage:

  python arrow_demo.py realistic|full|sample|extreme




## make_arrow_plot {doc}
Makes an arrow plot.

    Parameters:

    data: dict with probabilities for the bases and pair transitions.
    size: size of the graph in inches.
    display: 'length', 'width', or 'alpha' for arrow property to change.
    shape: 'full', 'left', or 'right' for full or half arrows.
    max_arrow_width: maximum width of an arrow, data coordinates.
    arrow_sep: separation between arrows in a pair, data coordinates.
    alpha: maximum opacity of arrows, default 0.8.

    **kwargs can be anything allowed by a Arrow object, e.g.
    linewidth and edgecolor.
    

## make_arrow_plot#assign:arrow_h_offset {trail}
data coordinates, empirically determined

## make_arrow_plot#assign:sf {trail}
max arrow size represents this in data coords

## make_arrow_plot#assign:d {trail}
distance for diags

## make_arrow_plot#assign:r2v {trail}
offset for diags

## make_arrow_plot#assign:positions {lead}
tuple of x, y for start position

## make_arrow_plot#if:normalize_data/assign:max_val {lead}
find maximum value for rates, i.e. where keys are 2 chars long

## make_arrow_plot#if:normalize_data/for:k, v in data.items() {lead}
divide rates by max val, multiply by arrow scale factor

## make_arrow_plot.draw_arrow#if:display == 'length' {lead}
set the length of the arrow

## make_arrow_plot.draw_arrow#if:display == 'alpha' {lead}
set the transparency of the arrow

## make_arrow_plot.draw_arrow#if:display == 'width' {lead}
set the width of the arrow

## make_arrow_plot.draw_arrow#assign:sx, cx {lead}
figure out coordinates for text
if drawing relative to base: x and y are same as for arrow
dx and dy are one arrow width left and up
need to rotate based on direction of arrow, use x_scale and y_scale
as sin x and cos x?

## all_on_max {lead}
test data
