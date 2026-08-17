---
style: plain
---

## <module> {doc}

======
Scales
======

Illustrate the scale transformations applied to axes, e.g. log, symlog, logit.

The last two examples are examples of using the ``'function'`` scale by
supplying forward and inverse functions for the scale transformation.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## y {lead}
make up some data in the interval ]0, 1[

## <module>#assign:fig, axs {lead}
plot with various axes scales

## ax {lead}
linear

## <module>#assign:ax~2 {lead}
log

## <module>#assign:ax~3 {lead}
symmetric log

## <module>#assign:ax~4 {lead}
logit

## forward~1 {lead}
Function x**(1/2)

## forward~2 {lead}
Function Mercator transform

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.set_xscale`
   - `matplotlib.axes.Axes.set_yscale`
   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.scale.LinearScale`
   - `matplotlib.scale.LogScale`
   - `matplotlib.scale.SymmetricalLogScale`
   - `matplotlib.scale.LogitScale`
   - `matplotlib.scale.FuncScale`
