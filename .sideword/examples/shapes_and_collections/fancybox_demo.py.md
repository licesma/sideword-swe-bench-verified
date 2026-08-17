---
style: plain
---

## <module> {doc}

=============
Fancybox Demo
=============

Plotting fancy boxes with Matplotlib.

The following examples show how to plot boxes with different
visual properties.


## styles {lead}
\##############################################################################
First we'll show some sample boxes with fancybox.

## bb {lead~1}
\##############################################################################
Next we'll show off multiple fancy boxes at once.

## bb {lead~2}
Bbox object around which the fancy box will be drawn.

## draw_bbox#assign:p_bbox {lead}
boxstyle=square with pad=0, i.e. bbox itself.

## test1#assign:p_fancy {lead}
a fancy box with round corners. pad=0.1

## test1#call:draw_bbox {lead~1}
draws control points for the fancy box.
l = p_fancy.get_path().vertices
ax.plot(l[:,0], l[:,1], ".")

## test1#call:draw_bbox {lead~2}
draw the original bbox in black

## test2#assign:p_fancy {lead}
bbox=round has two optional argument. pad and rounding_size.
They can be set during the initialization.

## test2#call:p_fancy.set_boxstyle {lead}
boxstyle and its argument can be later modified with
set_boxstyle method. Note that the old attributes are simply
forgotten even if the boxstyle name is same.

## test2#call:p_fancy.set_boxstyle/arg:"round,pad=0.1, rounding_size=0.2" {post}
or
p_fancy.set_boxstyle("round", pad=0.1, rounding_size=0.2)

## test2#call:draw_bbox {lead}
draws control points for the fancy box.
l = p_fancy.get_path().vertices
ax.plot(l[:,0], l[:,1], ".")

## test3#assign:p_fancy {lead}
mutation_scale determine overall scale of the mutation,
i.e. both pad and rounding_size is scaled according to this
value.

## test3#call:draw_bbox {lead}
draws control points for the fancy box.
l = p_fancy.get_path().vertices
ax.plot(l[:,0], l[:,1], ".")

## test4#assign:p_fancy~1 {lead}
When the aspect ratio of the axes is not 1, the fancy box may
not be what you expected (green)

## test4#assign:p_fancy~2 {lead}
You can compensate this by setting the mutation_aspect (pink).

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
