---
style: plain
---

## <module> {doc}

Render to qt from agg.


## FigureCanvasQTAgg.__init__#call:super().__init__ {lead}
Must pass 'figure' as kwarg to Qt base class.

## FigureCanvasQTAgg.paintEvent {doc}
Copy the image from the Agg canvas to the qt.drawable.

        In Qt, all drawing should be done inside of here when a widget is
        shown onscreen.
        

## FigureCanvasQTAgg.paintEvent#if:self._update_dpi()/return {lead}
The dpi update triggered its own paintEvent.

## FigureCanvasQTAgg.paintEvent#call:self._draw_idle {trail}
Only does something if a draw is pending.

## FigureCanvasQTAgg.paintEvent#if:not hasattr(self, 'renderer') {lead}
If the canvas does not have a renderer, then give up and wait for
FigureCanvasAgg.draw(self) to be called.

## FigureCanvasQTAgg.paintEvent#assign:bbox {lead}
See documentation of QRect: bottom() and right() are off by 1, so use
left() + width() and top() + height().

## FigureCanvasQTAgg.paintEvent#call:painter.eraseRect {lead}
clear the widget canvas

## FigureCanvasQTAgg.paintEvent#if:hasattr(qimage, 'setDevicePixelRatio')/call:qimage.setDevicePixelRatio {lead}
Not available on Qt4 or some older Qt5.

## FigureCanvasQTAgg.paintEvent#if:QT_API in ('PySide', 'PySide2') {lead}
Adjust the buf reference count to work around a memory
leak bug in QImage under PySide on Python 3.

## FigureCanvasQTAgg.blit {doc}
Blit the region in bbox.
        

## FigureCanvasQTAgg.blit#if:bbox is None and self.figure {lead}
If bbox is None, blit the entire canvas. Otherwise
blit only the area defined by the bbox.

## FigureCanvasQTAgg.blit#assign:l, b, w, h {lead}
repaint uses logical pixels, not physical pixels like the renderer.
