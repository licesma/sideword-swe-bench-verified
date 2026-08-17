---
style: plain
---

## <module> {doc}

=========================================
prop_cycle property markevery in rcParams
=========================================

This example demonstrates a working solution to issue #8576, providing full
support of the markevery property for axes.prop_cycle assignments through
rcParams. Makes use of the same list of markevery cases from the
:doc:`markevery demo
</gallery/lines_bars_and_markers/markevery_demo>`.

Renders a plot with shifted-sine curves along each column with
a unique markevery value for each sine curve.


## cases {lead}
Define a list of markevery cases and color cases to plot

## <module>#assign:mpl.rcParams['axes.prop_cycle'] {lead}
Configure rcParams axes.prop_cycle to simultaneously cycle cases and colors.

## x {lead}
Create data points and offsets

## fig {lead}
Set the plot curve with markers and a title
