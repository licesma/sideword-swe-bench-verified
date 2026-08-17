---
style: plain
---

## <module> {doc}

===========
Legend Demo
===========

Plotting legends in Matplotlib.

There are many ways to create and customize legends in Matplotlib. Below
we'll show a few examples for how to do so.

First we'll show off how to make a legend for specific lines.


## <module>#assign:l1, {lead}
note that plot returns a list of lines.  The "l1, = plot" usage
extracts the first element of the list into l1 using tuple
unpacking.  So l1 is a Line2D instance, not a sequence of lines

## x {lead}
\##############################################################################
Next we'll demonstrate plotting more complex labels.

## <module>#for:n in range(1, 5) {lead}
Plot the lines y=x**n for n=1..4.

## <module>#call:ax1.plot~1 {lead}
Demonstrate some more complex labels.

## <module>#assign:fig, axes {lead}
\##############################################################################
Here we attach legends to more complex plots.

## <module>#assign:fig, (ax1, ax2) {lead}
\##############################################################################
Now we'll showcase legend entries with more than one legend key.

## p1 {lead}
First plot: two legend keys for a single entry

## <module>#assign:p3, {lead}
`plot` returns a list, but we want the handle - thus the comma on the left

## l {lead}
Assign two of the handles to the same legend entry by putting them in a tuple
and using a generic handler map (which would be used for any additional
tuples of handles like (p1, p3)).

## x_left {lead}
Second plot: plot two bar charts on top of each other and change the padding
between the legend keys

## <module>#assign:l~2 {lead}
Treat each legend entry differently by using specific `HandlerTuple`s

## HandlerDashedLines {lead}
\##############################################################################
Finally, it is also possible to write custom objects that define
how to stylize legends.

## HandlerDashedLines {doc}

    Custom Handler for LineCollection instances.
    

## HandlerDashedLines.create_artists#assign:numlines {lead}
figure out how many lines there are

## HandlerDashedLines.create_artists#assign:ydata {lead}
divide the vertical space where the lines will go
into equal parts based on the number of lines

## HandlerDashedLines.create_artists#for:i in range(numlines) {lead}
for each line, create the line at the proper location
and set the dash pattern

## HandlerDashedLines.create_artists#for:i in range(numlines)/try~1 {lead}
set color, dash pattern, and linewidth to that
of the lines in linecollection

## line {lead}
make proxy artists
make list of one line -- doesn't matter what the coordinates are

## lc {lead}
set up the proxy artist

## <module>#call:ax.legend~2 {lead}
create the legend
