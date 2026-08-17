---
style: plain
---

## <module> {doc}

==================
Anscombe's quartet
==================

`Anscombe's quartet`_ is a group of datasets (x, y) that have the same mean,
standard deviation, and regression line, but which are qualitatively different.

It is often used to illustrate the importance of looking at a set of data
graphically and not only relying on basic statistic properties.

.. _Anscombe's quartet: https://en.wikipedia.org/wiki/Anscombe%27s_quartet


## <module>#for:ax, (label, (x, y)) in zip(axs.flat, datasets.items())/assign:p1, p0 {lead}
linear regression

## <module>#for:ax, (label, (x, y)) in zip(axs.flat, datasets.items())/assign:p1, p0/arg:x {trail}
slope, intercept

## stats {lead}
add text box for the statistics

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.axline` / `matplotlib.pyplot.axline`
   - `matplotlib.axes.Axes.text` / `matplotlib.pyplot.text`
   - `matplotlib.axes.Axes.tick_params` / matplotlib.pyplot.tick_params`
