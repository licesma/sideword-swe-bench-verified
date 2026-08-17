---
style: plain
---

## <module> {doc}
Implicit plotting module for SymPy.

Explanation
===========

The module implements a data series called ImplicitSeries which is used by
``Plot`` class to plot implicit plots for different backends. The module,
by default, implements plotting using interval arithmetic. It switches to a
fall back algorithm if the expression cannot be plotted using interval arithmetic.
It is also possible to specify to use the fall back algorithm for all plots.

Boolean combinations of expressions cannot be plotted by the fall back
algorithm.

See Also
========

sympy.plotting.plot

References
==========

.. [1] Jeffrey Allen Tupper. Reliable Two-Dimensional Graphing Methods for
Mathematical Formulae with Two Free Variables.

.. [2] Jeffrey Allen Tupper. Graphing Equations with Generalized Interval
Arithmetic. Master's thesis. University of Toronto, 1996



## ImplicitSeries {doc}
 Representation for Implicit plot 

## ImplicitSeries.has_equality {trail}
If the expression has equality, i.e.

## ImplicitSeries.has_equality {post}
Eq, Greaterthan, LessThan.

## ImplicitSeries.get_raster#try/except:AttributeError/if:self.use_interval_math {lead}
XXX: AttributeError("'list' object has no attribute 'is_real'")
That needs fixing somehow - we shouldn't be catching
AttributeError here.

## ImplicitSeries._get_raster_interval {doc}
 Uses interval math to adaptively mesh and obtain the plot

## ImplicitSeries._get_raster_interval#assign:np {lead}
Create initial 32 divisions

## ImplicitSeries._get_raster_interval#assign:jitterx {lead}
Add a small jitter so that there are no false positives for equality.
Ex: y==x becomes True for x interval(1, 2) and y interval(1, 2)
which will draw a rectangle.

## ImplicitSeries._get_raster_interval.refine_pixels {lead}
recursive call refinepixels which subdivides the intervals which are
neither True nor False according to the expression.

## ImplicitSeries._get_raster_interval.refine_pixels {doc}
 Evaluates the intervals and subdivides the interval if the
            expression is partially satisfied.

## ImplicitSeries._get_raster_interval.refine_pixels#for:intervals in interval_list/assign:intervalx {lead}
Convert the array indices to x and y values

## ImplicitSeries._get_raster_interval.refine_pixels#for:intervals in interval_list/if:func_eval[1] is False or func_eval[0] is False {lead}
The expression is valid in the interval. Change the contour
array values to 1.

## ImplicitSeries._get_raster_interval.refine_pixels#for:intervals in interval_list/if:func_eval[1] is False or func_eval[0] is False/elif:func_eval[1] is None or func_eval[0] is None/assign:avgx {lead}
Subdivide

## ImplicitSeries._get_raster_interval#if:self.has_equality {lead}
Check whether the expression represents an equality
If it represents an equality, then none of the intervals
would have satisfied the expression due to floating point
differences. Add all the undecided values to the plot.

## ImplicitSeries._get_meshes_grid {doc}
Generates the mesh for generating a contour.

        In the case of equality, ``contour`` function of matplotlib can
        be used. In other cases, matplotlib's ``contourf`` is used.
        

## plot_implicit#assign:has_equality {trail}
Represents whether the expression contains an Equality,

## plot_implicit#assign:has_equality {post}
GreaterThan or LessThan

## plot_implicit.arg_expand {doc}

        Recursively expands the arguments of an Boolean Function
        

## plot_implicit#if:isinstance(expr, BooleanFunction)/if:any(isinstance(e, (Equality, GreaterThan, LessThan)) for e in arg_list) {lead}
Check whether there is an equality in the expression provided.

## plot_implicit#assign:default_range {lead}
Create default ranges if the range is not provided.

## plot_implicit#if:depth > 4 {lead}
Check whether the depth is greater than 4 or less than 0.

## plot_implicit#assign:kwargs['xlim'] {lead}
set the x and y limits

## plot_implicit#call:kwargs.setdefault~1 {lead}
set the x and y labels
