---
style: plain
---

## <module> {doc}

Qt binding and backend selector.

The selection logic is as follows:
- if any of PyQt6, PySide6, PyQt5, or PySide2 have already been
  imported (checked in that order), use it;
- otherwise, if the QT_API environment variable (used by Enthought) is set, use
  it to determine which binding to use;
- otherwise, use whatever the rcParams indicate.


## _ETS {lead}
Mapping of QT_API_ENV to requested binding.

## <module>#if:sys.modules.get("PyQt6.QtCore") {lead}
First, check if anything is already imported.

## <module>#if:sys.modules.get("PyQt6.QtCore")/elif:(mpl.rcParams._get_backend_or_none() or "").lower().startswith("qt5") {lead}
Otherwise, check the QT_API environment variable (from Enthought).  This can
only override the binding, not the backend (in other words, we check that the
requested backend actually matches).  Use _get_backend_or_none to avoid
triggering backend resolution (which can result in a partially but
incompletely imported backend_qt5).

## <module>#if:sys.modules.get("PyQt6.QtCore")/elif:QT_API_ENV is None {lead}
A non-Qt backend was selected but we still got there (possible, e.g., when
fully manually embedding Matplotlib in a Qt app without using pyplot).

## <module>#if:QT_API in [QT_API_PYQT6, QT_API_PYQT5, QT_API_PYSIDE6, QT_API_PYSIDE2]/elif:QT_API is None {trail}
See above re: dict.__getitem__.

## <module>#if:QT_API in [QT_API_PYQT6, QT_API_PYQT5, QT_API_PYSIDE6, QT_API_PYSIDE2]/else {trail}
We should not get there.

## <module>#if:sys.platform == 'darwin' and parse_version(platform.mac_ver()[0]) >= parse_version("10.16") and QtCore.QLibraryInfo.version().segments() <= [5, 15, 2] {lead}
Fixes issues with Big Sur
https://bugreports.qt.io/browse/QTBUG-87014, fixed in qt 5.15.2

## _to_int {lead}
PyQt6 enum compat helpers.

## _enum#return {lead}
foo.bar.Enum.Entry (PyQt6) <=> foo.bar.Entry (non-PyQt6).

## _exec {lead}
Backports.

## _exec#expr:obj.exec() if hasattr(obj, "exec") else obj.exec_() {lead}
exec on PyQt6, exec_ elsewhere.

## _devicePixelRatioF {doc}

    Return obj.devicePixelRatioF() with graceful fallback for older Qt.

    This can be replaced by the direct call when we require Qt>=5.6.
    

## _devicePixelRatioF#try~1/return {lead}
Not available on Qt<5.6

## _devicePixelRatioF#try~2/return {lead}
Not available on older Qt5.
self.devicePixelRatio() returns 0 in rare cases

## _setDevicePixelRatio {doc}

    Call obj.setDevicePixelRatio(val) with graceful fallback for older Qt.

    This can be replaced by the direct call when we require Qt>=5.6.
    

## _setDevicePixelRatio#if:hasattr(obj, 'setDevicePixelRatio')/call:obj.setDevicePixelRatio {lead}
Not available on older Qt5.

## _maybe_allow_interrupt {doc}

    This manager allows to terminate a plot by sending a SIGINT. It is
    necessary because the running Qt backend prevents Python interpreter to
    run and process signals (i.e., to raise KeyboardInterrupt exception). To
    solve this one needs to somehow wake up the interpreter and make it close
    the plot window. We do this by using the signal.set_wakeup_fd() function
    which organizes a write of the signal number into a socketpair connected
    to the QSocketNotifier (since it is part of the Qt backend, it can react
    to that write event). Afterwards, the Qt handler empties the socketpair
    by a recv() command to re-arm it (we need this if a signal different from
    SIGINT was caught by set_wakeup_fd() and we shall continue waiting). If
    the SIGINT was caught indeed, after exiting the on_signal() function the
    interpreter reacts to the SIGINT according to the handle() function which
    had been set up by a signal.signal() call: it causes the qt_object to
    exit by calling its quit() method. Finally, we call the old SIGINT
    handler with the same arguments that were given to our custom handle()
    handler.

    We do this only if the old handler for SIGINT was not None, which means
    that a non-python handler was installed, i.e. in Julia, and not SIG_IGN
    which means we should ignore the interrupts.
    

## _maybe_allow_interrupt#if:old_sigint_handler in (None, signal.SIG_IGN, signal.SIG_DFL)/else/call:rsock.setblocking {lead}
We do not actually care about this value other than running some
Python code to ensure that the interpreter has a chance to handle the
signal in Python land.  We also need to drain the socket because it
will be written to as part of the wakeup!  There are some cases where
this may fire too soon / more than once on Windows so we should be
forgiving about reading an empty socket.

## _maybe_allow_interrupt._may_clear_sock#decorator:sn.activated.connect {lead}
Clear the socket to re-arm the notifier.
