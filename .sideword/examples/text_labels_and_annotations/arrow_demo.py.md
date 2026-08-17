---
style: numpy
---

## <module> {doc}

==========
Arrow Demo
==========

Three ways of drawing arrows to encode arrow "strength" (e.g., transition
probabilities in a Markov model) using arrow length, width, or alpha (opacity).


## make_arrow_graph {doc}

    Makes an arrow plot.

    Parameters
    ----------
    ax
        The axes where the graph is drawn.
    data
        Dict with probabilities for the bases and pair transitions.
    size
        Size of the plot, in inches.
    display : {'length', 'width', 'alpha'}
        The arrow property to change.
    shape : {'full', 'left', 'right'}
        For full or half arrows.
    max_arrow_width : float
        Maximum width of an arrow, in data coordinates.
    arrow_sep : float
        Separation between arrows in a pair, in data coordinates.
    alpha : float
        Maximum opacity of arrows.
    **kwargs
        `.FancyArrow` properties, e.g. *linewidth* or *edgecolor*.
    

## make_arrow_graph#assign:arrow_h_offset {trail}
data coordinates, empirically determined

## make_arrow_graph#assign:sf {trail}
max arrow size represents this in data coords

## make_arrow_graph#if:normalize_data/assign:max_val {lead}
find maximum value for rates, i.e. where keys are 2 chars long

## make_arrow_graph#if:normalize_data/for:k, v in data.items() {lead}
divide rates by max val, multiply by arrow scale factor

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2)) {lead}
iterate over strings 'AT', 'TA', 'AG', 'GA', etc.

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/if:display == 'length' {lead}
set the length of the arrow

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/if:display == 'alpha' {lead}
set the transparency of the arrow

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/if:display == 'width' {lead}
set the width of the arrow

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:delta {lead}
unit vector in arrow direction

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:x_pos, y_pos {lead~1}
midpoint

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:x_pos, y_pos {lead~2}
half the arrow length

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:x_pos, y_pos {lead~3}
shift outwards by arrow_sep

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:orig_positions {lead}
figure out coordinates for text:
if drawing relative to base: x and y are same as for arrow
dx and dy are one arrow width left and up

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:where {lead}
for diagonal arrows, put the label at the arrow base
for vertical or horizontal arrows, center the label

## make_arrow_graph#for:pair in map(''.join, itertools.permutations(bases, 2))/assign:M {lead}
rotate based on direction of arrow (cos, sin)

## data {lead}
test data
