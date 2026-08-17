---
style: plain
---

## <module> {doc}

=============
Tick locators
=============

Tick locators define the position of the ticks.

This example illustrates the usage and effect of the most common locators.


## setup {doc}
Set up common parameters for the Axes in the example.

## setup#call:ax.yaxis.set_major_locator {lead}
only show the bottom spine

## <module>#call:setup~1 {lead}
Null Locator

## <module>#call:setup~2 {lead}
Multiple Locator

## <module>#call:setup~3 {lead}
Fixed Locator

## <module>#call:setup~4 {lead}
Linear Locator

## <module>#call:setup~5 {lead}
Index Locator

## <module>#call:setup~6 {lead}
Auto Locator

## <module>#call:setup~7 {lead}
MaxN Locator

## <module>#call:setup~8 {lead}
Log Locator

## <module> {post}

.. admonition:: References

   The following functions, methods, classes and modules are used in this example:

   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.axis.Axis.set_minor_locator`
   - `matplotlib.ticker.NullLocator`
   - `matplotlib.ticker.MultipleLocator`
   - `matplotlib.ticker.FixedLocator`
   - `matplotlib.ticker.LinearLocator`
   - `matplotlib.ticker.IndexLocator`
   - `matplotlib.ticker.AutoLocator`
   - `matplotlib.ticker.MaxNLocator`
   - `matplotlib.ticker.LogLocator`
