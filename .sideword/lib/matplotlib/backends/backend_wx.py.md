---
style: plain
---

## <module> {doc}

A wxPython backend for matplotlib.

Originally contributed by Jeremy O'Donoghue (jeremy@o-donoghue.com) and John
Hunter (jdhunter@ace.bsd.uchicago.edu).

Copyright (C) Jeremy O'Donoghue & John Hunter, 2003-4.


## PIXELS_PER_INCH {lead}
the True dots per inch on the screen; should be display dependent; see
http://groups.google.com/d/msg/comp.lang.postscript/-/omHAc9FEuAsJ?hl=en
for some info about screen dpi

## error_msg_wx {doc}
Signal an error condition with a popup error dialog.

## _create_wxapp#decorator:functools.lru_cache {lead}
lru_cache holds a reference to the App and prevents it from being gc'ed.

## TimerWx {doc}
Subclass of `.TimerBase` using wx.Timer events.

## TimerWx._timer_set_interval#if:self._timer.IsRunning()/call:self._timer_start {trail}
Restart with new interval.

## RendererWx {doc}

    The renderer handles all the drawing primitives using a graphics
    context instance that controls the colors/styles. It acts as the
    'renderer' instance used by many classes in the hierarchy.
    

## RendererWx#decorator:_api.deprecated {post}
In wxPython, drawing is performed on a wxDC instance, which will
generally be mapped to the client area of the window displaying
the plot. Under wxPython, the wxDC instance has a wx.Pen which
describes the colour and weight of any lines drawn, and a wxBrush
which describes the fill colour of any closed polygon.

## RendererWx.fontweights {lead}
Font styles, families and weight.

## RendererWx.fontnames {lead}
wxPython allows for portable font styles, choosing them appropriately for
the target platform. Map some standard font names to the portable styles.
QUESTION: Is it wise to agree to standard fontnames across all backends?

## RendererWx.__init__ {doc}
Initialise a wxWindows renderer instance.

## RendererWx.flipy#return {lead}
docstring inherited

## RendererWx.get_text_width_height_descent#param:self {post}
docstring inherited

## RendererWx.get_canvas_width_height#return {lead}
docstring inherited

## RendererWx.draw_path#call:gc.select {lead}
docstring inherited

## RendererWx.draw_text#param:self {post}
docstring inherited

## RendererWx.new_gc#call:_log.debug {lead}
docstring inherited

## RendererWx.get_wx_font {doc}
Return a wx font.  Cache font instances for efficiency.

## RendererWx.get_wx_font#assign:self.fontd[key] {lead~1}
Font colour is determined by the active wx.Pen
TODO: It may be wise to cache font information

## RendererWx.get_wx_font#assign:self.fontd[key] {lead~2}
Cache the font and gc.

## RendererWx.points_to_pixels#return {lead}
docstring inherited

## GraphicsContextWx {doc}

    The graphics context provides the color, line styles, etc.

    This class stores a reference to a wxMemoryDC, and a
    wxGraphicsContext that draws to it.  Creating a wxGraphicsContext
    seems to be fairly heavy, so these objects are cached based on the
    bitmap object that is passed in.

    The base GraphicsContext stores colors as an RGB tuple on the unit
    interval, e.g., (0.5, 0.0, 1.0).  wxPython uses an int interval, but
    since wxPython colour management is rather simple, I have not chosen
    to implement a separate colour manager class.
    

## GraphicsContextWx.__init__#call:_log.debug {lead}
assert self.Ok(), "wxMemoryDC not OK to use"

## GraphicsContextWx.select {doc}
Select the current bitmap into this wxDC instance.

## GraphicsContextWx.unselect {doc}
Select a Null bitmap into this wxDC instance.

## GraphicsContextWx.set_foreground#call:_log.debug {lead}
docstring inherited
Implementation note: wxPython has a separate concept of pen and
brush - the brush fills any outline trace left by the pen.
Here we set both to the same colour - if a figure is not to be
filled, the renderer will set the brush to be transparent
Same goes for text foreground...

## GraphicsContextWx.set_linewidth#assign:w {lead}
docstring inherited

## GraphicsContextWx.set_capstyle#call:_log.debug {lead}
docstring inherited

## GraphicsContextWx.set_joinstyle#call:_log.debug {lead}
docstring inherited

