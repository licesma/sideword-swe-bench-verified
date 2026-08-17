---
style: plain
---

## <module> {doc}

Qt binding and backend selector.

The selection logic is as follows:
- if any of PyQt5, PySide2, PyQt4 or PySide have already been imported
  (checked in that order), use it;
- otherwise, if the QT_API environment variable (used by Enthought) is set, use
  it to determine which binding to use (but do not change the backend based on
  it; i.e. if the Qt5Agg backend is requested but QT_API is set to "pyqt4",
  then actually use Qt5 with PyQt5 or PySide2 (whichever can be imported);
- otherwise, use whatever the rcParams indicate.


## QT_API_PYQT {trail}
Use the old sip v1 API (Py3 defaults to v2).

## _ETS {lead}
Mapping of QT_API_ENV to requested binding.  ETS does not support PyQt4v1.
(https://github.com/enthought/pyface/blob/master/pyface/qt/__init__.py)

## <module>#if:"PyQt5.QtCore" in sys.modules {lead}
First, check if anything is already imported.

## <module>#if:"PyQt5.QtCore" in sys.modules/elif:rcParams["backend"] in ["Qt5Agg", "Qt5Cairo"] {lead}
Otherwise, check the QT_API environment variable (from Enthought).  This can
only override the binding, not the backend (in other words, we check that the
requested backend actually matches).

## <module>#if:"PyQt5.QtCore" in sys.modules/else {lead}
A non-Qt backend was selected but we still got there (possible, e.g., when
fully manually embedding Matplotlib in a Qt app without using pyplot).

## _setup_pyqt4._setup_pyqt4_internal#assign:_sip_apis {lead}
List of incompatible APIs:
http://pyqt.sourceforge.net/Docs/PyQt4/incompatible_apis.html

## _setup_pyqt4._setup_pyqt4_internal#if:__version__ < LooseVersion("4.6") {lead}
PyQt 4.6 introduced getSaveFileNameAndFilter:
https://riverbankcomputing.com/news/pyqt-46

## _setup_pyqt4#if:QT_API == QT_API_PYQTv2/elif:QT_API == QT_API_PYSIDE/if:__version_info__ < (1, 0, 3) {lead}
PySide 1.0.3 fixed the following:
https://srinikom.github.io/pyside-bz-archive/809.html

## <module>#if:QT_API in [QT_API_PYQT5, QT_API_PYSIDE2]/else {trail}
We should not get there.

## ETS {lead}
These globals are only defined for backcompatibility purposes.
