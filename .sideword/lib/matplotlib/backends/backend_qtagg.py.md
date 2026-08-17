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
        

## FigureCanvasQTAgg.paintEvent#call:self._draw_idle {trail}
Only does something if a draw is pending.

## FigureCanvasQTAgg.paintEvent#if:not hasattr(self, 'renderer') {lead}
If the canvas does not have a renderer, then give up and wait for
FigureCanvasAgg.draw(self) to be called.

## FigureCanvasQTAgg.paintEvent#try/assign:rect {lead}
See documentation of QRect: bottom() and right() are off
by 1, so use left() + width() and top() + height().

## FigureCanvasQTAgg.paintEvent#try/assign:width {lead}
scale rect dimensions using the screen dpi ratio to get
correct values for the Figure coordinates (rather than
QT5's coords)

## FigureCanvasQTAgg.paintEvent#try/assign:bottom {lead}
shift the "top" by the height of the image to get the
correct corner for our coordinate system

## FigureCanvasQTAgg.paintEvent#try/assign:right {lead}
same with the right side of the image

## FigureCanvasQTAgg.paintEvent#try/assign:bbox {lead}
create a buffer using the image bounding box

## FigureCanvasQTAgg.paintEvent#try/call:painter.eraseRect {lead}
clear the widget canvas

## FigureCanvasQTAgg.paintEvent#try/assign:origin {lead}
set origin using original QT coordinates

## FigureCanvasQTAgg.paintEvent#try/if:QT_API in ('PySide', 'PySide2') {lead}
Adjust the buf reference count to work around a memory
leak bug in QImage under PySide.
