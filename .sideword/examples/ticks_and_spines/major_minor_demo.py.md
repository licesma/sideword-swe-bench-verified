---
style: plain
---

## <module> {doc}

=====================
Major and minor ticks
=====================

Demonstrate how to use major and minor tickers.

The two relevant classes are `.Locator`\s and `.Formatter`\s.  Locators
determine where the ticks are, and formatters control the formatting of tick
labels.

Minor ticks are off by default (using `.NullLocator` and `.NullFormatter`).
Minor ticks can be turned on without labels by setting the minor locator.
Minor tick labels can be turned on by setting the minor formatter.

`MultipleLocator` places ticks on multiples of some base.  `FormatStrFormatter`
uses a format string (e.g., '%d' or '%1.2f' or '%1.1f cm' ) to format the tick
labels.

`.pyplot.grid` changes the grid settings of the major ticks of the y and y axis
together.  If you want to control the grid of the minor ticks for a given axis,
use for example ::

  ax.xaxis.grid(True, which='minor')

Note that a given locator or formatter instance can only be used on a single
axis (because the locator stores references to the axis data and view limits).


## <module>#call:ax.xaxis.set_major_locator {lead}
Make a plot with major ticks that are multiples of 20 and minor ticks that
are multiples of 5.  Label major ticks with '%d' formatting but don't label
minor ticks.

## <module>#call:ax.xaxis.set_minor_locator~1 {lead}
For the minor ticks, use no labels; default NullFormatter.

## <module>#assign:t~2 {lead}
\##############################################################################
Automatic tick selection for major and minor ticks.

Use interactive pan and zoom to see how the tick intervals change. There will
be either 4 or 5 minor tick intervals per major interval, depending on the
major interval.

One can supply an argument to AutoMinorLocator to specify a fixed number of
minor intervals per major interval, e.g. ``AutoMinorLocator(2)`` would lead
to a single minor tick between major ticks.
