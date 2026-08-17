---
style: plain
---

## <module> {doc}

==================================
Multiple lines from a 2d DataArray
==================================


Use :py:func:`xarray.plot.line` on a 2d DataArray to plot selections as
multiple lines.

See :ref:`plotting.multiplelines` for more details.



## ds {lead}
Load the data

## air {trail}
to celsius

## <module>#assign:f, (ax1, ax2) {lead}
Prepare the figure

## isel_lats {lead}
Selected latitude indices

## <module>#call:air.isel(time=0, lat=isel_lats).plot.line {lead}
Temperature vs longitude plot - illustrates the "hue" kwarg

## <module>#call:air.isel(lon=30, lat=isel_lats).plot.line {lead}
Temperature vs time plot - illustrates the "x" and "add_legend" kwargs

## <module>#call:plt.tight_layout {lead}
Show
