---
style: plain
---

## <module> {doc}

======================
Inches and Centimeters
======================

The example illustrates the ability to override default x and y units (ax1) to
inches and centimeters using the *xunits* and *yunits* parameters for the
`~.axes.Axes.plot` function. Note that conversions are applied to get numbers
to correct units.

.. only:: builder_html

   This example requires :download:`basic_units.py <basic_units.py>`



## <module>#call:axs[1, 0].set_xlim/item:1 {trail}
scalars are interpreted in current units

## <module>#call:axs[1, 1].set_xlim/item:1~1 {trail}
cm are converted to inches
