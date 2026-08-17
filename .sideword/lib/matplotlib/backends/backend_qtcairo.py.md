---
style: plain
---

## FigureCanvasQTCairo.paintEvent#if:QT_API == "PySide2" and QtCore.__version_info__ < (5, 12) {lead}
Adjust the buf reference count to work around a memory leak bug in
QImage under PySide.
