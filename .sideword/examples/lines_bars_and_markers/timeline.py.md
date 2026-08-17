---
style: plain
---

## <module> {doc}

===============================================
Creating a timeline with lines, dates, and text
===============================================

How to create a simple timeline using Matplotlib release dates.

Timelines can be created with a collection of dates and text. In this example,
we show how to create a simple timeline using the dates for recent releases
of Matplotlib. First, we'll pull the data from GitHub.


## <module>#try/import:urllib.request {lead}
Try to fetch a list of Matplotlib releases and their dates
from https://api.github.com/repos/matplotlib/matplotlib/releases

## <module>#try/assign:dates~2 {lead}
Convert date strings (e.g. 2014-10-18) to datetime

## <module>#try/except:Exception/assign:names {lead}
In case the above fails, e.g. because of missing internet connection
use the following lists as fallback.

## <module>#try/except:Exception/assign:dates~2 {lead}
Convert date strings (e.g. 2014-10-18) to datetime

## levels {lead~1}
\#############################################################################
Next, we'll create a stem plot with some variation in levels as to
distinguish even close-by events. We add markers on the baseline for visual
emphasis on the one-dimensional nature of the timeline.

For each event, we add a text label via `~.Axes.annotate`, which is offset
in units of points from the tip of the event line.

Note that Matplotlib will automatically plot datetime inputs.

## levels {lead~2}
Choose some nice levels

## <module>#assign:fig, ax {lead}
Create figure and plot a stem plot with the date

## <module>#call:ax.vlines/arg:dates {trail}
The vertical stems.

## <module>#call:ax.plot/arg:color {trail}
Baseline and markers on it.

## <module>#for:d, l, r in zip(dates, levels, names) {lead}
annotate lines

## <module>#call:ax.xaxis.set_major_locator {lead}
format x-axis with 4-month intervals

## <module>#call:ax.yaxis.set_visible {lead}
remove y-axis and spines

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.annotate`
   - `matplotlib.axes.Axes.vlines`
   - `matplotlib.axis.Axis.set_major_locator`
   - `matplotlib.axis.Axis.set_major_formatter`
   - `matplotlib.dates.MonthLocator`
   - `matplotlib.dates.DateFormatter`
