---
style: plain
---

## <module> {doc}

==============================================
Some features of the histogram (hist) function
==============================================

In addition to the basic histogram, this demo shows a few optional features:

* Setting the number of data bins.
* The *density* parameter, which normalizes bin heights so that the integral of
  the histogram is 1. The resulting histogram is an approximation of the
  probability density function.

Selecting different bin counts and sizes can significantly affect the shape
of a histogram. The Astropy docs have a great section_ on how to select these
parameters.

.. _section: http://docs.astropy.org/en/stable/visualization/histogram.html


## mu {lead}
example data

## mu {trail}
mean of distribution

## sigma {trail}
standard deviation of distribution

## <module>#assign:n, bins, patches {lead}
the histogram of the data

## y {lead}
add a 'best fit' line

## <module>#call:fig.tight_layout {lead}
Tweak spacing to prevent clipping of ylabel

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.hist` / `matplotlib.pyplot.hist`
   - `matplotlib.axes.Axes.set_title`
   - `matplotlib.axes.Axes.set_xlabel`
   - `matplotlib.axes.Axes.set_ylabel`
