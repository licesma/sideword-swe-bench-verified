---
style: plain
---

## <module> {doc}

=============
Custom Ticker
=============

The :mod:`matplotlib.ticker` module defines many preset tickers, but was
primarily designed for extensibility, i.e., to support user customized ticking.

In this example, a user defined function is used to format the ticks in
millions of dollars on the y axis.


## millions {doc}
The two arguments are the value and tick position.

## <module>#call:ax.yaxis.set_major_formatter {lead}
set_major_formatter internally creates a FuncFormatter from the callable.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axis.Axis.set_major_formatter`
