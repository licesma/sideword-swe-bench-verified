---
style: plain
---

## <module> {doc}

===========
Zorder Demo
===========

The default drawing order for axes is patches, lines, text.  This
order is determined by the zorder attribute.  The following defaults
are set

=======================    =======
Artist                     Z-order
=======================    =======
Patch / PatchCollection    1
Line2D / LineCollection    2
Text                       3
=======================    =======

You can change the order for individual artists by setting the zorder.  Any
individual plot() call can set a value for the zorder of that particular item.

In the fist subplot below, the lines are drawn above the patch
collection from the scatter, which is the default.

In the subplot below, the order is reversed.

The second figure shows how to control the zorder of individual lines.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#call:plt.figure~1 {lead}
\##############################################################################
Lines on top of scatter

## <module>#call:plt.subplot~2 {lead}
Scatter plot on top of lines

## <module>#assign:x~2 {lead}
\##############################################################################
A new figure, with individually ordered items

## <module>#call:plt.plot~3/arg:np.sin(x)/arg:x {trail}
on top

## <module>#call:plt.plot~4/arg:np.sin(1.1*x)/arg:1.1*x {trail}
bottom

## <module>#call:l.set_zorder/arg:20 {trail}
put the legend on top
