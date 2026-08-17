---
style: plain
---

## <module> {doc}

=========================
Fig Axes Customize Simple
=========================

Customize the background, labels and ticks of a simple plot.


## fig {lead}
\##############################################################################
`.pyplot.figure` creates a `matplotlib.figure.Figure` instance.

## rect {trail}
a rectangle instance

## <module>#for:label in ax1.xaxis.get_ticklabels()/call:label.set_color {lead}
label is a Text instance

## <module>#for:line in ax1.yaxis.get_ticklines()/call:line.set_markeredgecolor {lead}
line is a Line2D instance

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axis.Axis.get_ticklabels`
   - `matplotlib.axis.Axis.get_ticklines`
   - `matplotlib.text.Text.set_rotation`
   - `matplotlib.text.Text.set_fontsize`
   - `matplotlib.text.Text.set_color`
   - `matplotlib.lines.Line2D`
   - `matplotlib.lines.Line2D.set_markeredgecolor`
   - `matplotlib.lines.Line2D.set_markersize`
   - `matplotlib.lines.Line2D.set_markeredgewidth`
   - `matplotlib.patches.Patch.set_facecolor`
