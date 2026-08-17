---
style: plain
---

## <module> {doc}

A wxPython backend for matplotlib.

Originally contributed by Jeremy O'Donoghue (jeremy@o-donoghue.com) and John
Hunter (jdhunter@ace.bsd.uchicago.edu).

Copyright (C) Jeremy O'Donoghue & John Hunter, 2003-4.


## _DEBUG {lead}
Debugging settings here...
Debug level set here. If the debug level is less than 5, information
messages (progressively more info for lower value) are printed. In addition,
traceback is performed, and pdb activated, for all uncaught exceptions in
this case

## debug_on_error {doc}
Code due to Thomas Heller - published in Python Cookbook (O'Reilly)

## fake_stderr {doc}

    Wx does strange things with stderr, as it makes the assumption that
    there is probably no console. This redirects stderr to the console, since
    we know that there is one!
    

## PIXELS_PER_INCH {lead}
the True dots per inch on the screen; should be display dependent
see
http://groups.google.com/groups?q=screen+dpi+x11&hl=en&lr=&ie=UTF-8&oe=UTF-8&safe=off&selm=7077.26e81ad5%40swift.cs.tcd.ie&rnum=5
for some info about screen dpi

## IDLE_DELAY {lead}
Delay time for idle checks

## IDLE_DELAY {trail}
Documented as deprecated as of Matplotlib 3.1.

## error_msg_wx {doc}

    Signal an error condition -- in a GUI, popup a error dialog
    

## raise_msg_to_str {doc}
msg is a return arg from a raise.  Join with new lines.

## TimerWx {doc}

    Subclass of :class:`backend_bases.TimerBase` that uses WxTimer events.

    Attributes
    ----------
    interval : int
        The time between timer events in milliseconds. Default is 1000 ms.
    single_shot : bool
        Boolean flag indicating whether this timer should operate as single
        shot (run once and then stop). Defaults to False.
    callbacks : list
        Stores list of (func, args) tuples that will be called upon timer
        events. This list can be manipulated directly, or the functions
        `add_callback` and `remove_callback` can be used.

    

## RendererWx {doc}

    The renderer handles all the drawing primitives using a graphics
    context instance that controls the colors/styles. It acts as the
    'renderer' instance used by many classes in the hierarchy.
    

## RendererWx.fontweights {lead~1}
In wxPython, drawing is performed on a wxDC instance, which will
generally be mapped to the client area of the window displaying
the plot. Under wxPython, the wxDC instance has a wx.Pen which
describes the colour and weight of any lines drawn, and a wxBrush
which describes the fill colour of any closed polygon.

## RendererWx.fontweights {lead~2}
Font styles, families and weight.

## RendererWx.fontnames {lead}
wxPython allows for portable font styles, choosing them appropriately for
the target platform. Map some standard font names to the portable styles.
QUESTION: Is it be wise to agree standard fontnames across all backends?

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

## RendererWx.new_gc#call:DEBUG_MSG {lead}
docstring inherited

## RendererWx.get_gc {doc}

        Fetch the locally cached gc.
        

## RendererWx.get_gc#assert:self.gc is not None {lead}
This is a dirty hack to allow anything with access to a renderer to
access the current graphics context

## RendererWx.get_wx_font {doc}

        Return a wx font.  Cache instances in a font dictionary for
        efficiency
        

## RendererWx.get_wx_font#assign:wxFontname {lead}
Allow use of platform independent and dependent font names

## RendererWx.get_wx_font#assign:wxFacename {trail}
Empty => wxPython chooses based on wx_fontname

## RendererWx.get_wx_font#assign:size {lead}
Font colour is determined by the active wx.Pen
TODO: It may be wise to cache font information

## RendererWx.get_wx_font#assign:font~2/arg:int(size + 0.5)/arg:size + 0.5 {trail}
Size

## RendererWx.get_wx_font#assign:font~2/arg:wxFontname {trail}
'Generic' name

## RendererWx.get_wx_font#assign:font~2/arg:self.fontangles[fontprop.get_style()] {trail}
Angle

## RendererWx.get_wx_font#assign:font~2/arg:self.fontweights[fontprop.get_weight()] {trail}
Weight

## RendererWx.get_wx_font#assign:font~2/arg:False {trail}
Underline

## RendererWx.get_wx_font#assign:font~2/arg:wxFacename {trail}
Platform font name

## RendererWx.get_wx_font#assign:self.fontd[key] {lead}
cache the font and gc and return it

## RendererWx.points_to_pixels#return {lead}
docstring inherited

## GraphicsContextWx {doc}

    The graphics context provides the color, line styles, etc...

    This class stores a reference to a wxMemoryDC, and a
    wxGraphicsContext that draws to it.  Creating a wxGraphicsContext
    seems to be fairly heavy, so these objects are cached based on the
    bitmap object that is passed in.

    The base GraphicsContext stores colors as a RGB tuple on the unit
    interval, e.g., (0.5, 0.0, 1.0).  wxPython uses an int interval, but
    since wxPython colour management is rather simple, I have not chosen
    to implement a separate colour manager class.
    

## GraphicsContextWx.__init__#call:DEBUG_MSG~1 {lead}
assert self.Ok(), "wxMemoryDC not OK to use"

## GraphicsContextWx.select {doc}
Select the current bitmap into this wxDC instance.

## GraphicsContextWx.unselect {doc}
Select a Null bitmap into this wxDC instance.

## GraphicsContextWx.set_foreground#call:DEBUG_MSG {lead}
docstring inherited
Implementation note: wxPython has a separate concept of pen and
brush - the brush fills any outline trace left by the pen.
Here we set both to the same colour - if a figure is not to be
filled, the renderer will set the brush to be transparent
Same goes for text foreground...

## GraphicsContextWx.set_linewidth#assign:w {lead}
docstring inherited

## GraphicsContextWx.set_capstyle#call:DEBUG_MSG {lead}
docstring inherited

## GraphicsContextWx.set_joinstyle#call:DEBUG_MSG {lead}
docstring inherited

## GraphicsContextWx.get_wxcolour {doc}
return a wx.Colour from RGB format

## _FigureCanvasWxBase {doc}

    The FigureCanvas contains the figure and does event handling.

    In the wxPython backend, it is derived from wxPanel, and (usually) lives
    inside a frame instantiated by a FigureManagerWx. The parent window
    probably implements a wx.Sizer to control the displayed control size - but
    we give a hint as to our preferred minimum size.
    

## _FigureCanvasWxBase.__init__ {doc}

        Initialise a FigureWx instance.

        - Initialise the FigureCanvasBase and wxPanel parents.
        - Set event handlers for:
          EVT_SIZE  (Resize event)
          EVT_PAINT (Paint event)
        

## _FigureCanvasWxBase.__init__#assign:l, b, w, h {lead}
Set preferred window size hint - helps the sizer (if one is
connected)

## _FigureCanvasWxBase.bitmap {lead}
Create the drawing bitmap

## _FigureCanvasWxBase._isDrawn {lead}
TODO: Add support for 'point' inspection and plot navigation.

## _FigureCanvasWxBase.__init__#call:self.Bind~15 {lead}
Add middle button events

## _FigureCanvasWxBase.__init__#call:self.SetBackgroundStyle/arg:wx.BG_STYLE_PAINT {trail}
Reduce flicker.

## _FigureCanvasWxBase.Copy_to_Clipboard {doc}
copy bitmap of canvas to system clipboard

## _FigureCanvasWxBase.draw_idle#call:DEBUG_MSG {lead}
docstring inherited

## _FigureCanvasWxBase.draw_idle#assign:self._isDrawn {trail}
Force redraw

## _FigureCanvasWxBase.draw_idle#call:self.Refresh {lead}
Triggering a paint event is all that is needed to defer drawing
until later. The platform will send the event when it thinks it is
a good time (usually as soon as there are no other events pending).

## _FigureCanvasWxBase.new_timer#return {lead}
docstring inherited

## _FigureCanvasWxBase.flush_events#call:wx.Yield {lead}
docstring inherited

## _FigureCanvasWxBase.start_event_loop#if:hasattr(self, '_event_loop') {lead}
docstring inherited

## _FigureCanvasWxBase._event_loop {lead}
Event loop handler for start/stop event loop

## _FigureCanvasWxBase.stop_event_loop#if:hasattr(self, '_event_loop') {lead}
docstring inherited

## _FigureCanvasWxBase._get_imagesave_wildcards {doc}
return the wildcard string for the filesave dialog

## _FigureCanvasWxBase.gui_repaint {doc}

        Performs update of the displayed image on the GUI canvas, using the
        supplied wx.PaintDC device context.

        The 'WXAgg' backend sets origin accordingly.
        

## _FigureCanvasWxBase.gui_repaint#if:self.IsShownOnScreen()/if:not drawDC/assign:drawDC {lead}
not called from OnPaint use a ClientDC

## _FigureCanvasWxBase.gui_repaint#if:self.IsShownOnScreen()/if:wx.Platform == '__WXMSW__' and origin == 'WX' {lead}
following is for 'WX' backend on Windows
the bitmap can not be in use by another DC,
see GraphicsContextWx._cache

## _FigureCanvasWxBase.print_figure#call:super().print_figure {lead}
docstring inherited

## _FigureCanvasWxBase.print_figure#if:self._isDrawn {lead}
Restore the current view; this is needed because the artist contains
methods rely on particular attributes of the rendered figure for
determining things like bounding boxes.

## _FigureCanvasWxBase._onPaint {doc}

        Called when wxPaintEvt is generated
        

## _FigureCanvasWxBase._onSize {doc}

        Called when wxEventSize is generated.

        In this application we attempt to resize to fit the window, so it
        is better to take the performance hit and redraw the whole window.
        

## _FigureCanvasWxBase._onSize#if:sz and si and not si.Proportion and not si.Flag & wx.EXPAND/assign:size {lead}
managed by a sizer, but with a fixed size

## _FigureCanvasWxBase._onSize#if:sz and si and not si.Proportion and not si.Flag & wx.EXPAND/else/assign:size {lead}
variable size

## _FigureCanvasWxBase._onSize#if:getattr(self, "_width", None)/if:size == (self._width, self._height)/return {lead}
no change in size

## _FigureCanvasWxBase._onSize#assign:self.bitmap {lead}
Create a new, correctly sized bitmap

## _FigureCanvasWxBase._onSize#if:self._width <= 1 or self._height <= 1/return {trail}
Empty figure

## _FigureCanvasWxBase._onSize#call:self.Refresh {lead}
Rendering will happen on the associated paint event
so no need to do anything here except to make sure
the whole background is repainted.

## _FigureCanvasWxBase._get_key#if:keyval in self.keyvald/elif:keyval < 256/if:not evt.ShiftDown() {lead}
wx always returns an uppercase, so make it lowercase if the shift
key is not depressed (NOTE: this will not handle Caps Lock)

## _FigureCanvasWxBase._onKeyDown {doc}
Capture key press.

## _FigureCanvasWxBase._onKeyUp {doc}
Release key.

## _FigureCanvasWxBase._set_capture {doc}
control wx mouse capture 

## _FigureCanvasWxBase._onCaptureLost {doc}
Capture changed or lost

## _FigureCanvasWxBase._onRightButtonDown {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onRightButtonDClick {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onRightButtonUp {doc}
End measuring on an axis.

## _FigureCanvasWxBase._onLeftButtonDown {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onLeftButtonDClick {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onLeftButtonUp {doc}
End measuring on an axis.

## _FigureCanvasWxBase._onMiddleButtonDown {lead}
Add middle button events

## _FigureCanvasWxBase._onMiddleButtonDown {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onMiddleButtonDClick {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onMiddleButtonUp {doc}
End measuring on an axis.

## _FigureCanvasWxBase._onMouseWheel {doc}
Translate mouse wheel events into matplotlib events

## _FigureCanvasWxBase._onMouseWheel#assign:x {lead}
Determine mouse location

## _FigureCanvasWxBase._onMouseWheel#assign:delta {lead}
Convert delta/rotation/rate into a floating point step size

## _FigureCanvasWxBase._onMouseWheel#call:evt.Skip {lead}
Done handling event

## _FigureCanvasWxBase._onMouseWheel#if:wx.Platform == '__WXMAC__' {lead}
Mac is giving two events for every wheel event
Need to skip every second one

## _FigureCanvasWxBase._onMouseWheel#if:wx.Platform == '__WXMAC__'/if:not hasattr(self, '_skipwheelevent')/elif:self._skipwheelevent/return {trail}
Return without processing event

## _FigureCanvasWxBase._onMouseWheel#call:FigureCanvasBase.scroll_event {lead}
Convert to mpl event

## _FigureCanvasWxBase._onMotion {doc}
Start measuring on an axis.

## _FigureCanvasWxBase._onLeave {doc}
Mouse has left the window.

## _FigureCanvasWxBase._onEnter {doc}
Mouse has entered the window.

## FigureCanvasWx.draw {lead}
Rendering to a Wx canvas using the deprecated Wx renderer.

## FigureCanvasWx.draw {doc}

        Render the figure using RendererWx instance renderer, or using a
        previously defined renderer if none is specified.
        

## FigureCanvasWx._print_image#assign:image {lead}
image is the object that we call SaveFile on.

## FigureCanvasWx._print_image#if:filetype == wx.BITMAP_TYPE_JPEG {lead}
set the JPEG quality appropriately.  Unfortunately, it is only
possible to set the quality on a wx.Image object.  So if we
are saving a JPEG, convert the wx.Bitmap to a wx.Image,
and set the quality.

## FigureCanvasWx._print_image#if:isinstance(filename, str) {lead}
Now that we have rendered into the bitmap, save it to the appropriate
file type and clean up.

## FigureCanvasWx._print_image#assign:self.bitmap~2 {lead}
Restore everything to normal

## FigureCanvasWx._print_image#if:self._isDrawn {lead}
Note: draw is required here since bits of state about the
last renderer are strewn about the artist draw methods.  Do
not remove the draw without first verifying that these have
been cleaned up.  The artist contains() methods will fail
otherwise.

## FigureFrameWx {lead}
\#######################################################################

The following functions and classes are for pylab compatibility
mode (matplotlib.pylab) and implement figure managers, etc...

\#######################################################################

## FigureFrameWx.__init__#if:wx.Platform == '__WXMSW__' {lead}
On non-Windows platform, explicitly set the position - fix
positioning bug on some Linux platforms

## FigureFrameWx.__init__#call:DEBUG_MSG {lead}
Frame will be sized later by the Fit method

## FigureFrameWx.__init__#call:self.sizer.Add/arg:self.canvas {post}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version

## FigureFrameWx.__init__#if:self.toolbar is not None/assign:tw, th {lead}
On Windows platform, default window size is incorrect, so set
toolbar width to figure width.

## FigureFrameWx.__init__#if:self.toolbar is not None/call:self.toolbar.SetSize {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## FigureFrameWx._onClose#call:Gcf.destroy/arg:self.num {post}
self.Destroy()

## FigureFrameWx.GetToolBar {doc}
Override wxFrame::GetToolBar as we don't have managed toolbar

## FigureFrameWx.Destroy#try/call:self.canvas.mpl_disconnect/arg:self.toolbar._idDrag {post}
Rationale for line above: see issue 2941338.

## FigureFrameWx.Destroy#try/except:AttributeError/pass {trail}
classic toolbar lacks the attribute

## FigureManagerWx {doc}

    This class contains the FigureCanvas and GUI frame

    It is instantiated by GcfWx whenever a new figure is created. GcfWx is
    responsible for managing multiple instances of FigureManagerWx.

    Attributes
    ----------
    canvas : `FigureCanvas`
        a FigureCanvasWx(wx.Panel) instance
    window : wxFrame
        a wxFrame instance - wxpython.org/Phoenix/docs/html/Frame.html

    

## FigureManagerWx.resize {doc}
Set the canvas size in pixels

## _load_bitmap {doc}

    Load a bitmap file from the backends/images subdirectory in which the
    matplotlib library is installed. The filename parameter should not
    contain any path information as this is determined automatically.

    Returns a wx.Bitmap object
    

## _set_frame_icon#assign:bundle {lead}
set frame icon

## MenuButtonWx {doc}

    wxPython does not permit a menu to be incorporated directly into a toolbar.
    This class simulates the effect by associating a pop-up menu with a button
    in the toolbar, and managing this as though it were a menu.
    

## MenuButtonWx._allId {lead}
First two menu items never change...

## MenuButtonWx._onMenuButton {doc}
Handle menu button pressed.

## MenuButtonWx._onMenuButton#call:evt.Skip {lead}
When menu returned, indicate selection in button

## MenuButtonWx._handleSelectAllAxes {doc}
Called when the 'select all axes' menu item is selected.

## MenuButtonWx._handleInvertAxesSelected {doc}
Called when the invert all menu item is selected

## MenuButtonWx._onMenuItemSelected {doc}
Called whenever one of the specific axis menu items is selected

## MenuButtonWx._onMenuItemSelected#call:self._toolbar.set_active {lead}
Lines above would be deleted based on svn tracker ID 2841525;
not clear whether this matters or not.

## MenuButtonWx.updateAxes {doc}
Ensures that there are entries for max_axis axes in the menu
        (selected by default).

## MenuButtonWx.getActiveAxes {doc}
Return a list of the selected axes.

## MenuButtonWx.updateButtonText {doc}
Update the list of selected axes in the menu button.

## NavigationToolbar2Wx.retinaFix {lead}
for now, use alternate zoom-rectangle drawing on all
Macs. N.B. In future versions of wx it may be possible to
detect Retina displays with window.GetContentScaleFactor()
and/or dc.GetContentScaleFactor()

## NavigationToolbar2Wx.configure_subplots#global:FigureManager {trail}
placates pyflakes: created by @_Backend.export

## NavigationToolbar2Wx.configure_subplots#call:FigureManager {lead}
Create a figure manager to manage things

## NavigationToolbar2Wx.configure_subplots#assign:sizer {lead}
Now put all into a sizer

## NavigationToolbar2Wx.configure_subplots#call:sizer.Add {lead}
This way of adding to sizer allows resizing

## NavigationToolbar2Wx.save_figure#assign:filetypes, exts, filter_index {lead}
Fetch the required filename and file type.

## NavigationToolbar2Wx.save_figure#if:dlg.ShowModal() == wx.ID_OK/if:ext in ('svg', 'pdf', 'ps', 'eps', 'png') and format != ext/call:_log.warning {lead}
looks like they forgot to set the image type drop
down, going with the extension.

## NavigationToolbar2Wx.release#if:self._active == 'ZOOM'/if:not self.retinaFix {lead}
When the mouse is released we reset the overlay and it
restores the former content to the window.

## NavigationToolbar2Wx.draw_rubberband#if:self.retinaFix {trail}
On Macs, use the following code

## NavigationToolbar2Wx.draw_rubberband#if:self.retinaFix/assign:rubberBandColor {lead}
wx.DCOverlay does not work properly on Retina displays.

## NavigationToolbar2Wx.draw_rubberband#assign:dc {lead}
Use an Overlay to draw a rubberband-like bounding box.

## NavigationToolbar2Wx.draw_rubberband#if:'wxMac' not in wx.PlatformInfo {lead}
Mac's DC is already the same as a GCDC, and it causes
problems with the overlay if we try to use an actual
wx.GCDC so don't try it.

## NavigationToolbar2Wx.draw_rubberband#assign:rubberBandColor {trail}
or load from config?

## NavigationToolbar2Wx.draw_rubberband#assign:color {lead}
Set a pen for the border

## NavigationToolbar2Wx.draw_rubberband#assign:r, g, b, a {lead}
use the same color, plus alpha for the brush

## StatusBarWx {doc}

    A status bar is added to _FigureFrame to allow measurements and the
    previously selected scroll function to be displayed as a user
    convenience.
    

## ToolbarWx {lead}
tools for matplotlib.backend_managers.ToolManager:

## StatusbarWx {doc}
for use with ToolManager

## ConfigureSubplotsWx.configure_subplots#assign:sizer {lead}
Now put all into a sizer

## ConfigureSubplotsWx.configure_subplots#call:sizer.Add {lead}
This way of adding to sizer allows resizing

## RubberbandWx~1 {lead}
on most platforms, use overlay

## RubberbandWx.draw_rubberband~1#if:self.wxoverlay is None {lead}
Use an Overlay to draw a rubberband-like bounding box.

## RubberbandWx.draw_rubberband~1#assign:rubberBandColor {trail}
or load from config?

## RubberbandWx.draw_rubberband~1#assign:color {lead}
Set a pen for the border

## RubberbandWx.draw_rubberband~1#assign:r, g, b, a {lead}
use the same color, plus alpha for the brush

## RubberbandWx~2 {lead}
on Mac OS retina displays DCOverlay does not work
and dc.SetLogicalFunction does not have an effect on any display
the workaround is to blit the full image for remove_rubberband

## RubberbandWx.draw_rubberband~2#assign:dc/arg:self.canvas {post}
this would be required if the Canvas is a ScrolledWindow,
which is not the case for now
self.PrepareDC(dc)

## RubberbandWx.draw_rubberband~2#if:self._rect {lead}
delete old rubberband

## RubberbandWx.draw_rubberband~2#call:dc.SetPen {lead}
draw new rubberband

## RubberbandWx.remove_rubberband~2#if:self.canvas.bitmap/call:dc.DrawBitmap/arg:self.canvas.bitmap {post}
 for testing the method on Windows, use this code instead:
img = self.canvas.bitmap.ConvertToImage()
bmp = img.ConvertToBitmap()
dc.DrawBitmap(bmp, 0, 0)

## _HelpDialog._instance {trail}
a reference to an open dialog singleton

## _HelpDialog.__init__#assign:bold {lead}
create and add the entries

## _HelpDialog.__init__#call:sizer.Add~1 {lead}
finalize layout, create button

## _HelpDialog.OnClose#assign:_HelpDialog._instance {trail}
remove global reference

## _HelpDialog.show#if:cls._instance {lead}
if no dialog is shown, create one; otherwise just re-raise it

## PrintoutWx#decorator:cbook.deprecated {lead}
< Additions for printing support: Matt Newville

## PrintoutWx {doc}

    Simple wrapper around wx Printout class -- all the real work
    here is scaling the matplotlib canvas bitmap to the current
    printer's definition.
    

## PrintoutWx.width {lead}
width, in inches of output figure (approximate)

## PrintoutWx.HasPage#return {lead}
current only supports 1 page print

## PrintoutWx.OnPrintPage#assign:ppw, pph {trail}
printer's pixels per in

## PrintoutWx.OnPrintPage#assign:pgw, pgh {trail}
page size in pixels

## PrintoutWx.OnPrintPage#assign:bgcolor {lead}
save current figure dpi resolution and bg color,
so that we can temporarily set them to the dpi of
the printer, and the bg color to white

## PrintoutWx.OnPrintPage#assign:vscale {lead}
draw the bitmap, scaled appropriately

## PrintoutWx.OnPrintPage#assign:self.canvas.figure.dpi~1 {lead}
set figure resolution,bg color for printer

## PrintoutWx.OnPrintPage#assign:page_scale {lead}
page may need additional scaling on preview

## PrintoutWx.OnPrintPage#assign:top_margin {lead}
get margin in pixels = (margin in in) * (pixels/in)

## PrintoutWx.OnPrintPage#assign:user_scale {lead}
set scale so that width of output is self.width inches
(assuming grw is size of graph in inches....)

## PrintoutWx.OnPrintPage#try {lead}
this cute little number avoid API inconsistencies in wx

## PrintoutWx.OnPrintPage#call:self.canvas.figure.set_facecolor~2 {lead}
restore original figure  resolution

## _BackendWx.new_figure_manager#assign:wxapp {lead}
Create a wx.App instance if it has not been created so far.

## _BackendWx.new_figure_manager#if:wxapp is None/assign:_BackendWx._theWxApp {lead}
Retain a reference to the app object so that it does not get
garbage collected.
