---
style: plain
---

## <module> {doc}

===================
Drawing fancy boxes
===================

The following examples show how to plot boxes with different visual properties.


## styles {lead}
\##############################################################################
First we'll show some sample boxes with fancybox.

## add_fancy_patch_around {lead}
\##############################################################################
Next we'll show off multiple fancy boxes at once.

## bb {lead}
Bbox object around which the fancy box will be drawn.

## fancy {lead}
a fancy box with round corners. pad=0.1

## <module>#assign:fancy~2 {lead}
bbox=round has two optional arguments: pad and rounding_size.
They can be set during the initialization.

## <module>#call:fancy.set_boxstyle {lead}
The boxstyle and its argument can be later modified with set_boxstyle().
Note that the old attributes are simply forgotten even if the boxstyle name
is same.

## <module>#call:ax.set~2 {lead}
or: fancy.set_boxstyle("round", pad=0.1, rounding_size=0.2)

## <module>#assign:fancy~3 {lead}
mutation_scale determines the overall scale of the mutation, i.e. both pad
and rounding_size is scaled according to this value.

## <module>#assign:fancy~4 {lead}
When the aspect ratio of the axes is not 1, the fancy box may not be what you
expected (green).

## <module>#assign:fancy~5 {lead}
You can compensate this by setting the mutation_aspect (pink).

## <module>#for:ax in axs.flat~2/assign:fancy {lead}
Draw the original bbox (using boxstyle=square with pad=0).

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches`
   - `matplotlib.patches.FancyBboxPatch`
   - `matplotlib.patches.BoxStyle`
   - ``matplotlib.patches.BoxStyle.get_styles``
   - `matplotlib.transforms.Bbox`
   - `matplotlib.figure.Figure.text`
   - `matplotlib.axes.Axes.text`
