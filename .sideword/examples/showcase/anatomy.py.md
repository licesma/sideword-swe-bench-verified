---
style: plain
---

## <module> {doc}

===================
Anatomy of a figure
===================

This figure shows the name of several matplotlib elements composing a figure


## <module>#call:np.random.seed {lead}
make the figure

## annotate {lead}
Annotate the figure

## annotate#assign:c {lead}
Circle marker

## annotate#for:path_effects in [[withStroke(linewidth=7, foreground='white')], []] {lead}
use path_effects as a background for the texts
draw the path_effects and the colored text separately so that the
path_effects cannot clip other texts

## <module>#call:fig.patch.set {lead}
frame around figure

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.pyplot.figure`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.axis.Axis.set_minor_formatter`
   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.axis.Axis.set_minor_locator`
   - `matplotlib.patches.Circle`
   - `matplotlib.patheffects.withStroke`
   - `matplotlib.ticker.FuncFormatter`
