---
style: plain
---

## <module> {doc}

============================
Bachelor's degrees by gender
============================

A graph of multiple time series which demonstrates extensive custom
styling of plot frame, tick lines and labels, and line graph properties.

Also demonstrates the custom placement of text labels along the right edge
as an alternative to a conventional legend.

Note: The third-party mpl style dufte_ produces similar-looking plots with
less code.

.. _dufte: https://github.com/nschloe/dufte


## <module>#assign:fig, ax {lead}
You typically want your plot to be ~1.33x wider than tall. This plot
is a rare exception because of the number of lines being plotted on it.
Common sizes: (10, 7.5) and (12, 9)

## <module>#call:ax.set_prop_cycle {lead}
These are the colors that will be used in the plot

## <module>#call:ax.spines[:].set_visible {lead}
Remove the plot frame lines. They are unnecessary here.

## <module>#call:ax.xaxis.tick_bottom {lead}
Ensure that the axis ticks only show up on the bottom and left of the plot.
Ticks on the right and top of the plot are generally unnecessary.

## <module>#call:ax.set_xlim {lead}
Limit the range of the plot to only where the data is.
Avoid unnecessary whitespace.

## <module>#call:ax.set_xticks {lead}
Set a fixed location and format for ticks.

## <module>#call:ax.xaxis.set_major_formatter {lead}
Use automatic StrMethodFormatter creation

## <module>#call:ax.grid {lead}
Provide tick lines across the plot to help your viewers trace along
the axis ticks. Make sure that the lines are light and small so they
don't obscure the primary data lines.

## <module>#call:ax.tick_params {lead}
Remove the tick marks; they are unnecessary with the tick lines we just
plotted. Make sure your axis ticks are large enough to be easily read.
You don't want your viewers squinting to read your plot.

## majors {lead}
Now that the plot is prepared, it's time to actually plot the data!
Note that I plotted the majors in order of the highest % in the final year.

## column_rec_name {lead}
Plot each line separately with its own color.

## y_pos {lead}
Add a text label to the right end of every line. Most of the code below
is adding specific offsets y position because some labels overlapped.

## <module>#for:column in majors/call:ax.text {lead}
Again, make sure that all labels are large enough to be easily read
by the viewer.

## <module>#call:fig.suptitle {lead~1}
Make the title big enough so it spans the entire plot, but don't make it
so big that it requires two lines to show.

## <module>#call:fig.suptitle {lead~2}
Note that if the title is descriptive enough, it is unnecessary to include
axis labels; they are self-evident, in this plot's case.

## <module>#call:plt.show {lead}
Finally, save the figure as a PNG.
You can also save it as a PDF, JPEG, etc.
Just change the file extension in this call.
fig.savefig('percent-bachelors-degrees-women-usa.png', bbox_inches='tight')

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.pyplot.subplots`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.axis.Axis.set_major_formatter`
   - `matplotlib.axis.XAxis.tick_bottom`
   - `matplotlib.axis.YAxis.tick_left`
   - `matplotlib.artist.Artist.set_visible`
   - `matplotlib.ticker.StrMethodFormatter`
