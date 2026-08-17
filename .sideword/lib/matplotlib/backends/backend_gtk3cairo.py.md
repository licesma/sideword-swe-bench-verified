---
style: plain
---

## FigureCanvasGTK3Cairo._renderer_init {doc}
Use cairo renderer.

## FigureCanvasGTK3Cairo.on_draw_event {doc}
GtkDrawable draw event.

## FigureCanvasGTK3Cairo.on_draw_event#call:self._renderer.set_context {lead}
toolbar = self.toolbar
if toolbar:
    toolbar.set_cursor(cursors.WAIT)

## FigureCanvasGTK3Cairo.on_draw_event#return {lead}
if toolbar:
    toolbar.set_cursor(toolbar._lastCursor)

## FigureCanvasGTK3Cairo.on_draw_event#return {trail}
finish event propagation?
