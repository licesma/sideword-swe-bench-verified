---
style: plain
---

## <module> {doc}

================
Date tick labels
================

Matplotlib date plotting is done by converting date instances into
days since an epoch (by default 1970-01-01T00:00:00). The
:mod:`matplotlib.dates` module provides the converter functions `.date2num`
and `.num2date` that convert `datetime.datetime` and `numpy.datetime64`
objects to and from Matplotlib's internal representation.  These data
types are registered with the unit conversion mechanism described in
:mod:`matplotlib.units`, so the conversion happens automatically for the user.
The registration process also sets the default tick ``locator`` and
``formatter`` for the axis to be `~.matplotlib.dates.AutoDateLocator` and
`~.matplotlib.dates.AutoDateFormatter`.

An alternative formatter is the `~.dates.ConciseDateFormatter`,
used in the second ``Axes`` below (see
:doc:`/gallery/ticks/date_concise_formatter`), which often removes the need to
rotate the tick labels. The last ``Axes`` formats the dates manually, using
`~.dates.DateFormatter` to format the dates using the format strings documented
at `datetime.date.strftime`.


## data {lead}
Load a numpy record array from yahoo csv data with fields date, open, high,
low, close, volume, adj_close from the mpl-data/sample_data directory. The
record array stores the date as an np.datetime64 with a day unit ('D') in
the date column.

## <module>#for:ax in axs {lead}
common to all three:

## <module>#for:ax in axs/call:ax.xaxis.set_major_locator {lead}
Major ticks every half year, minor ticks every month,

## ax {lead}
different formats:

## <module>#call:ax.xaxis.set_major_formatter~2 {lead}
Text in the x axis will be displayed in 'YYYY-mm' format.

## <module>#for:label in ax.get_xticklabels(which='major') {lead}
Rotates and right-aligns the x labels so they don't crowd each other.
