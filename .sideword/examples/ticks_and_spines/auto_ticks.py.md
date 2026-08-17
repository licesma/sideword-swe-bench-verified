---
style: plain
---

## <module> {doc}

=================================
Automatically setting tick labels
=================================

Setting the behavior of tick auto-placement.

If you don't explicitly set tick positions / labels, Matplotlib will attempt
to choose them both automatically based on the displayed data and its limits.

By default, this attempts to choose tick positions that are distributed
along the axis:


## <module>#call:print {lead}
\###############################################################################
Sometimes choosing evenly-distributed ticks results in strange tick numbers.
If you'd like Matplotlib to keep ticks located at round numbers, you can
change this behavior with the following rcParams value:

## <module>#with:plt.rc_context({'axes.autolimit_mode': 'round_numbers'}) {lead}
Now change this value and see the results

## <module>#with:plt.rc_context({'axes.autolimit_mode': 'round_numbers', 'axes.xmargin': .8, 'axes.ymargin': .8}) {lead}
\###############################################################################
You can also alter the margins of the axes around the data by
with ``axes.(x,y)margin``:
