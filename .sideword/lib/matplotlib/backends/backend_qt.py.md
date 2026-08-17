---
style: plain
---

## SPECIAL_KEYS {lead~1}
SPECIAL_KEYS are Qt::Key that do *not* return their Unicode name
instead they have manually specified names.

## SPECIAL_KEYS {lead~2}
In OSX, the control and super (aka cmd/apple) keys are switched.

## _MODIFIER_KEYS {lead}
Define which modifier keys are collected on keyboard events.
Elements are (Qt::KeyboardModifiers, Qt::Key) tuples.
Order determines the modifier order (ctrl+alt+...) reported by Matplotlib.

## _create_qApp#decorator:functools.lru_cache {lead}
lru_cache keeps a reference to the QApplication instance, keeping it from
being GC'd.

## _create_qApp#if:app is None {lead}
Create a new QApplication and configure it if none exists yet, as only
one QApplication can exist at a time.

## _create_qApp#if:app is None/if:not mpl._c_internal_utils.display_is_valid() {lead}
display_is_valid returns False only if on Linux and neither X11
nor Wayland display can be opened.

## _create_qApp#if:app is None/if:QT_API in {'PyQt6', 'PySide6'} {lead}
Check to make sure a QApplication from a different major version
of Qt is not instantiated in the process

## _create_qApp#if:app is None/try~1/except:AttributeError {trail}
Only for Qt>=5.6, <6.

## _create_qApp#if:app is None/try~2/except:AttributeError {trail}
Only for Qt>=5.14.

## _create_qApp#try/call:app.setAttribute/arg:QtCore.Qt.AA_UseHighDpiPixmaps {trail}
Only for Qt<6.

## TimerQT {doc}
Subclass of `.TimerBase` using QTimer events.

## TimerQT._timer {lead}
Create a new timer and connect the timeout() signal to the
_on_timer method.

## TimerQT.__del__#if:not _isdeleted(self._timer) {lead}
The check for deletedness is needed to avoid an error at animation
shutdown with PySide2.

## FigureCanvasQT._update_pixel_ratio#if:self._set_device_pixel_ratio( self.devicePixelRatioF() or 1) {trail}
rarely, devicePixelRatioF=0

## FigureCanvasQT._update_pixel_ratio#if:self._set_device_pixel_ratio( self.devicePixelRatioF() or 1)/assign:event {lead}
The easiest way to resize the canvas is to emit a resizeEvent
since we implement all the logic for resizing the canvas for
that event.

## FigureCanvasQT._update_screen#call:self._update_pixel_ratio {lead}
Handler for changes to a window's attached screen.

## FigureCanvasQT.showEvent#assign:window {lead}
Set up correct pixel ratio, and connect to any signal changes for it,
once the window is shown (and thus has these attributes).

## FigureCanvasQT.set_cursor#call:self.setCursor {lead}
docstring inherited

## FigureCanvasQT.mouseEventCoords {doc}

        Calculate mouse coordinates in physical pixels.

        Qt uses logical pixels, but the figure is scaled to physical
        pixels for rendering.  Transform to physical pixels so that
        all of the down-stream transforms work as expected.

        Also, the origin is different and needs to be corrected.
        

## FigureCanvasQT.mouseEventCoords#if:pos is None/elif:hasattr(pos, "position") {trail}
qt6 QtGui.QEvent

## FigureCanvasQT.mouseEventCoords#if:pos is None/elif:hasattr(pos, "pos") {trail}
qt5 QtCore.QEvent

