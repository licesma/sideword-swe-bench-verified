---
style: plain
---

## <module> {doc}

==============================
Centering labels between ticks
==============================

Ticklabels are aligned relative to their associated tick. The alignment
'center', 'left', or 'right' can be controlled using the horizontal alignment
property::

    for label in ax.xaxis.get_xticklabels():
        label.set_horizontalalignment('right')

However there is no direct way to center the labels between ticks. To fake
this behavior, one can place a label on the minor ticks in between the major
ticks, and hide the major tick labels and minor ticks.

Here is an example that labels the months, centered between the ticks.


## <module>#with:cbook.get_sample_data('aapl.npz') {lead}
load some financial data; apple's stock price

## <module>#assign:r {trail}
get the last 250 days

## date {lead}
Matplotlib works better with datetime.datetime than np.datetime64, but the
latter is more portable.

## <module>#call:ax.xaxis.set_minor_locator {lead}
16 is a slight approximation since months differ in number of days.