## GraphicsContextWx.get_wxcolour {doc}
Convert an RGB(A) color to a wx.Colour.

## _FigureCanvasWxBase {doc}

    The FigureCanvas contains the figure and does event handling.

    In the wxPython backend, it is derived from wxPanel, and (usually) lives
    inside a frame instantiated by a FigureManagerWx. The parent window
    probably implements a wx.Sizer to control the displayed control size - but
    we give a hint as to our preferred minimum size.
    

## _FigureCanvasWxBase.__init__ {doc}

        Initialize a FigureWx instance.

        - Initialize the FigureCanvasBase and wxPanel parents.
        - Set event handlers for resize, paint, and keyboard and mouse
          interaction.
        

## _FigureCanvasWxBase.__init__#call:wx.Panel.__init__ {lead}
Set preferred window size hint - helps the sizer, if one is connected

## _FigureCanvasWxBase.bitmap {lead}
Create the drawing bitmap

## _FigureCanvasWxBase.__init__#call:self.SetBackgroundStyle/arg:wx.BG_STYLE_PAINT {trail}
Reduce flicker.

## _FigureCanvasWxBase.Copy_to_Clipboard {doc}
Copy bitmap of canvas to system clipboard.

## _FigureCanvasWxBase.draw_idle#call:_log.debug {lead}
docstring inherited

## _FigureCanvasWxBase.draw_idle#assign:self._isDrawn {trail}
Force redraw

## _FigureCanvasWxBase.draw_idle#call:self.Refresh {lead}
Triggering a paint event is all that is needed to defer drawing
until later. The platform will send the event when it thinks it is
a good time (usually as soon as there are no other events pending).

## _FigureCanvasWxBase.flush_events#call:wx.Yield {lead}
docstring inherited

## _FigureCanvasWxBase.start_event_loop#if:hasattr(self, '_event_loop') {lead}
docstring inherited

## _FigureCanvasWxBase._event_loop {lead}
Event loop handler for start/stop event loop

## _FigureCanvasWxBase.stop_event_loop#if:hasattr(self, '_event_loop') {lead}
docstring inherited

## _FigureCanvasWxBase._get_imagesave_wildcards {doc}
Return the wildcard string for the filesave dialog.

## _FigureCanvasWxBase.gui_repaint {doc}

        Update the displayed image on the GUI canvas, using the supplied
        wx.PaintDC device context.

        The 'WXAgg' backend sets origin accordingly.
        

## _FigureCanvasWxBase.gui_repaint#if:not (self and self.IsShownOnScreen()) {lead}
The "if self" check avoids a "wrapped C/C++ object has been deleted"
RuntimeError if doing things after window is closed.

## _FigureCanvasWxBase.gui_repaint#if:not drawDC {trail}
not called from OnPaint use a ClientDC

## _FigureCanvasWxBase.gui_repaint#assign:bmp {lead}
For 'WX' backend on Windows, the bitmap can not be in use by another
DC (see GraphicsContextWx._cache).

## _FigureCanvasWxBase.gui_repaint#if:self._rubberband_rect is not None/assign:x0, y0, x1, y1 {lead}
Some versions of wx+python don't support numpy.float64 here.

## _FigureCanvasWxBase.print_figure#call:super().print_figure {lead}
docstring inherited

## _FigureCanvasWxBase.print_figure#if:self._isDrawn {lead}
Restore the current view; this is needed because the artist contains
methods rely on particular attributes of the rendered figure for
determining things like bounding boxes.

## _FigureCanvasWxBase._on_paint {doc}
Called when wxPaintEvt is generated.

## _FigureCanvasWxBase._on_size {doc}

        Called when wxEventSize is generated.

        In this application we attempt to resize to fit the window, so it
        is better to take the performance hit and redraw the whole window.
        

## _FigureCanvasWxBase._on_size#if:sz and si and not si.Proportion and not si.Flag & wx.EXPAND/assign:size {lead}
managed by a sizer, but with a fixed size

## _FigureCanvasWxBase._on_size#if:sz and si and not si.Proportion and not si.Flag & wx.EXPAND/else/assign:size {lead}
variable size

## _FigureCanvasWxBase._on_size#if:sz and si and not si.Proportion and not si.Flag & wx.EXPAND/else/call:size.IncTo {lead}
Do not allow size to become smaller than MinSize

