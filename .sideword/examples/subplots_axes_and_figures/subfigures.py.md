---
style: plain
---

## <module> {doc}

=================
Figure subfigures
=================

Sometimes it is desirable to have a figure with two different layouts in it.
This can be achieved with
:doc:`nested gridspecs</gallery/subplots_axes_and_figures/gridspec_nested>`,
but having a virtual figure with its own artists is helpful, so
Matplotlib also has "subfigures", accessed by calling
`matplotlib.figure.Figure.add_subfigure` in a way that is analogous to
`matplotlib.figure.Figure.add_subplot`, or
`matplotlib.figure.Figure.subfigures` to make an array of subfigures.  Note
that subfigures can also have their own child subfigures.

.. note::
    ``subfigure`` is new in v3.4, and the API is still provisional.



## fig {lead}
gridspec inside gridspec

## <module>#assign:fig, axs {lead}
\#############################################################################
It is possible to mix subplots and subfigures using
`matplotlib.figure.Figure.add_subfigure`.  This requires getting
the gridspec that the subplots are laid out on.

## <module>#for:a in axs[:, 0] {lead}
clear the left column for the subfigure:

## <module>#for:a in axs[:, 1:].flat {lead}
plot data in remaining axes:

## subfig {lead}
make the subfigure in the empty gridspec slots:

## <module>#assign:fig~2 {lead}
\#############################################################################
Subfigures can have different widths and heights.  This is exactly the
same example as the first example, but *width_ratios* has been changed:

## <module>#assign:fig~3 {lead}
\#############################################################################
Subfigures can be also be nested:
