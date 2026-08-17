---
style: plain
---

## <module> {doc}

======
Slider
======

In this example, sliders are used to control the frequency and amplitude of
a sine wave.

See :doc:`/gallery/widgets/slider_snap_demo` for an example of having
the ``Slider`` snap to discrete values.

See :doc:`/gallery/widgets/range_slider` for an example of using
a ``RangeSlider`` to define a range of values.


## f {lead}
The parametrized function to be plotted

## init_amplitude {lead}
Define initial parameters

## <module>#assign:fig, ax {lead}
Create the figure and the line that we will manipulate

## <module>#call:fig.subplots_adjust {lead}
adjust the main plot to make room for the sliders

## axfreq {lead}
Make a horizontal slider to control the frequency.

## axamp {lead}
Make a vertically oriented slider to control the amplitude

## update {lead}
The function to be called anytime a slider's value changes

## <module>#call:freq_slider.on_changed {lead}
register the update function with each slider

## resetax {lead}
Create a `matplotlib.widgets.Button` to reset the sliders to initial values.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.widgets.Button`
   - `matplotlib.widgets.Slider`
