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


## testNames {lead}
GLOBAL CONSTANTS

## attach_ordinal {doc}
helper function to add ordinal string to integers

    1 -> 1st
    56 -> 56th
    

## attach_ordinal#if:v in {'11', '12', '13'} {lead}
special case early teens

## format_score {doc}

    Build up the score labels for the right Y-axis by first
    appending a carriage return to each string and then tacking on
    the appropriate meta information (i.e., 'laps' vs 'seconds'). We
    want the labels centered on the ticks, so if there is no meta
    info (like for pushups) then don't add the carriage return to
    the string
    

## plot_student_results#assign:fig, ax1 {lead}
 create the figure

## plot_student_results#call:ax1.axvline {lead}
Plot a solid vertical gridline to highlight the median position

## plot_student_results#assign:ax2 {lead}
Set the right-hand Y-axis ticks and labels

## plot_student_results#call:ax2.set_yticks {lead}
set the tick locations

## plot_student_results#call:ax2.set_ylim {lead}
make sure that the limits are set equally on both yaxis so the
ticks line up

## plot_student_results#call:ax2.set_yticklabels {lead}
set the tick labels

## plot_student_results#for:rect in rects {lead}
Lastly, write in the ranking inside each bar to aid in interpretation

## plot_student_results#for:rect in rects/assign:width {lead}
Rectangle widths are already integer-valued but are floating
type, so it helps to remove the trailing decimal point and 0 by
converting width to int type

## plot_student_results#for:rect in rects/if:width < 40 {lead}
The bars aren't wide enough to print the ranking inside

## plot_student_results#for:rect in rects/if:width < 40/assign:xloc {lead}
Shift the text to the right side of the right edge

## plot_student_results#for:rect in rects/if:width < 40/assign:clr {lead}
Black against white background

## plot_student_results#for:rect in rects/if:width < 40/else/assign:xloc {lead}
Shift the text to the left side of the right edge

## plot_student_results#for:rect in rects/if:width < 40/else/assign:clr {lead}
White on magenta

## plot_student_results#for:rect in rects/assign:yloc {lead}
Center the text vertically in the bar

## plot_student_results#assign:ax2.fmt_ydata {lead}
make the interactive mouse over give the bar title

## plot_student_results#return {lead}
return all of the artists created

## cohort_size {trail}
The number of other 2nd grade boys

## <module>#expr:matplotlib.axes.Axes.bar {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown
in this example:
