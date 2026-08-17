---
style: plain
---

## <module> {doc}

=======================
Demo Text Rotation Mode
=======================

This example illustrates the effect of ``rotation_mode`` on the positioning
of rotated text.

Rotated `.Text`\s are created by passing the parameter ``rotation`` to
the constructor or the axes' method `~.axes.Axes.text`.

The actual positioning depends on the additional parameters
``horizontalalignment``, ``verticalalignment`` and ``rotation_mode``.
``rotation_mode`` determines the order of rotation and alignment:

- ``roation_mode='default'`` (or None) first rotates the text and then aligns
  the bounding box of the rotated text.
- ``roation_mode='anchor'`` aligns the unrotated text and then rotates the
  text around the point of alignment.



## test_rotation_mode#for:ha, ax in zip(ha_list, grid.axes_row[-1]) {lead}
labels and title

## test_rotation_mode#assign:texts {lead}
use a different text alignment in each axes

## test_rotation_mode#for:(va, ha), ax in zip([(x, y) for x in va_list for y in ha_list], grid)/for:axis in ax.axis.values() {lead}
prepare axes layout

## test_rotation_mode#for:(va, ha), ax in zip([(x, y) for x in va_list for y in ha_list], grid)/assign:tx {lead}
add text with rotation and alignment settings

## test_rotation_mode#if:mode == "default"~2/call:fig.canvas.draw {lead}
highlight bbox

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following method is shown in this example:
