---
style: plain
---

## <module> {doc}

========================
Composing Custom Legends
========================

Composing custom legends piece-by-piece.

.. note::

   For more information on creating and customizing legends, see the following
   pages:

   * :doc:`/tutorials/intermediate/legend_guide`
   * :doc:`/gallery/text_labels_and_annotations/legend_demo`

Sometimes you don't want a legend that is explicitly tied to data that
you have plotted. For example, say you have plotted 10 lines, but don't
want a legend item to show up for each one. If you simply plot the lines
and call ``ax.legend()``, you will get the following:


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#import:matplotlib.lines~1 {lead}
\#############################################################################
Note that one legend item per line was created.
In this case, we can compose a legend using Matplotlib objects that aren't
explicitly tied to the data that was plotted. For example:

## <module>#import:matplotlib.patches {lead}
\##############################################################################
There are many other Matplotlib objects that can be used in this way. In the
code below we've listed a few common ones.

## <module>#assign:fig, ax~3 {lead}
Create the figure
