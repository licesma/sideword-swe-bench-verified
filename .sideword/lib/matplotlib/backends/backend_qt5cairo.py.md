---
style: plain
---

## FigureCanvasQTCairo.__init__#call:self._renderer.set_width_height/arg:-1~1 {trail}
Invalid values.

## FigureCanvasQTCairo.paintEvent#if:QT_API == 'PySide' {lead}
Adjust the buf reference count to work around a memory leak bug in
QImage under PySide on Python 3.

## FigureCanvasQTCairo.paintEvent#if:hasattr(qimage, 'setDevicePixelRatio')/call:qimage.setDevicePixelRatio {lead}
Not available on Qt4 or some older Qt5.
