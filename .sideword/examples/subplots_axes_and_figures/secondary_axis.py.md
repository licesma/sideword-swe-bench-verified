---
style: plain
---

## <module> {doc}

==============
Secondary Axis
==============

Sometimes we want a secondary axis on a plot, for instance to convert
radians to degrees on the same plot.  We can do this by making a child
axes with only one axis visible via `.axes.Axes.secondary_xaxis` and
`.axes.Axes.secondary_yaxis`.  This secondary axis can have a different scale
than the main axis by providing both a forward and an inverse conversion
function in a tuple to the *functions* keyword argument:


## <module>#assign:fig, ax~2 {lead}
\##########################################################################
Here is the case of converting from wavenumber to wavelength in a
log-log scale.

.. note::

  In this case, the xscale of the parent is logarithmic, so the child is
  made logarithmic as well.

## one_over {doc}
Vectorized 1/x, treating x==0 manually

## <module>#assign:inverse {lead}
the function "1/x" is its own inverse

## <module>#assign:fig, ax~3 {lead}
\##########################################################################
Sometime we want to relate the axes in a transform that is ad-hoc from
the data, and is derived empirically.  In that case we can set the
forward and inverse transforms functions to be linear interpolations from the
one data set to the other.

.. note::

  In order to properly handle the data margins, the mapping functions
  (``forward`` and ``inverse`` in this example) need to be defined beyond the
  nominal plot limits.

  In the specific case of the numpy linear interpolation, `numpy.interp`,
  this condition can be arbitrarily enforced by providing optional keyword
  arguments *left*, *right* such that values outside the data range are
  mapped well outside the plot limits.

## xnew {lead}
fake data set relating x coordinate to another data-derived coordinate.
xnew must be monotonic, so we sort...

## dates {lead}
\##########################################################################
A final example translates np.datetime64 to yearday on the x axis and
from Celsius to Fahrenheit on the y axis.  Note the addition of a
third y axis, and that it can be placed using a float for the
location argument

## date2yday {doc}
Convert matplotlib datenum to days since 2018-01-01.

## yday2date {doc}
Return a matplotlib datenum for *x* days after 2018-01-01.

## secax_y2 {lead}
use of a float for the position:

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.secondary_xaxis`
   - `matplotlib.axes.Axes.secondary_yaxis`
