---
style: plain
---

## <module> {doc}

=================================
Error bar rendering on polar axis
=================================

Demo of error bar plot in polar coordinates.
Theta error bars are curved lines ended with caps oriented towards the
center.
Radius error bars are straight lines oriented towards center with
perpendicular caps.


## <module>#assign:fig~2 {lead}
\############################################################################
Please acknowledge that large theta error bars will be overlapping.
This may reduce readability of the output plot. See example figure below:

## <module>#assign:fig~3 {lead}
\############################################################################
On the other hand, large radius error bars will never overlap, they just
lead to unwanted scale in the data, reducing the displayed range.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.errorbar` / `matplotlib.pyplot.errorbar`
   - `matplotlib.projections.polar`
