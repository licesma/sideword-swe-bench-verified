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
Next, we'll create a `~.Axes.stem` plot with some variation in levels as to
distinguish even close-by events. In contrast to a usual stem plot, we will
shift the markers to the baseline for visual emphasis on the one-dimensional
nature of the time line.
For each event, we add a text label via `~.Axes.annotate`, which is offset
in units of points from the tip of the event line.

Note that Matplotlib will automatically plot datetime inputs.

## levels {lead~2}
Choose some nice levels

## <module>#assign:fig, ax {lead}
Create figure and plot a stem plot with the date

## <module>#call:markerline.set_ydata {lead}
Shift the markers to the baseline by replacing the y-data by zeros.

## vert {lead}
annotate lines

## <module>#call:ax.get_xaxis().set_major_locator {lead}
format xaxis with 4 month intervals

## <module>#call:ax.get_yaxis().set_visible {lead}
remove y axis and spines

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