## _FigureCanvasWxBase._on_size#if:getattr(self, "_width", None)/if:size == (self._width, self._height)/return {lead}
no change in size

## _FigureCanvasWxBase._on_size#if:self._width <= 1 or self._height <= 1/return {trail}
Empty figure

## _FigureCanvasWxBase._on_size#assign:self.bitmap {lead}
Create a new, correctly sized bitmap

## _FigureCanvasWxBase._on_size#call:self.Refresh {lead}
Rendering will happen on the associated paint event
so no need to do anything here except to make sure
the whole background is repainted.

## _FigureCanvasWxBase._get_key#if:keyval in self.keyvald/elif:keyval < 256/if:not event.ShiftDown() {lead}
wx always returns an uppercase, so make it lowercase if the shift
key is not depressed (NOTE: this will not handle Caps Lock)

## _FigureCanvasWxBase._mpl_coords {doc}

        Convert a wx position, defaulting to the current cursor position, to
        Matplotlib coordinates.
        

## _FigureCanvasWxBase._mpl_coords#return {lead}
flip y so y=0 is bottom of canvas

## _FigureCanvasWxBase._on_key_down {doc}
Capture key press.

## _FigureCanvasWxBase._on_key_up {doc}
Release key.

## _FigureCanvasWxBase.set_cursor#assign:cursor {lead}
docstring inherited

## _FigureCanvasWxBase._set_capture {doc}
Control wx mouse capture.

## _FigureCanvasWxBase._on_capture_lost {doc}
Capture changed or lost

## _FigureCanvasWxBase._on_mouse_button {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._on_mouse_wheel {doc}
Translate mouse wheel events into matplotlib events

## _FigureCanvasWxBase._on_mouse_wheel#assign:step {lead}
Convert delta/rotation/rate into a floating point step size

## _FigureCanvasWxBase._on_mouse_wheel#call:event.Skip {lead}
Done handling event

## _FigureCanvasWxBase._on_mouse_wheel#if:wx.Platform == '__WXMAC__' {lead}
Mac gives two events for every wheel event; skip every second one.

## _FigureCanvasWxBase._on_mouse_wheel#if:wx.Platform == '__WXMAC__'/if:not hasattr(self, '_skipwheelevent')/elif:self._skipwheelevent/return {trail}
Return without processing event

## _FigureCanvasWxBase._on_motion {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._on_enter {doc}
Mouse has entered the window.

## _FigureCanvasWxBase._on_leave {doc}
Mouse has left the window.

## FigureCanvasWx.draw {lead}
Rendering to a Wx canvas using the deprecated Wx renderer.

## FigureCanvasWx.draw {doc}

        Render the figure using RendererWx instance renderer, or using a
        previously defined renderer if none is specified.
        

## FigureCanvasWx._print_image#if:self._isDrawn {lead}
draw() is required here since bits of state about the last renderer
are strewn about the artist draw methods.  Do not remove the draw
without first verifying that these have been cleaned up.  The artist
contains() methods will fail otherwise.

## FigureCanvasWx._print_image#if:self {lead}
The "if self" check avoids a "wrapped C/C++ object has been deleted"
RuntimeError if doing things after window is closed.

## FigureFrameWx.__init__#if:wx.Platform == '__WXMSW__' {lead}
On non-Windows platform, explicitly set the position - fix
positioning bug on some Linux platforms

## FigureFrameWx.__init__#call:_log.debug {lead}
Frame will be sized later by the Fit method

## FigureFrameWx.__init__#if:canvas_class is not None {lead}
The parameter will become required after the deprecation elapses.

## FigureFrameWx.__init__#assign:manager {lead}
Auto-attaches itself to self.canvas.manager

## FigureFrameWx.__init__#assign:w, h {lead}
On Windows, canvas sizing must occur after toolbar addition;
otherwise the toolbar further resizes the canvas.

## FigureFrameWx._on_close#assign:self.canvas.manager.frame {lead}
set FigureManagerWx.frame to None to prevent repeated attempts to
close this frame from FigureManagerWx.destroy()

## FigureFrameWx._on_close#call:Gcf.destroy {lead}
remove figure manager from Gcf.figs

## FigureFrameWx._on_close#try {trail}
See issue 2941338.

## FigureFrameWx._on_close#try/except:AttributeError {trail}
If there's no toolbar.

