---
style: plain
---

## <module> {doc}

=================
Title positioning
=================

Matplotlib can display plot titles centered, flush with the left side of
a set of axes, and flush with the right side of a set of axes.



## <module>#assign:fig, axs~1 {lead}
\##########################################################################
The vertical position is automatically chosen to avoid decorations
(i.e. labels and ticks) on the topmost x-axis:

## <module>#assign:fig, axs~2 {lead}
\##########################################################################
Automatic positioning can be turned off by manually specifying the *y*
keyword argument for the title or setting :rc:`axes.titley` in the rcParams.

## <module>#assign:plt.rcParams['axes.titley'] {trail}
y is in axes-relative coordinates.

## <module>#assign:plt.rcParams['axes.titlepad'] {trail}
pad is in points...
