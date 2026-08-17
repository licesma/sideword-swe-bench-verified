---
style: plain
---

## <module> {doc}

==============
Secondary Axis
==============

Sometimes we want as secondary axis on a plot, for instance to convert
radians to degrees on the same plot.  We can do this by making a child
axes with only one axis visible via `.Axes.axes.secondary_xaxis` and
`.Axes.axes.secondary_yaxis`.  This secondary axis can have a different scale
than the main axis by providing both a forward and an inverse conversion
function in a tuple to the ``functions`` kwarg:


## <module>#assign:fig, ax~2 {lead}
\##########################################################################
Here is the case of converting from wavenumber to wavelength in a
log-log scale.

.. note ::

  In this case, the xscale of the parent is logarithmic, so the child is
  made logarithmic as well.

## <module>#assign:fig, ax~3 {lead}
\##########################################################################
Sometime we want to relate the axes in a transform that is ad-hoc from
the data, and is derived empirically.  In that case we can set the
forward and inverse transforms functions to be linear interpolations from the
one data set to the other.

## xnew {lead}
fake data set relating x co-ordinate to another data-derived co-ordinate.
xnew must be monotonic, so we sort...

## dates {lead}
\##########################################################################
A final example translates np.datetime64 to yearday on the x axis and
from Celsius to Farenheit on the y axis:

## date2yday {doc}

    x is in matplotlib datenums, so they are floats.
    

## yday2date {doc}

    return a matplotlib datenum (x is days since start of year)
    

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions and methods is shown in this example:
