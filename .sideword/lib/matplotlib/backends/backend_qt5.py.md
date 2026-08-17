---
style: plain
---

## SPECIAL_KEYS {lead}
SPECIAL_KEYS are keys that do *not* return their unicode name
instead they have manually specified names

## SUPER {lead}
define which modifier keys are collected on keyboard events.
elements are (mpl names, Modifier Flag, Qt Key) tuples

## <module>#if:sys.platform == 'darwin'/call:SPECIAL_KEYS.update {lead}
in OSX, the control and super (aka cmd/apple) keys are switched, so
switch them back.

## <module>#if:sys.platform == 'darwin'/call:SPECIAL_KEYS.update/arg:{QtCore.Qt.Key_Control: 'cmd', QtCore.Qt.Key_Meta: 'control', }/key:QtCore.Qt.Key_Control {trail}
cmd/apple key

## qApp {lead}
make place holder

## _create_qApp {doc}

    Only one qApp can exist at a time, so check before creating one.
    

## _create_qApp#if:qApp is None/if:app is None/if:is_pyqt5() {lead}
check for DISPLAY env variable on X11 build of Qt

## _create_qApp#if:qApp is None/if:app is None/try/except:AttributeError {trail}
Attribute only exists for Qt>=5.6.

## _allow_super_init {doc}

    Decorator for ``__init__`` to allow ``super().__init__`` on PyQt4/PySide2.
    

## _allow_super_init#if:QT_API == "PyQt5"/else/assign:qwidget_init {lead}
To work around lack of cooperative inheritance in PyQt4, PySide,
and PySide2, when calling FigureCanvasQT.__init__, we temporarily
patch QWidget.__init__ by a cooperative version, that first calls
QWidget.__init__ with no additional arguments, and then finds the
next class in the MRO with an __init__ that does support cooperative
inheritance (i.e., not defined by the PyQt4, PySide, PySide2, sip
or Shiboken packages), and manually call its `__init__`, once again
passing the additional arguments.

## TimerQT {doc}

    Subclass of :class:`backend_bases.TimerBase` that uses Qt timer events.

    Attributes
    ----------
    interval : int
        The time between timer events in milliseconds. Default is 1000 ms.
    single_shot : bool
        Boolean flag indicating whether this timer should
        operate as single shot (run once and then stop). Defaults to False.
    callbacks : list
        Stores list of (func, args) tuples that will be called upon timer
        events. This list can be manipulated directly, or the functions
        `add_callback` and `remove_callback` can be used.

    

## TimerQT._timer {lead}
Create a new timer and connect the timeout() signal to the
_on_timer method.

## FigureCanvasQT.buttond {lead}
map Qt button codes to MouseEvent's ones:

## FigureCanvasQT.__init__#assign:figure._original_dpi {lead}
We don't want to scale up the figure DPI more than once.
Note, we don't handle a signal for changing DPI yet.

## FigureCanvasQT._dpi_ratio_prev {lead}
In cases with mixed resolution displays, we need to be careful if the
dpi_ratio changes - in this case we need to resize the canvas
accordingly. We could watch for screenChanged events from Qt, but
the issue is that we can't guarantee this will be emitted *before*
the first paintEvent for the canvas, so instead we keep track of the
dpi_ratio value here and in paintEvent we resize the canvas if
needed.

## FigureCanvasQT._keyautorepeat {lead}
Key auto-repeat enabled by default

## FigureCanvasQT._dpi_ratio#try {lead}
Not available on Qt4 or some older Qt5.

## FigureCanvasQT._dpi_ratio#try/return {lead}
self.devicePixelRatio() returns 0 in rare cases

## FigureCanvasQT._update_dpi#if:self._dpi_ratio != self._dpi_ratio_prev {lead}
As described in __init__ above, we need to be careful in cases with
mixed resolution displays if dpi_ratio is changing between painting
events.
Return whether we triggered a resizeEvent (and thus a paintEvent)
from within this function.

## FigureCanvasQT._update_dpi#if:self._dpi_ratio != self._dpi_ratio_prev/call:self._update_figure_dpi {lead}
We need to update the figure DPI.

## FigureCanvasQT._update_dpi#if:self._dpi_ratio != self._dpi_ratio_prev/assign:event {lead}
The easiest way to resize the canvas is to emit a resizeEvent
since we implement all the logic for resizing the canvas for
that event.

## FigureCanvasQT._update_dpi#if:self._dpi_ratio != self._dpi_ratio_prev/return {lead}
resizeEvent triggers a paintEvent itself, so we exit this one
(after making sure that the event is immediately handled).

## FigureCanvasQT.enterEvent#try/except:AttributeError/assign:x {lead}
the event from PyQt4 does not include the position

## FigureCanvasQT.mouseEventCoords {doc}
Calculate mouse coordinates in physical pixels

        Qt5 use logical pixels, but the figure is scaled to physical
        pixels for rendering.   Transform to physical pixels so that
        all of the down-stream transforms work as expected.

        Also, the origin is different and needs to be corrected.

        

## FigureCanvasQT.mouseEventCoords#assign:y {lead}
flip y so y=0 is bottom of canvas

## FigureCanvasQT.wheelEvent~1#if:event.pixelDelta().x() == 0 and event.pixelDelta().y() == 0 {lead}
from QWheelEvent::delta doc

## FigureCanvasQT.wheelEvent~2#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasQT.wheelEvent~2#assign:steps {lead}
from QWheelEvent::delta doc

## FigureCanvasQT.keyAutoRepeat~1 {doc}

        If True, enable auto-repeat for key events.
        

## FigureCanvasQT.resizeEvent#if:self._dpi_ratio_prev is None {lead}
_dpi_ratio_prev will be set the first time the canvas is painted, and
the rendered buffer is useless before anyways.

## FigureCanvasQT.resizeEvent#call:QtWidgets.QWidget.resizeEvent {lead}
pass back into Qt to let it finish

## FigureCanvasQT.resizeEvent#call:FigureCanvasBase.resize_event {lead}
emit our resize events

## FigureCanvasQT._get_key#assign:event_mods/arg:event.modifiers() {trail}
actually a bitmask

## FigureCanvasQT._get_key#assign:mods {lead}
get names of the pressed modifier keys
bit twiddling to pick out modifier keys from event_mods bitmask,
if event_key is a MODIFIER, it should not be duplicated in mods

## FigureCanvasQT._get_key#try/assign:key {lead}
for certain keys (enter, left, backspace, etc) use a word for the
key, rather than unicode

## FigureCanvasQT._get_key#try/except:KeyError/assign:MAX_UNICODE {lead}
unicode defines code points up to 0x0010ffff
QT will use Key_Codes larger than that for keyboard keys that are
are not unicode characters (like multimedia keys)
skip these
if you really want them, you should add them to SPECIAL_KEYS

## FigureCanvasQT._get_key#try/except:KeyError/if:'shift' in mods {lead}
qt delivers capitalized letters.  fix capitalization
note that capslock is ignored

## FigureCanvasQT.new_timer#return {lead}
docstring inherited

## FigureCanvasQT.flush_events#call:qApp.processEvents {lead}
docstring inherited

## FigureCanvasQT.start_event_loop#if:hasattr(self, "_event_loop") and self._event_loop.isRunning() {lead}
docstring inherited

## FigureCanvasQT.stop_event_loop#if:hasattr(self, "_event_loop") {lead}
docstring inherited

## FigureCanvasQT.draw {doc}
Render the figure, and queue a request for a Qt draw.
        

## FigureCanvasQT.draw#if:self._is_drawing {lead}
The renderer draw is done here; delaying causes problems with code
that uses the result of the draw() to update plot elements.

## FigureCanvasQT.draw_idle {doc}
Queue redraw of the Agg buffer and request Qt paintEvent.
        

## FigureCanvasQT.draw_idle#if:not (self._draw_pending or self._is_drawing) {lead}
The Agg draw needs to be handled by the same thread matplotlib
modifies the scene graph from. Post Agg draw request to the
current event loop in order to ensure thread affinity and to
accumulate multiple draw requests from event handling.
TODO: queued signal connection might be safer than singleShot

## FigureCanvasQT._draw_idle#try/except:Exception/call:traceback.print_exc {lead}
Uncaught exceptions are fatal for PyQt5, so catch them instead.

## FigureCanvasQT.drawRectangle#if:rect is not None {lead}
Draw the zoom rectangle to the QPainter.  _draw_rect_callback needs
to be called at the end of paintEvent.

## FigureManagerQT {doc}

    Attributes
    ----------
    canvas : `FigureCanvas`
        The FigureCanvas instance
    num : int or str
        The Figure number
    toolbar : qt.QToolBar
        The qt.QToolBar
    window : qt.QMainWindow
        The qt.QMainWindow

    

## FigureManagerQT.__init__#call:self.canvas.setFocusPolicy {lead}
Give the keyboard focus to the figure instead of the
manager; StrongFocus accepts both tab and click to focus and
will enable the canvas to process event w/o clicking.
ClickFocus only takes the focus is the window has been
clicked
on. http://qt-project.org/doc/qt-4.8/qt.html#FocusPolicy-enum or
http://doc.qt.digia.com/qt/qt.html#FocusPolicy-enum

## FigureManagerQT.__init__#if:self.toolbar is not None/if:not self.toolmanager/assign:statusbar_label {lead}
add text label to status bar

## FigureManagerQT.__init__#assign:cs {lead}
resize the main window so it will display the canvas with the
requested size:

## FigureManagerQT._widgetclosed#try/except:AttributeError/pass {post}
It seems that when the python session is killed,
Gcf can get destroyed before the Gcf.destroy
line is run, leading to a useless AttributeError.

## FigureManagerQT._get_toolbar#if:matplotlib.rcParams['toolbar'] == 'toolbar2' {lead}
must be inited after the window, drawingArea and figure
attrs are set

## FigureManagerQT.resize#assign:extra_width {lead}
these are Qt methods so they return sizes in 'virtual' pixels
so we do not need to worry about dpi scaling here.

## FigureManagerQT.destroy#if:QtWidgets.QApplication.instance() is None {lead}
check for qApp first, as PySide deletes it in its atexit handler

## NavigationToolbar2QT.__init__ {doc}
 coordinates: should we show the coordinates on the right? 

## NavigationToolbar2QT._init_toolbar#if:self.coordinates {lead}
Add the x,y location widget at the right side of the toolbar
The stretch factor is 1 which means any resizing of the toolbar
will resize this label instead of the buttons.

## NavigationToolbar2QT._init_toolbar#if:is_pyqt5() and self.canvas._dpi_ratio > 1 {lead}
Esthetic adjustments - we need to set these explicitly in PyQt5
otherwise the layout looks different - but we don't want to set it if
not using HiDPI icons otherwise they look worse than before.

## NavigationToolbar2QT.sizeHint {lead}
For some reason, self.setMinimumHeight doesn't seem to carry over to
the actual sizeHint, so override it instead in order to make the
aesthetic adjustments noted above.

## NavigationToolbar2QT.edit_parameters#if:not axes/else/for:i, ax in enumerate(axes)/if:titles[i] in duplicate_titles/assign:titles[i] {trail}
Deduplicate titles.

## NavigationToolbar2QT._update_buttons_checked#call:self._actions['pan'].setChecked {lead}
sync button checkstates to match active mode

## NavigationToolbar2QT.save_figure#if:fname/if:startpath != "" {lead}
Save dir for next time, unless empty str (i.e., use cwd).

## SubplotToolQt.__init__#call:self._reset {lead}
Set values after setting the range callbacks, but before setting up
the redraw callbacks.

## SubplotToolQt._export_values#assign:dialog {lead}
Explicitly round to 3 decimals (which is also the spinbox precision)
to avoid numbers of the form 0.100...001.

## SubplotToolQt._export_values#assign:size {lead}
Adjust the height of the text widget to fit the whole text, plus
some padding.

## exception_handler {doc}
Handle uncaught exceptions
    It does not catch SystemExit
    

## exception_handler#if:hasattr(value, 'filename') and value.filename is not None {lead}
get the filename attribute if available (for IOError)

## _BackendQT5.mainloop#call:signal.signal {lead}
allow SIGINT exceptions to close the plot window.

## _BackendQT5.mainloop#try/finally/call:signal.signal {lead}
reset the SIGINT exception handler
