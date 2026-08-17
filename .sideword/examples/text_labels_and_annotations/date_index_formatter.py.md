---
style: plain
---

## <module> {doc}

=====================================
Custom tick formatter for time series
=====================================

When plotting time series, e.g., financial time series, one often wants
to leave out days on which there is no data, i.e. weekends.  The example
below shows how to use an 'index formatter' to achieve the desired plot


## <module>#with:cbook.get_sample_data('goog.npz') {lead}
Load a numpy record array from yahoo csv data with fields date, open, close,
volume, adj_close from the mpl-data/example directory. The record array
stores the date as an np.datetime64 with a day unit ('D') in the date column.

## <module>#assign:r {trail}
get the last 30 days

## date {lead}
Matplotlib works better with datetime.datetime than np.datetime64, but the
latter is more portable.

## <module>#assign:fig, axes {lead}
first we'll do it the default way, with gaps on weekends

## N {lead}
next we'll write a custom formatter

## ind#arg:N {trail}
the evenly spaced plot indices
