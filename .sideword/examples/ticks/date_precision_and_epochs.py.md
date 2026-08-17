---
style: plain
---

## <module> {doc}

=========================
Date Precision and Epochs
=========================

Matplotlib can handle `.datetime` objects and `numpy.datetime64` objects using
a unit converter that recognizes these dates and converts them to floating
point numbers.

Before Matplotlib 3.3, the default for this conversion returns a float that was
days since "0000-12-31T00:00:00".  As of Matplotlib 3.3, the default is
days from "1970-01-01T00:00:00".  This allows more resolution for modern
dates.  "2020-01-01" with the old epoch converted to 730120, and a 64-bit
floating point number has a resolution of 2^{-52}, or approximately
14 microseconds, so microsecond precision was lost.  With the new default
epoch "2020-01-01" is 10957.0, so the achievable resolution is 0.21
microseconds.



## _reset_epoch_for_tutorial {doc}

    Users (and downstream libraries) should not use the private method of
    resetting the epoch.
    

## old_epoch {lead}
\############################################################################
Datetime
--------

Python `.datetime` objects have microsecond resolution, so with the
old default matplotlib dates could not round-trip full-resolution datetime
objects.

## <module>#call:_reset_epoch_for_tutorial~1 {trail}
Don't do this.  Just for this tutorial.

## <module>#call:mdates.set_epoch~1/arg:old_epoch {trail}
old epoch (pre MPL 3.3)

## <module>#assign:date1~2 {lead}
\############################################################################
Note this is only a round-off error, and there is no problem for
dates closer to the old epoch:

## <module>#try {lead}
\############################################################################
If a user wants to use modern dates at microsecond precision, they
can change the epoch using `.set_epoch`.  However, the epoch has to be
set before any date operations to prevent confusion between different
epochs. Trying to change the epoch later will raise a `RuntimeError`.

## <module>#try/call:mdates.set_epoch/arg:new_epoch {trail}
this is the new MPL 3.3 default.

## <module>#call:_reset_epoch_for_tutorial~2 {lead}
\############################################################################
For this tutorial, we reset the sentinel using a private method, but users
should just set the epoch once, if at all.

## <module>#call:_reset_epoch_for_tutorial~2 {trail}
Just being done for this tutorial.

## <module>#call:_reset_epoch_for_tutorial~3 {lead}
\############################################################################
datetime64
----------

`numpy.datetime64` objects have microsecond precision for a much larger
timespace than `.datetime` objects.  However, currently Matplotlib time is
only converted back to datetime objects, which have microsecond resolution,
and years that only span 0000 to 9999.

## <module>#call:_reset_epoch_for_tutorial~3 {trail}
Don't do this.  Just for this tutorial.

## <module>#call:_reset_epoch_for_tutorial~4 {lead}
\############################################################################
Plotting
--------

This all of course has an effect on plotting.  With the old default epoch
the times were rounded during the internal ``date2num`` conversion, leading
to jumps in the data:

## <module>#call:_reset_epoch_for_tutorial~4 {trail}
Don't do this.  Just for this tutorial.

## xold {lead}
simulate the plot being made using the old epoch

## <module>#call:_reset_epoch_for_tutorial~5 {lead}
resetting the Epoch so plots are comparable

## <module>#call:_reset_epoch_for_tutorial~5 {trail}
Don't do this.  Just for this tutorial.

## <module>#assign:fig, ax~2 {lead}
\############################################################################
For dates plotted using the more recent epoch, the plot is smooth:

## <module>#call:_reset_epoch_for_tutorial~6 {trail}
Don't do this.  Just for this tutorial.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.dates.num2date`
   - `matplotlib.dates.date2num`
   - `matplotlib.dates.set_epoch`
