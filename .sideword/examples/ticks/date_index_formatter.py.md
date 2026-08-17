---
style: plain
---

## <module> {doc}

=====================================
Custom tick formatter for time series
=====================================

.. redirect-from:: /gallery/text_labels_and_annotations/date_index_formatter
.. redirect-from:: /gallery/ticks/date_index_formatter2

When plotting daily data, e.g., financial time series, one often wants
to leave out days on which there is no data, for instance weekends, so that
the data are plotted at regular intervals without extra spaces for the days
with no data.
The example shows how to use an 'index formatter' to achieve the desired plot.


## r {lead}
Load a numpy record array from yahoo csv data with fields date, open, high,
low, close, volume, adj_close from the mpl-data/sample_data directory. The
record array stores the date as an np.datetime64 with a day unit ('D') in
the date column (``r.date``).

## <module>#assign:r~2 {trail}
get the first 9 days

## <module>#call:ax1.plot {lead}
First we'll do it the default way, with gaps on weekends

## gaps {lead}
Highlight gaps in daily data

## format_date {lead}
Next we'll write a custom index formatter. Below we will plot
the data against an index that goes from 0, 1,  ... len(data).  Instead of
formatting the tick marks as integers, we format as times.

## format_date#try/return {lead}
convert datetime64 to datetime, and use datetime's strftime:

## <module>#call:ax2.plot {lead}
Create an index plot (x defaults to range(len(y)) if omitted)

## <module>#call:ax2.xaxis.set_major_formatter~1/arg:format_date {trail}
internally creates FuncFormatter

## MyFormatter {lead}
\############################################################################
Instead of passing a function into `.Axis.set_major_formatter` you can use
any other callable, e.g. an instance of a class that implements __call__:

## MyFormatter.__call__ {doc}
Return the label for time x at position pos.
