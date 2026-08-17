---
style: numpy
---

## SubplotBase {doc}

    Base class for subplots, which are :class:`Axes` instances with
    additional methods to facilitate generating and manipulating a set
    of :class:`Axes` within a figure.
    

## SubplotBase.__init__ {doc}

        Parameters
        ----------
        fig : `matplotlib.figure.Figure`

        *args : tuple (*nrows*, *ncols*, *index*) or int
            The array of subplots in the figure has dimensions ``(nrows,
            ncols)``, and *index* is the index of the subplot being created.
            *index* starts at 1 in the upper left corner and increases to the
            right.

            If *nrows*, *ncols*, and *index* are all single digit numbers, then
            *args* can be passed as a single 3-digit number (e.g. 234 for
            (2, 3, 4)).

        **kwargs
            Keyword arguments are passed to the Axes (sub)class constructor.
        

## SubplotBase.__init__#call:self._axes_class.__init__ {lead}
_axes_class is set in the subplot_class_factory

## SubplotBase.__init__#call:self.set_subplotspec {lead}
This will also update the axes position.

## SubplotBase.get_subplotspec {doc}
Return the `.SubplotSpec` instance associated with the subplot.

## SubplotBase.set_subplotspec {doc}
Set the `.SubplotSpec`. instance associated with the subplot.

## SubplotBase.get_gridspec {doc}
Return the `.GridSpec` instance associated with the subplot.

## SubplotBase.label_outer {doc}

        Only show "outer" labels and tick labels.

        x-labels are only kept for subplots on the last row (or first row, if
        labels are on the top side); y-labels only for subplots on the first
        column (or last column, if labels are on the right side).
        

## SubplotBase._label_outer_xaxis#if:check_patch and not isinstance(self.patch, mpl.patches.Rectangle) {lead}
see documentation in label_outer.

## SubplotBase._label_outer_xaxis#if:not ss.is_first_row() {trail}
Remove top label/ticklabels/offsettext.

## SubplotBase._label_outer_xaxis#if:not ss.is_last_row() {trail}
Remove bottom label/ticklabels/offsettext.

## SubplotBase._label_outer_yaxis#if:check_patch and not isinstance(self.patch, mpl.patches.Rectangle) {lead}
see documentation in label_outer.

## SubplotBase._label_outer_yaxis#if:not ss.is_first_col() {trail}
Remove left label/ticklabels/offsettext.

## SubplotBase._label_outer_yaxis#if:not ss.is_last_col() {trail}
Remove right label/ticklabels/offsettext.

## SubplotBase._make_twin_axes {doc}
Make a twinx axes of self. This is used for twinx and twiny.

## SubplotBase._make_twin_axes#if:'sharex' in kwargs and 'sharey' in kwargs/if:kwargs["sharex"] is not self and kwargs["sharey"] is not self {lead}
The following line is added in v2.2 to avoid breaking Seaborn,
which currently uses this internal API.

## Subplot#arg:Axes {trail}
Provided for backward compatibility.
