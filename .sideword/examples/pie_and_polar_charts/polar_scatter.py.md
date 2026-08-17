---
style: plain
---

## <module> {doc}

==========================
Scatter plot on polar axis
==========================

Size increases radially in this example and color increases with angle
(just to verify the symbols are being scattered correctly).


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## N {lead}
Compute areas and colors

## <module>#assign:fig~2 {lead}
\##############################################################################
Scatter plot on polar axis, with offset origin
----------------------------------------------

The main difference with the previous plot is the configuration of the origin
radius, producing an annulus. Additionally, the theta zero location is set to
rotate the plot.

## <module>#assign:fig~3 {lead}
\##############################################################################
Scatter plot on polar axis confined to a sector
-----------------------------------------------

The main difference with the previous plots is the configuration of the
theta start and end limits, producing a sector instead of a full circle.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.scatter` / `matplotlib.pyplot.scatter`
   - `matplotlib.projections.polar`
   - `matplotlib.projections.polar.PolarAxes.set_rorigin`
   - `matplotlib.projections.polar.PolarAxes.set_theta_zero_location`
   - `matplotlib.projections.polar.PolarAxes.set_thetamin`
   - `matplotlib.projections.polar.PolarAxes.set_thetamax`
