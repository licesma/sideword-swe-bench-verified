---
style: plain
---

## <module> {doc}

===============================================
Programmatically controlling subplot adjustment
===============================================

.. note::

    This example is primarily intended to show some advanced concepts in
    Matplotlib.

    If you are only looking for having enough space for your labels, it is
    almost always simpler and good enough to either set the subplot parameters
    manually using `.Figure.subplots_adjust`, or use one of the automatic
    layout mechanisms
    (:doc:`/tutorials/intermediate/constrainedlayout_guide` or
    :doc:`/tutorials/intermediate/tight_layout_guide`).

This example describes a user-defined way to read out Artist sizes and
set the subplot parameters accordingly. Its main purpose is to illustrate
some advanced concepts like reading out text positions, working with
bounding boxes and transforms and using
:ref:`events <event-handling-tutorial>`. But it can also serve as a starting
point if you want to automate the layouting and need more flexibility than
tight layout and constrained layout.

Below, we collect the bounding boxes of all y-labels and move the left border
of the subplot to the right so that it leaves enough room for the union of all
the bounding boxes.

There's one catch with calculating text bounding boxes:
Querying the text bounding boxes (`.Text.get_window_extent`) needs a
renderer (`.RendererBase` instance), to calculate the text size. This renderer
is only available after the figure has been drawn (`.Figure.draw`).

A solution to this is putting the adjustment logic in a draw callback.
This function is executed after the figure has been drawn. It can now check
if the subplot leaves enough room for the text. If not, the subplot parameters
are updated and second draw is triggered.

.. redirect-from:: /gallery/pyplots/auto_subplots_adjust


## on_draw#for:label in ax.get_yticklabels()/assign:bbox_px {lead}
Bounding box in pixels

## on_draw#for:label in ax.get_yticklabels()/assign:bbox_fig {lead}
Transform to relative figure coordinates. This is the inverse of
transFigure.

## on_draw#assign:bbox {lead}
the bbox that bounds all the bboxes, again in relative figure coords

## on_draw#if:fig.subplotpars.left < bbox.width/call:fig.subplots_adjust {lead}
Move the subplot left edge more to the right

## on_draw#if:fig.subplotpars.left < bbox.width/call:fig.subplots_adjust/arg:left {trail}
pad a little

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.artist.Artist.get_window_extent`
   - `matplotlib.transforms.Bbox`
   - `matplotlib.transforms.BboxBase.transformed`
   - `matplotlib.transforms.BboxBase.union`
   - `matplotlib.transforms.Transform.inverted`
   - `matplotlib.figure.Figure.subplots_adjust`
   - `matplotlib.figure.SubplotParams`
   - `matplotlib.backend_bases.FigureCanvasBase.mpl_connect`
