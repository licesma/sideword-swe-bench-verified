---
style: plain
---

## <module> {doc}

===============
Embedding in Qt
===============

Simple Qt application embedding Matplotlib canvases.  This program will work
equally well using any Qt binding (PyQt6, PySide6, PyQt5, PySide2).  The
binding can be selected by setting the :envvar:`QT_API` environment variable to
the binding name, or by first importing it.


## ApplicationWindow.__init__#call:layout.addWidget~1 {lead}
Ideally one would use self.addToolBar here, but it is slightly
incompatible between PyQt6 and other bindings, so we just add the
toolbar as a plain widget instead.

## ApplicationWindow.__init__#assign:self._line, {lead}
Set up a Line2D.

## ApplicationWindow._update_canvas#call:self._line.set_data {lead}
Shift the sinusoid as a function of time.

## qapp {lead}
Check whether there is already a running QApplication (e.g., if running
from an IDE).