## FigureCanvasQT.mouseEventCoords#assign:x {lead}
(otherwise, it's already a QPoint)

## FigureCanvasQT.mouseEventCoords#assign:y {lead}
flip y so y=0 is bottom of canvas

## FigureCanvasQT.enterEvent#assign:mods {lead}
Force querying of the modifiers, as the cached modifier state can
have been invalidated while the window was out of focus.

## FigureCanvasQT.wheelEvent#if:event.pixelDelta().isNull() or QtWidgets.QApplication.instance().platformName() == "xcb" {lead}
from QWheelEvent::pixelDelta doc: pixelDelta is sometimes not
provided (`isNull()`) and is unreliable on X11 ("xcb").

## FigureCanvasQT.resizeEvent#if:self._in_resize_event {trail}
Prevent PyQt6 recursion

## FigureCanvasQT.resizeEvent#try/call:QtWidgets.QWidget.resizeEvent {lead}
pass back into Qt to let it finish

## FigureCanvasQT.resizeEvent#try/call:ResizeEvent("resize_event", self)._process {lead}
emit our resize events

## FigureCanvasQT._mpl_modifiers#return {lead}
get names of the pressed modifier keys
'control' is named 'control' when a standalone key, but 'ctrl' when a
modifier
bit twiddling to pick out modifier keys from modifiers bitmask,
if exclude is a MODIFIER, it should not be duplicated in mods

## FigureCanvasQT._get_key#try/assign:key {lead}
for certain keys (enter, left, backspace, etc) use a word for the
key, rather than Unicode

## FigureCanvasQT._get_key#try/except:KeyError/if:event_key > sys.maxunicode {lead}
Unicode defines code points up to 0x10ffff (sys.maxunicode)
QT will use Key_Codes larger than that for keyboard keys that are
not Unicode characters (like multimedia keys)
skip these
if you really want them, you should add them to SPECIAL_KEYS

## FigureCanvasQT._get_key#try/except:KeyError/if:'shift' in mods {lead}
qt delivers capitalized letters.  fix capitalization
note that capslock is ignored

## FigureCanvasQT.flush_events#call:QtWidgets.QApplication.instance().processEvents {lead}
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

## FigureCanvasQT.draw_idle#if:not (getattr(self, '_draw_pending', False) or getattr(self, '_is_drawing', False)) {lead}
The Agg draw needs to be handled by the same thread Matplotlib
modifies the scene graph from. Post Agg draw request to the
current event loop in order to ensure thread affinity and to
accumulate multiple draw requests from event handling.
TODO: queued signal connection might be safer than singleShot

## FigureCanvasQT.blit#if:bbox is None and self.figure {lead}
docstring inherited

## FigureCanvasQT.blit#if:bbox is None and self.figure/assign:bbox {trail}
Blit the entire canvas if bbox is None.

## FigureCanvasQT.blit#assign:l, b, w, h {lead}
repaint uses logical pixels, not physical pixels like the renderer.

## FigureCanvasQT._draw_idle#with:self._idle_draw_cntx()/try/except:Exception/call:traceback.print_exc {lead}
Uncaught exceptions are fatal for PyQt5, so catch them.

## FigureCanvasQT.drawRectangle#if:rect is not None {lead}
Draw the zoom rectangle to the QPainter.  _draw_rect_callback needs
to be called at the end of paintEvent.

## FigureCanvasQT.drawRectangle._draw_rect_callback~1#for:color, offset in [ (QtGui.QColor("black"), 0), (QtGui.QColor("white"), 3), ]/call:painter.drawLine~1 {lead}
Draw the lines from x0, y0 towards x1, y1 so that the
dashes don't "jump" when moving the zoom box.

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
    

## FigureManagerQT.__init__#call:self.window.closing.connect~1/arg:lambda: CloseEvent("close_event", self.canvas)._process() {lead}
The lambda prevents the event from being immediately gc'd.

## FigureManagerQT.__init__#assign:cs {lead}
resize the main window so it will display the canvas with the
requested size:

## FigureManagerQT.__init__#call:self.canvas.setFocusPolicy {lead}
Give the keyboard focus to the figure instead of the manager:
StrongFocus accepts both tab and click to focus and will enable the
canvas to process event without clicking.
https://doc.qt.io/qt-5/qt.html#FocusPolicy-enum

## FigureManagerQT._widgetclosed#try/except:AttributeError/pass {post}
It seems that when the python session is killed,
Gcf can get destroyed before the Gcf.destroy
line is run, leading to a useless AttributeError.

## FigureManagerQT.resize#assign:width {lead}
The Qt methods return sizes in 'virtual' pixels so we do need to
rescale from physical to logical pixels.

## FigureManagerQT.destroy#if:QtWidgets.QApplication.instance() is None {lead}
check for qApp first, as PySide deletes it in its atexit handler

## NavigationToolbar2QT#call:toolitems.insert/arg:[name for name, *_ in toolitems].index("Subplots") + 1 {lead}
Add 'customize' action after 'subplots'

## NavigationToolbar2QT.__init__ {doc}
coordinates: should we show the coordinates on the right?

## NavigationToolbar2QT._actions {trail}
mapping of toolitem method names to QActions.

## NavigationToolbar2QT.__init__#if:self.coordinates {lead}
Add the (x, y) location widget at the right side of the toolbar
The stretch factor is 1 which means any resizing of the toolbar
will resize this label instead of the buttons.

## NavigationToolbar2QT._icon {doc}

        Construct a `.QIcon` from an image file *name*, including the extension
        and relative to Matplotlib's "images" data directory.
        

## NavigationToolbar2QT._icon#assign:path_regular {lead}
use a high-resolution icon with suffix '_large' if available
note: user-provided icons may not have '_large' versions

## NavigationToolbar2QT._icon#call:pm.setDevicePixelRatio/arg:self.devicePixelRatioF() or 1 {trail}
rarely, devicePixelRatioF=0

## NavigationToolbar2QT.edit_parameters#if:not axes/else/for:i, ax in enumerate(axes)/if:titles[i] in duplicate_titles/assign:titles[i] {trail}
Deduplicate titles.

## NavigationToolbar2QT._update_buttons_checked#if:'pan' in self._actions {lead}
sync button checkstates to match active mode

## NavigationToolbar2QT.save_figure#if:fname/if:startpath != "" {lead}
Save dir for next time, unless empty str (i.e., use cwd).

## SubplotToolQt.__init__#for:group, spinboxes, buttons in [ ("Borders", ["top", "bottom", "left", "right"], [("Export values", self._export_values)]), ("Spacings", ["hspace", "wspace"], [("Tight layout", self._tight_layout), ("Reset", self._reset), ("Close", self.close)])]/for:name, method in buttons/call:button.setAutoDefault {lead}
Don't trigger on <enter>, which is used to input values.

## SubplotToolQt.update_from_current_subplotpars#call:self._reset {trail}
Set spinbox current values without triggering signals.

## SubplotToolQt._export_values#assign:self._export_values_dialog {lead}
Explicitly round to 3 decimals (which is also the spinbox precision)
to avoid numbers of the form 0.100...001.

## SubplotToolQt._export_values#assign:size {lead}
Adjust the height of the text widget to fit the whole text, plus
some padding.

## SubplotToolQt._on_value_changed#for:lower, higher in [("bottom", "top"), ("left", "right")] {lead}
Set all mins and maxes, so that this can also be used in _reset().
