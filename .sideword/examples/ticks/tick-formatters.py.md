---
style: plain
---

## <module> {doc}

===============
Tick formatters
===============

Tick formatters define how the numeric value associated with a tick on an axis
is formatted as a string.

This example illustrates the usage and effect of the most common formatters.



## setup {doc}
Set up common parameters for the Axes in the example.

## setup#call:ax.yaxis.set_major_locator {lead}
only show the bottom spine

## setup#call:ax.xaxis.set_major_locator {lead}
define tick positions

## <module>#assign:fig0, axs0 {lead}
\############################################################################
Tick formatters can be set in one of two ways, either by passing a ``str``
or function to `~.Axis.set_major_formatter` or `~.Axis.set_minor_formatter`,
or by creating an instance of one of the various `~.ticker.Formatter` classes
and providing that to `~.Axis.set_major_formatter` or
`~.Axis.set_minor_formatter`.

The first two examples directly pass a ``str`` or function.

## <module>#call:setup~1 {lead}
A ``str``, using format string function syntax, can be used directly as a
formatter.  The variable ``x`` is the tick value and the variable ``pos`` is
tick position.  This creates a StrMethodFormatter automatically.

## <module>#call:setup~2 {lead}
A function can also be used directly as a formatter. The function must take
two arguments: ``x`` for the tick value and ``pos`` for the tick position,
and must return a ``str``. This creates a FuncFormatter automatically.

## <module>#assign:fig1, axs1 {lead}
\############################################################################
The remaining examples use `.Formatter` objects.

## <module>#call:setup~3 {lead}
Null formatter

## <module>#call:setup~4 {lead}
StrMethod formatter

## major_formatter#decorator:ticker.FuncFormatter {lead}
FuncFormatter can be used as a decorator

## <module>#call:setup~6 {lead}
Fixed formatter

## positions {lead}
FixedFormatter should only be used together with FixedLocator.
Otherwise, one cannot be sure where the labels will end up.

## <module>#call:setup~7 {lead}
Scalar formatter

## <module>#call:setup~8 {lead}
FormatStr formatter

## <module>#call:setup~9 {lead}
Percent formatter

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.pyplot.subplots`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.axis.Axis.set_major_formatter`
   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.axis.Axis.set_minor_locator`
   - `matplotlib.axis.XAxis.set_ticks_position`
   - `matplotlib.axis.YAxis.set_ticks_position`
   - `matplotlib.ticker.FixedFormatter`
   - `matplotlib.ticker.FixedLocator`
   - `matplotlib.ticker.FormatStrFormatter`
   - `matplotlib.ticker.FuncFormatter`
   - `matplotlib.ticker.MultipleLocator`
   - `matplotlib.ticker.NullFormatter`
   - `matplotlib.ticker.NullLocator`
   - `matplotlib.ticker.PercentFormatter`
   - `matplotlib.ticker.ScalarFormatter`
   - `matplotlib.ticker.StrMethodFormatter`
