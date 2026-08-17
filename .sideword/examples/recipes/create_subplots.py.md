---
style: plain
---

## <module> {doc}

Easily creating subplots
========================

In early versions of matplotlib, if you wanted to use the pythonic API
and create a figure instance and from that create a grid of subplots,
possibly with shared axes, it involved a fair amount of boilerplate
code.  e.g.


## fig {lead}
old style

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead~1}
\##############################################################################
Fernando Perez has provided a nice top level method to create in
:func:`~matplotlib.pyplots.subplots` (note the "s" at the end)
everything at once, and turn on x and y sharing for the whole bunch.
You can either unpack the axes individually...

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead~2}
new style method 1; unpack the axes

## <module>#assign:fig, axs {lead~1}
\##############################################################################
or get them back as a numrows x numcolumns object array which supports
numpy indexing

## <module>#assign:fig, axs {lead~2}
new style method 2; use an axes array
