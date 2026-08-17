---
style: plain
---

## <module> {doc}

========
Colorbar
========

Use `~.Figure.colorbar` by specifying the mappable object (here
the `.AxesImage` returned by `~.axes.Axes.imshow`)
and the axes to attach the colorbar to.


## N {lead}
setup some generic data

## Zpos {lead}
mask out the negative and positive values, respectively

## pos {lead}
plot just the positive data and save the
color "mappable" object returned by ax1.imshow

## <module>#call:fig.colorbar~1 {lead}
add the colorbar using the figure's method,
telling which mappable we're talking about and
which axes object it should be near

## neg {lead}
repeat everything above for the negative data
you can specify location, anchor and shrink the colorbar

## pos_neg_clipped {lead}
Plot both positive and negative values between +/- 1.2

## cbar {lead}
Add minorticks on the colorbar to make it easy to read the
values off the colorbar.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.imshow` / `matplotlib.pyplot.imshow`
   - `matplotlib.figure.Figure.colorbar` / `matplotlib.pyplot.colorbar`
   - `matplotlib.colorbar.Colorbar.minorticks_on`
   - `matplotlib.colorbar.Colorbar.minorticks_off`
