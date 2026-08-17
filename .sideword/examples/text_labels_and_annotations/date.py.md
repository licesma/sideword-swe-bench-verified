---
style: plain
---

## <module> {doc}

================
Date tick labels
================

Show how to make date plots in Matplotlib using date tick locators and
formatters.  See :doc:`/gallery/ticks_and_spines/major_minor_demo` for more
information on controlling major and minor ticks.

All matplotlib date plotting is done by converting date instances into days
since 0001-01-01 00:00:00 UTC plus one day (for historical reasons).  The
conversion, tick locating and formatting is done behind the scenes so this
is most transparent to you.  The dates module provides several converter
functions `matplotlib.dates.date2num` and `matplotlib.dates.num2date`.
These can convert between `datetime.datetime` objects and
:class:`numpy.datetime64` objects.


## years {trail}
every year

## months {trail}
every month

## <module>#with:cbook.get_sample_data('goog.npz') {lead}
Load a numpy structured array from yahoo csv data with fields date, open,
close, volume, adj_close from the mpl-data/example directory.  This array
stores the date as an np.datetime64 with a day unit ('D') in the 'date'
column.

## <module>#call:ax.xaxis.set_major_locator {lead}
format the ticks

## datemin {lead}
round to nearest years.

## <module>#assign:ax.format_xdata {lead}
format the coords message box

## <module>#assign:ax.format_ydata {trail}
format the price.

## <module>#call:fig.autofmt_xdate {lead}
rotates and right aligns the x labels, and moves the bottom of the
axes up to make room for them
