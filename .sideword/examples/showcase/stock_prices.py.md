---
style: plain
---

## <module> {doc}

==========================
Stock prices over 32 years
==========================

.. redirect-from:: /gallery/showcase/bachelors_degrees_by_gender

A graph of multiple time series that demonstrates custom styling of plot frame,
tick lines, tick labels, and line graph properties. It also uses custom
placement of text labels along the right edge as an alternative to a
conventional legend.

Note: The third-party mpl style dufte_ produces similar-looking plots with less
code.

.. _dufte: https://github.com/nschloe/dufte


## <module>#call:ax.set_prop_cycle {lead}
These are the colors that will be used in the plot

## y_offsets {lead}
Manually adjust the label positions vertically (units are points = 1/72 inch)

## good {lead}
Plot each line separately with its own color.
don't include any data with NaN.

## y_pos {lead}
Add a text label to the right end of every line. Most of the code below
is adding specific offsets y position because some labels overlapped.

## offset {lead}
Use an offset transform, in points, for any text that needs to be nudged
up or down.

## <module>#for:nn, column in enumerate(stocks_ticker)/call:ax.text {lead}
Again, make sure that all labels are large enough to be easily read
by the viewer.

## <module>#call:ax.spines[:].set_visible {lead}
Remove the plot frame lines. They are unnecessary here.

## <module>#call:ax.xaxis.tick_bottom {lead}
Ensure that the axis ticks only show up on the bottom and left of the plot.
Ticks on the right and top of the plot are generally unnecessary.

## <module>#call:ax.grid {lead}
Provide tick lines across the plot to help your viewers trace along
the axis ticks. Make sure that the lines are light and small so they
don't obscure the primary data lines.

## <module>#call:ax.tick_params {lead}
Remove the tick marks; they are unnecessary with the tick lines we just
plotted. Make sure your axis ticks are large enough to be easily read.
You don't want your viewers squinting to read your plot.

## <module>#call:plt.show {lead}
Finally, save the figure as a PNG.
You can also save it as a PDF, JPEG, etc.
Just change the file extension in this call.
fig.savefig('stock-prices.png', bbox_inches='tight')

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.pyplot.subplots`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.axis.XAxis.tick_bottom`
   - `matplotlib.axis.YAxis.tick_left`
   - `matplotlib.artist.Artist.set_visible`
