---
style: plain
---

## <module> {doc}

===================================
Percentiles as horizontal bar chart
===================================

Bar charts are useful for visualizing counts, or summary statistics
with error bars. Also see the :doc:`/gallery/lines_bars_and_markers/barchart`
or the :doc:`/gallery/lines_bars_and_markers/barh` example for simpler versions
of those features.

This example comes from an application in which grade school gym
teachers wanted to be able to show parents how their child did across
a handful of fitness tests, and importantly, relative to how other
children did. To extract the plotting code for demo purposes, we'll
just make up some data for little Johnny Doe.


## to_ordinal {doc}
Convert an integer to an ordinal string, e.g. 2 -> '2nd'.

## to_ordinal#if:v in {'11', '12', '13'} {lead}
special case early teens

## format_score {doc}

    Create score labels for the right y-axis as the test name followed by the
    measurement unit (if any), split over two lines.
    

## plot_student_results#assign:large_percentiles {lead}
Partition the percentile values to be able to draw large numbers in
white within the bar, and small numbers in black outside the bar.

## plot_student_results#call:ax1.axvline/arg:50 {trail}
median position

## plot_student_results#assign:ax2 {lead}
Set the right-hand Y-axis ticks and labels

## plot_student_results#call:ax2.set_ylim {lead}
Set equal limits on both yaxis so that the ticks line up

## plot_student_results#call:ax2.set_yticks {lead}
Set the tick locations and labels

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.bar` / `matplotlib.pyplot.bar`
   - `matplotlib.axes.Axes.bar_label` / `matplotlib.pyplot.bar_label`
   - `matplotlib.axes.Axes.twinx` / `matplotlib.pyplot.twinx`
