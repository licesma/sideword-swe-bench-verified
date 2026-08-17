---
style: plain
---

## <module> {doc}

=========
Pie Demo2
=========

Make a pie charts using `~.axes.Axes.pie`.

This example demonstrates some pie chart features like labels, varying size,
autolabeling the percentage, offsetting a slice and adding a shadow.


## labels {lead}
Some data

## <module>#assign:fig, axs {lead}
Make figure and axes

## <module>#call:axs[0, 0].pie {lead}
A standard pie plot

## <module>#call:axs[0, 1].pie {lead}
Shift the second slice using explode

## <module>#assign:patches, texts, autotexts~1 {lead}
Adapt radius and text size for a smaller pie

## <module>#call:plt.setp~1 {lead}
Make percent texts even smaller

## <module>#assign:patches, texts, autotexts~2 {lead}
Use a smaller explode and turn of the shadow for better visibility

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.pie` / `matplotlib.pyplot.pie`
