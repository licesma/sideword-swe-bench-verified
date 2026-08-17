---
style: plain
---

## <module> {doc}

=========================================================
Demo of the histogram (hist) function with a few features
=========================================================

In addition to the basic histogram, this demo shows a few optional features:

* Setting the number of data bins.
* The ``normed`` flag, which normalizes bin heights so that the integral of
  the histogram is 1. The resulting histogram is an approximation of the
  probability density function.
* Setting the face color of the bars.
* Setting the opacity (alpha value).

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

## <module>#expr:matplotlib.axes.Axes.hist {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
