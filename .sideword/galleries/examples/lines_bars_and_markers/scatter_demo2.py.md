---
style: plain
---

## <module> {doc}

=============
Scatter Demo2
=============

Demo of scatter plot with varying marker colors and sizes.


## price_data {lead}
Load a numpy record array from yahoo csv data with fields date, open, high,
low, close, volume, adj_close from the mpl-data/sample_data directory. The
record array stores the date as an np.datetime64 with a day unit ('D') in
the date column.

## <module>#assign:price_data~2 {trail}
get the most recent 250 trading days

## volume {lead}
Marker size in units of points^2
