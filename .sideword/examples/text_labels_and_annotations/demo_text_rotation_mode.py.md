---
style: plain
---

## <module> {doc}

==================
Text Rotation Mode
==================

This example illustrates the effect of ``rotation_mode`` on the positioning
of rotated text.

Rotated `.Text`\s are created by passing the parameter ``rotation`` to
the constructor or the axes' method `~.axes.Axes.text`.

The actual positioning depends on the additional parameters
``horizontalalignment``, ``verticalalignment`` and ``rotation_mode``.
``rotation_mode`` determines the order of rotation and alignment:

- ``rotation_mode='default'`` (or None) first rotates the text and then aligns
  the bounding box of the rotated text.
- ``rotation_mode='anchor'`` aligns the unrotated text and then rotates the
  text around the point of alignment.


## test_rotation_mode#for:i in range(len(va_list))/for:j in range(len(ha_list))/if:(i, j) == (0, 0)/continue {trail}
Already set.

## test_rotation_mode#for:ha, ax in zip(ha_list, axs[-1, :]) {lead}
labels and title

## test_rotation_mode#for:i, va in enumerate(va_list) {lead}
use a different text alignment in each axes

## test_rotation_mode#for:i, va in enumerate(va_list)/for:j, ha in enumerate(ha_list)/call:ax.set {lead}
prepare axes layout

## test_rotation_mode#for:i, va in enumerate(va_list)/for:j, ha in enumerate(ha_list)/assign:tx {lead}
add text with rotation and alignment settings

## test_rotation_mode#if:mode == "default"/call:fig.canvas.draw {lead}
highlight bbox

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.text` / `matplotlib.pyplot.text`
