---
style: plain
---

## <module> {doc}

==============================================
Including upper and lower limits in error bars
==============================================

In matplotlib, errors bars can have "limits". Applying limits to the
error bars essentially makes the error unidirectional. Because of that,
upper and lower limits can be applied in both the y- and x-directions
via the ``uplims``, ``lolims``, ``xuplims``, and ``xlolims`` parameters,
respectively. These parameters can be scalar or boolean arrays.

For example, if ``xlolims`` is ``True``, the x-error bars will only
extend from the data towards increasing values. If ``uplims`` is an
array filled with ``False`` except for the 4th and 7th values, all of the
y-error bars will be bidirectional, except the 4th and 7th bars, which
will extend from the data towards decreasing y-values.


## x {lead}
example data

## lolims {lead}
lower & upper limits of the error

## <module>#call:ax.errorbar~1 {lead}
standard error bars

## <module>#call:ax.errorbar~2 {lead}
including upper limits

## <module>#call:ax.errorbar~3 {lead}
including lower limits

## <module>#call:ax.errorbar~4 {lead}
including upper and lower limits

## <module>#assign:xerr~2 {lead}
Plot a series with lower and upper limits in both x & y
constant x-error with varying y-error

## xlolims {lead}
mock up some limits by modifying previous data

## <module>#assign:lolims[[6]] {trail}
only limited at this index

## <module>#assign:uplims[[3]] {trail}
only limited at this index

## <module>#call:ax.errorbar~5 {lead}
do the plotting

## <module>#call:ax.set_xlim {lead}
tidy up the figure

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.errorbar` / `matplotlib.pyplot.errorbar`
