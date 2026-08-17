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

    for label in ax.get_xticklabels():
        label.set_horizontalalignment('right')

However, there is no direct way to center the labels between ticks. To fake
this behavior, one can place a label on the minor ticks in between the major
ticks, and hide the major tick labels and minor ticks.

Here is an example that labels the months, centered between the ticks.


## r {lead}
Load some financial data; Google's stock price

## <module>#assign:r~2 {trail}
get the last 250 days

## <module>#call:ax.xaxis.set_minor_locator {lead}
16 is a slight approximation since months differ in number of days.

## <module>#call:ax.tick_params {lead}
Remove the tick lines

## <module>#for:label in ax.get_xticklabels(minor=True) {lead}
Align the minor tick label
