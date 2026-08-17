---
style: plain
---

## <module> {doc}

====================================
Automatically setting tick positions
====================================

Setting the behavior of tick auto-placement.

By default, Matplotlib will choose the number of ticks and tick positions so
that there is a reasonable number of ticks on the axis and they are located
at "round" numbers.

As a result, there may be no ticks on the edges of the plot.


## <module>#assign:plt.rcParams['axes.autolimit_mode'] {lead}
\##############################################################################
If you want to keep ticks at round numbers, and also have ticks at the edges
you can switch :rc:`axes.autolimit_mode` to 'round_numbers'. This expands the
axis limits to the next round number.

## <module>#assign:fig, ax~2 {lead}
Note: The limits are calculated at draw-time. Therefore, when using
:rc:`axes.autolimit_mode` in a context manager, it is important that
the ``show()`` command is within the context.

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
The round numbers autolimit_mode is still respected if you set an additional
margin around the data using `.Axes.set_xmargin` / `.Axes.set_ymargin`:
