---
style: plain
---

## <module> {doc}

===================
Styling with cycler
===================

Demo of custom property-cycle settings to control colors and other style
properties for multi-line plots.

This example demonstrates two different APIs:

1. Setting the default :doc:`rc parameter</tutorials/introductory/customizing>`
   specifying the property cycle. This affects all subsequent axes (but not
   axes already created).
2. Setting the property cycle for a single pair of axes.


## yy {lead}
Create array with shifted-sine curve along each column

## <module>#call:plt.rc~1 {lead}
1. Setting prop cycle on default rc parameter

## <module>#call:ax1.set_prop_cycle {lead}
2. Define prop cycle for single set of axes
   For the most general use-case, you can provide a cycler to
   `.set_prop_cycle`.
   Here, we use the convenient shortcut that we can alternatively pass
   one or more properties as keyword arguments. This creates and sets
   a cycler iterating simultaneously over all properties.

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