## FigureFrameWx._on_close#call:event.Skip {lead}
Carry on with close event propagation, frame & children destruction

## FigureManagerWx {doc}

    Container/controller for the FigureCanvas and GUI frame.

    It is instantiated by Gcf whenever a new figure is created.  Gcf is
    responsible for managing multiple instances of FigureManagerWx.

    Attributes
    ----------
    canvas : `FigureCanvas`
        a FigureCanvasWx(wx.Panel) instance
    window : wxFrame
        a wxFrame instance - wxpython.org/Phoenix/docs/html/Frame.html
    

## FigureManagerWx.create_with_canvas#assign:wxapp {lead}
docstring inherited

## FigureManagerWx.show#call:self.frame.Show {lead}
docstring inherited

## FigureManagerWx.destroy#call:_log.debug {lead}
docstring inherited

## FigureManagerWx.destroy#if:frame {trail}
Else, may have been already deleted, e.g. when closing.

## FigureManagerWx.destroy#if:frame/call:wx.CallAfter {lead}
As this can be called from non-GUI thread from plt.close use
wx.CallAfter to ensure thread safety.

## FigureManagerWx.full_screen_toggle#call:self.frame.ShowFullScreen {lead}
docstring inherited

## FigureManagerWx.get_window_title#return {lead}
docstring inherited

## FigureManagerWx.set_window_title#call:self.window.SetTitle {lead}
docstring inherited

## FigureManagerWx.resize#call:self.window.SetSize {lead}
docstring inherited
Directly using SetClientSize doesn't handle the toolbar on Windows.

## _load_bitmap {doc}

    Load a wx.Bitmap from a file in the "images" directory of the Matplotlib
    data.
    

## NavigationToolbar2Wx._icon {doc}

        Construct a `wx.Bitmap` suitable for use as icon from an image file
        *name*, including the extension and relative to Matplotlib's "images"
        data directory.
        

## NavigationToolbar2Wx._icon#try/except:AttributeError {trail}
wxpython < 4.1

## NavigationToolbar2Wx._icon#try/except:AttributeError/assign:bg {lead}
copied from wx's IsUsingDarkBackground / GetLuminance.

## NavigationToolbar2Wx._icon#try/except:AttributeError/assign:bg_lum {lead}
See wx.Colour.GetLuminance.

## NavigationToolbar2Wx.save_figure#assign:filetypes, exts, filter_index {lead}
Fetch the required filename and file type.

## NavigationToolbar2Wx.save_figure#if:dialog.ShowModal() == wx.ID_OK/if:ext in self.canvas.get_supported_filetypes() and fmt != ext/call:_log.warning {lead}
looks like they forgot to set the image type drop
down, going with the extension.

## NavigationToolbar2Wx.save_figure#if:dialog.ShowModal() == wx.ID_OK/if:mpl.rcParams["savefig.directory"] {lead}
Save dir for next time, unless empty str (which means use cwd).

## ToolbarWx {lead}
tools for matplotlib.backend_managers.ToolManager:

## ToolbarWx._groups {trail}
Mapping of groups to the separator after them.

## ToolbarWx._get_tool_pos {doc}

        Find the position (index) of a wx.ToolBarToolBase in a ToolBar.

        ``ToolBar.GetToolPos`` is not useful because wx assigns the same Id to
        all Separators and StretchableSpaces.
        

## ToolbarWx.add_toolitem#if:group not in self._groups {lead}
Find or create the separator that follows this group.

## ToolbarWx.add_toolitem#assign:seps {lead}
List all separators.

## ToolbarWx.add_toolitem#if:position >= 0 {lead}
Find where to insert the tool.

## ToolbarWx.add_toolitem#if:position >= 0/assign:start {lead}
Find the start of the group by looking for the separator
preceding this one; then move forward from it.

## ToolbarWx.add_toolitem#if:position >= 0/else/assign:start {lead}
Move backwards from this separator.

## _HelpDialog._instance {trail}
a reference to an open dialog singleton

## _HelpDialog.__init__#assign:bold {lead}
create and add the entries

## _HelpDialog.__init__#call:sizer.Add~1 {lead}
finalize layout, create button

## _HelpDialog._on_close#assign:_HelpDialog._instance {trail}
remove global reference

## _HelpDialog.show#if:cls._instance {lead}
if no dialog is shown, create one; otherwise just re-raise it
