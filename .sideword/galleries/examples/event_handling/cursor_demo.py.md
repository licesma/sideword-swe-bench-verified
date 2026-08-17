---
style: plain
---

## <module> {doc}

=================
Cross-hair cursor
=================

This example adds a cross-hair as a data cursor.  The cross-hair is
implemented as regular line objects that are updated on mouse move.

We show three implementations:

1) A simple cursor implementation that redraws the figure on every mouse move.
   This is a bit slow, and you may notice some lag of the cross-hair movement.
2) A cursor that uses blitting for speedup of the rendering.
3) A cursor that snaps to data points.

Faster cursoring is possible using native GUI drawing, as in
:doc:`/gallery/user_interfaces/wxcursor_demo_sgskip`.

The mpldatacursor__ and mplcursors__ third-party packages can be used to
achieve a similar effect.

__ https://github.com/joferkington/mpldatacursor
__ https://github.com/anntzer/mplcursors

.. redirect-from:: /gallery/misc/cursor_demo


## Cursor {doc}

    A cross hair cursor.
    

## Cursor.text {lead}
text location in axes coordinates

## Cursor.on_mouse_move#if:not event.inaxes/else/call:self.horizontal_line.set_ydata {lead}
update the line positions

## t {lead}
Simulate a mouse move to (0.5, 0.5), needed for online docs

## BlittedCursor {lead}
Faster redrawing using blitting
"""""""""""""""""""""""""""""""
This technique stores the rendered plot as a background image. Only the
changed artists (cross-hair lines and text) are rendered anew. They are
combined with the background using blitting.

This technique is significantly faster. It requires a bit more setup because
the background has to be stored without the cross-hair lines (see
``create_new_background()``). Additionally, a new background has to be
created whenever the figure changes. This is achieved by connecting to the
``'draw_event'``.

## BlittedCursor {doc}

    A cross-hair cursor using blitting for faster redraw.
    

## BlittedCursor.text {lead}
text location in axes coordinates

## BlittedCursor.create_new_background#if:self._creating_background/return {lead}
discard calls triggered from within this function

## BlittedCursor.on_mouse_move#if:not event.inaxes/else/assign:x, y {lead}
update the line positions

## <module>#assign:t~2 {lead}
Simulate a mouse move to (0.5, 0.5), needed for online docs

## SnappingCursor {lead}
Snapping to data points
"""""""""""""""""""""""
The following cursor snaps its position to the data points of a `.Line2D`
object.

To save unnecessary redraws, the index of the last indicated data point is
saved in ``self._last_index``. A redraw is only triggered when the mouse
moves far enough so that another data point must be selected. This reduces
the lag due to many redraws. Of course, blitting could still be added on top
for additional speedup.

## SnappingCursor {doc}

    A cross-hair cursor that snaps to the data point of a line, which is
    closest to the *x* position of the cursor.

    For simplicity, this assumes that *x* values of the data are sorted.
    

## SnappingCursor.text {lead}
text location in axes coords

## SnappingCursor.on_mouse_move#if:not event.inaxes/else/if:index == self._last_index/return {trail}
still on the same data point. Nothing to do.

## SnappingCursor.on_mouse_move#if:not event.inaxes/else/call:self.horizontal_line.set_ydata {lead}
update the line positions

## <module>#assign:t~3 {lead}
Simulate a mouse move to (0.5, 0.5), needed for online docs
