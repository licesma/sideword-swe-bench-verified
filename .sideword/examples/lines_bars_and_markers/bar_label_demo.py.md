---
style: plain
---

## <module> {doc}

==============
Bar Label Demo
==============

This example shows how to use the `~.Axes.bar_label` helper function
to create bar chart labels.

See also the :doc:`grouped bar
</gallery/lines_bars_and_markers/barchart>`,
:doc:`stacked bar
</gallery/lines_bars_and_markers/bar_stacked>` and
:doc:`horizontal bar chart
</gallery/lines_bars_and_markers/barh>` examples.


## species {lead}
\##############################################################################
data from https://allisonhorst.github.io/palmerpenguins/

## width {trail}
the width of the bars: can also be len(x) sequence

## <module>#call:np.random.seed {lead~1}
\##############################################################################
Horizontal bar chart

## <module>#call:np.random.seed {lead~2}
Fixing random state for reproducibility

## people {lead}
Example data

## <module>#call:ax.invert_yaxis~1 {trail}
labels read top-to-bottom

## <module>#call:ax.bar_label~1 {lead}
Label with specially formatted floats

## <module>#call:ax.set_xlim~1/arg:right {trail}
adjust xlim to fit labels

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
Some of the more advanced things that one can do with bar labels

## <module>#call:ax.invert_yaxis~2 {trail}
labels read top-to-bottom

## <module>#call:ax.bar_label~2 {lead}
Label with given captions, custom padding and annotate options

## fruit_names {lead}
\##############################################################################
Bar labels using {}-style format string

## animal_names {lead}
\##############################################################################
Bar labels using a callable

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.bar` / `matplotlib.pyplot.bar`
   - `matplotlib.axes.Axes.barh` / `matplotlib.pyplot.barh`
   - `matplotlib.axes.Axes.bar_label` / `matplotlib.pyplot.bar_label`
