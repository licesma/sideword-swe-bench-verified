---
style: plain
---

## <module> {doc}

==================
Labelling subplots
==================

Labelling subplots is relatively straightforward, and varies,
so Matplotlib does not have a general method for doing this.

Simplest is putting the label inside the axes.  Note, here
we use `.pyplot.subplot_mosaic`, and use the subplot labels
as keys for the subplots, which is a nice convenience.  However,
the same method works with `.pyplot.subplots` or keys that are
different than what you want to label the subplot with.


## trans {lead}
label physical distance in and down:

## <module>#assign:fig, axs~2 {lead}
\#############################################################################
We may prefer the labels outside the axes, but still aligned
with each other, in which case we use a slightly different transform:

## <module>#for:label, ax in axs.items()~2/assign:trans {lead}
label physical distance to the left and up:

## <module>#assign:fig, axs~3 {lead}
\#############################################################################
If we want it aligned with the title, either incorporate in the title or
use the *loc* keyword argument:

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.figure.Figure.subplot_mosaic` /
     `matplotlib.pyplot.subplot_mosaic`
   - `matplotlib.axes.Axes.set_title`
   - `matplotlib.axes.Axes.text`
   - `matplotlib.transforms.ScaledTranslation`
