---
style: numpy
---

## _blit_tcl_name {lead}
Initialize to a non-empty string that is not a Tcl command

## TK_PHOTO_COMPOSITE_OVERLAY {trail}
apply transparency rules pixel-wise

## TK_PHOTO_COMPOSITE_SET {trail}
set image buffer directly

## _blit {doc}

    Thin wrapper to blit called via tkapp.call.

    *argsid* is a unique string identifier to fetch the correct arguments from
    the ``_blit_args`` dict, since arguments cannot be passed directly.
    

## blit {doc}

    Blit *aggimage* to *photoimage*.

    *offsets* is a tuple describing how to fill the ``offset`` field of the
    ``Tk_PhotoImageBlock`` struct: it should be (0, 1, 2, 3) for RGBA8888 data,
    (2, 1, 0, 3) for little-endian ARBG32 (i.e. GBRA8888) data and (1, 2, 3, 0)
    for big-endian ARGB32 (i.e. ARGB8888) data.

    If *bbox* is passed, it defines the region that gets blitted. That region
    will be composed with the previous data according to the alpha channel.
    Blitting will be clipped to pixels inside the canvas, including silently
    doing nothing if the *bbox* region is entirely outside the canvas.

    Tcl events must be dispatched to trigger a blit from a non-Tcl thread.
    

## blit#assign:args {lead~1}
NOTE: _tkagg.blit is thread unsafe and will crash the process if called
from a thread (GH#13293). Instead of blanking and blitting here,
use tkapp.call to post a cross-thread event if this function is called
from a non-Tcl thread.

## blit#assign:args {lead~2}
tkapp.call coerces all arguments to strings, so to avoid string parsing
within _blit, pack up the arguments into a global data structure.

## blit#assign:argsid {lead}
Need a unique key to avoid thread races.
Again, make the key a string to avoid string parsing in _blit.

## TimerTk {doc}
Subclass of `backend_bases.TimerBase` using Tk timer events.

## TimerTk._on_timer#if:not self._single and self._timer {lead}
Tk after() is only a single shot, so we need to add code here to
reset the timer if we're not operating in single shot mode.  However,
if _timer is None, this means that _timer_stop has been called; so
don't recreate the timer in that case.

## TimerTk._on_timer#if:not self._single and self._timer/if:self._interval > 0/else/assign:self._timer {lead}
Edge case: Tcl after 0 *prepends* events to the queue
so a 0 interval does not allow any other events to run.
This incantation is cancellable and runs as fast as possible
while also allowing events and drawing every frame. GH#18236

## FigureCanvasTk.__init__#for:name in "<Button-4>", "<Button-5>" {lead}
Mouse wheel on Linux generates button 4/5 events

## FigureCanvasTk.__init__#assign:root {lead}
Mouse wheel for windows goes to the window with the focus.
Since the canvas won't usually have the focus, bind the
event to the window containing the canvas instead.
See https://wiki.tcl-lang.org/3893 (mousewheel) for details

## FigureCanvasTk.__init__#assign:weakself {lead}
Prevent long-lived references via tkinter callback structure GH-24820

## FigureCanvasTk.__init__.filter_destroy {lead}
Can't get destroy events by binding to _tkcanvas. Therefore, bind
to the window and filter.

## FigureCanvasTk._update_device_pixel_ratio#assign:ratio {lead}
Tk gives scaling with respect to 72 DPI, but Windows screens are
scaled vs 96 dpi, and pixel ratio settings are given in whole
percentages, so round to 2 digits.

## FigureCanvasTk._update_device_pixel_ratio#if:self._set_device_pixel_ratio(ratio)/assign:w, h {lead}
The easiest way to resize the canvas is to resize the canvas
widget itself, since we implement all the logic for resizing the
canvas backing store on that event.

## FigureCanvasTk.resize#assign:dpival {lead}
compute desired figure size in inches

## FigureCanvasTk.draw_idle#if:self._idle_draw_id {lead}
docstring inherited

## FigureCanvasTk.get_tk_widget {doc}

        Return the Tk widget used to implement FigureCanvasTkAgg.

        Although the initial implementation uses a Tk canvas,  this routine
        is intended to hide that fact.
        

## FigureCanvasTk._event_mpl_coords#return {lead}
calling canvasx/canvasy allows taking scrollbars into account (i.e.
the top of the widget may have been scrolled out of view).

## FigureCanvasTk._event_mpl_coords#return/item:self.figure.bbox.height - self._tkcanvas.canvasy(event.y) {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasTk.button_press_event#call:self._tkcanvas.focus_set {lead}
set focus to the canvas so that it can receive keyboard events

## FigureCanvasTk.button_press_event#if:sys.platform == 'darwin' {trail}
2 and 3 are reversed.

## FigureCanvasTk.button_release_event#if:sys.platform == 'darwin' {trail}
2 and 3 are reversed.

## FigureCanvasTk.scroll_event_windows {doc}
MouseWheel event processor

## FigureCanvasTk.scroll_event_windows#assign:w {lead}
need to find the window that contains the mouse

## FigureCanvasTk._mpl_modifiers#assign:modifiers {lead}
add modifier keys to the key string. Bit details originate from
http://effbot.org/tkinterbook/tkinter-events-and-bindings.htm
BIT_SHIFT = 0x001; BIT_CAPSLOCK = 0x002; BIT_CONTROL = 0x004;
BIT_LEFT_ALT = 0x008; BIT_NUMLOCK = 0x010; BIT_RIGHT_ALT = 0x080;
BIT_MB_1 = 0x100; BIT_MB_2 = 0x200; BIT_MB_3 = 0x400;
In general, the modifier key is excluded from the modifier flag,
however this is not the case on "darwin", so double check that
we aren't adding repeat modifier flags to a modifier key.

## FigureCanvasTk._get_key#if:key is not None/if:"shift" in mods and unikey {lead}
shift is not added to the keys as this is already accounted for.

## FigureCanvasTk.new_timer#return {lead}
docstring inherited

## FigureCanvasTk.flush_events#call:self._tkcanvas.update {lead}
docstring inherited

## FigureCanvasTk.start_event_loop#if:timeout > 0 {lead}
docstring inherited

## FigureCanvasTk.stop_event_loop#if:self._event_loop_id {lead}
docstring inherited

## FigureManagerTk {doc}

    Attributes
    ----------
    canvas : `FigureCanvas`
        The FigureCanvas instance
    num : int or str
        The Figure number
    toolbar : tk.Toolbar
        The tk.Toolbar
    window : tk.Window
        The tk.Window
    

## FigureManagerTk.__init__#call:self.canvas._tkcanvas.pack {lead}
packing toolbar first, because if space is getting low, last packed
widget is getting shrunk first (-> the canvas)

## FigureManagerTk.__init__#assign:window_frame {lead}
If the window has per-monitor DPI awareness, then setup a Tk variable
to store the DPI, which will be updated by the C code, and the trace
will handle it on the Python side.

## FigureManagerTk.create_with_canvas#with:_restore_foreground_window_at_end() {lead}
docstring inherited

## FigureManagerTk.create_with_canvas#with:_restore_foreground_window_at_end()/assign:icon_fname {lead}
Put a Matplotlib icon on the window rather than the default tk
icon. See https://www.tcl.tk/man/tcl/TkCmd/wm.html#M50

`ImageTk` can be replaced with `tk` whenever the minimum
supported Tk version is increased to 8.6, as Tk 8.6+ natively
supports PNG images.

## FigureManagerTk.create_with_canvas#with:_restore_foreground_window_at_end()/try/except:Exception/call:_log.info {lead}
log the failure (due e.g. to Tk version), but carry on

## FigureManagerTk.resize#assign:max_size {trail}
the measured max on xorg 1.20.8 was 1_409_023

## FigureManagerTk.destroy.delayed_destroy {lead}
NOTE: events need to be flushed before issuing destroy (GH #9956),
however, self.window.update() can break user code. An async callback
is the safest way to achieve a complete draining of the event queue,
but it leaks if no tk event loop is running. Therefore we explicitly
check for an event loop and choose our best guess.

## FigureManagerTk.destroy#if:cbook._get_running_interactive_framework() == "tk"/call:self.window.after_idle {lead}
"after idle after 0" avoids Tcl error/race (GH #19940)

## NavigationToolbar2Tk.__init__ {doc}

        Parameters
        ----------
        canvas : `FigureCanvas`
            The figure canvas on which to operate.
        window : tk.Window
            The tk.Window which owns this toolbar.
        pack_toolbar : bool, default: True
            If True, add the toolbar to the parent's pack manager's packing
            list during initialization with ``side="bottom"`` and ``fill="x"``.
            If you want to use the toolbar with a different layout manager, use
            ``pack_toolbar=False``.
        

## NavigationToolbar2Tk.__init__#for:text, tooltip_text, image_file, callback in self.toolitems/if:text is None/call:self._Spacer {lead}
Add a spacer; return value is unused.

## NavigationToolbar2Tk.__init__#assign:label {lead}
This filler item ensures the toolbar is always at least two text
lines high. Otherwise the canvas gets redrawn as the mouse hovers
over images because those use two-line messages which resize the
toolbar.

## NavigationToolbar2Tk._rescale {doc}

        Scale all children of the toolbar to current DPI setting.

        Before this is called, the Tk scaling setting will have been updated to
        match the new DPI. Tk widgets do not update for changes to scaling, but
        all measurements made after the change will match the new scaling. Thus
        this function re-applies all the same sizes in points, which Tk will
        scale correctly to pixels.
        

## NavigationToolbar2Tk._rescale#for:widget in self.winfo_children()/if:isinstance(widget, (tk.Button, tk.Checkbutton))/if:hasattr(widget, '_image_file')/call:NavigationToolbar2Tk._set_image_for_button {lead}
Explicit class because ToolbarTk calls _rescale.

## NavigationToolbar2Tk._rescale#for:widget in self.winfo_children()/if:isinstance(widget, (tk.Button, tk.Checkbutton))/if:hasattr(widget, '_image_file')/else/pass {lead}
Text-only button is handled by the font setting instead.

## NavigationToolbar2Tk._rescale#for:widget in self.winfo_children()/if:isinstance(widget, (tk.Button, tk.Checkbutton))/elif:isinstance(widget, tk.Label)/pass {trail}
Text is handled by the font setting instead.

## NavigationToolbar2Tk._update_buttons_checked#for:text, mode in [('Zoom', _Mode.ZOOM), ('Pan', _Mode.PAN)] {lead}
sync button checkstates to match active mode

## NavigationToolbar2Tk._update_buttons_checked#for:text, mode in [('Zoom', _Mode.ZOOM), ('Pan', _Mode.PAN)]/if:text in self._buttons/if:self.mode == mode/call:self._buttons[text].select {trail}
NOT .invoke()

## NavigationToolbar2Tk.draw_rubberband#if:self.canvas._rubberband_rect_white {lead}
Block copied from remove_rubberband for backend_tools convenience.

## NavigationToolbar2Tk._set_image_for_button {doc}

        Set the image for a button based on its pixel size.

        The pixel size is determined by the DPI scaling of the window.
        

## NavigationToolbar2Tk._set_image_for_button#assign:path_regular {lead}
Allow _image_file to be relative to Matplotlib's "images" data
directory.

## NavigationToolbar2Tk._set_image_for_button._get_color {lead}
Nested functions because ToolbarTk calls  _Button.

## NavigationToolbar2Tk._set_image_for_button._get_color#return {lead}
`winfo_rgb` returns an (r, g, b) tuple in the range 0-65535

## NavigationToolbar2Tk._set_image_for_button#with:Image.open(path_large if (size > 24 and path_large.exists()) else path_regular) {lead}
Use the high-resolution (48x48 px) icon if it exists and is needed

## NavigationToolbar2Tk._set_image_for_button#with:Image.open(path_large if (size > 24 and path_large.exists()) else path_regular)/assign:im {lead}
assure a RGBA image as foreground color is RGB

## NavigationToolbar2Tk._set_image_for_button#with:Image.open(path_large if (size > 24 and path_large.exists()) else path_regular)/assign:foreground {lead}
create a version of the icon with the button's text color

## NavigationToolbar2Tk._set_image_for_button#if:_is_dark("background")/assign:image_kwargs {lead}
For Checkbuttons, we need to set `image` and `selectimage` at
the same time. Otherwise, when updating the `image` option
(such as when changing DPI), if the old `selectimage` has
just been overwritten, Tk will throw an error.

## NavigationToolbar2Tk._set_image_for_button#if:isinstance(button, tk.Checkbutton) and button.cget("selectcolor") != "" {lead}
Checkbuttons may switch the background to `selectcolor` in the
checked state, so check separately which image it needs to use in
that state to still ensure enough contrast with the background.

## NavigationToolbar2Tk._set_image_for_button#if:isinstance(button, tk.Checkbutton) and button.cget("selectcolor") != ""/if:self._windowingsystem != "x11"/else/assign:r1, g1, b1 {lead}
On X11, selectcolor isn't used directly for indicator-less
buttons. See `::tk::CheckEnter` in the Tk button.tcl source
code for details.

## NavigationToolbar2Tk._Button#if:not toggle/else/assign:var {lead}
There is a bug in tkinter included in some python 3.6 versions
that without this variable, produces a "visual" toggling of
other near checkbuttons
https://bugs.python.org/issue29402
https://bugs.python.org/issue25684

## NavigationToolbar2Tk._Button#if:image_file is not None/call:NavigationToolbar2Tk._set_image_for_button {lead}
Explicit class because ToolbarTk calls _Button.

## NavigationToolbar2Tk._Spacer#assign:s {lead}
Buttons are also 18pt high.

## NavigationToolbar2Tk.save_figure#assign:default_filetype_name {lead}
Tk doesn't provide a way to choose a default filetype,
so we just have to put it first

## NavigationToolbar2Tk.save_figure#assign:defaultextension {lead}
adding a default extension seems to break the
asksaveasfilename dialog when you choose various save types
from the dropdown.  Passing in the empty string seems to
work - JDH!
defaultextension = self.canvas.get_default_filetype()

## NavigationToolbar2Tk.save_figure#if:initialdir != "" {lead}
Save dir for next time, unless empty str (i.e., use cwd).

## NavigationToolbar2Tk.save_figure#try/call:self.canvas.figure.savefig {lead}
This method will handle the delegation to the correct type

## ToolTip {doc}

    Tooltip recipe from
    http://www.voidspace.org.uk/python/weblog/arch_d7_2006_07_01.shtml#e387
    

## ToolTip.showtip {doc}
Display text in tooltip window.

## ToolTip.showtip#try/call:tw.tk.call {lead}
For Mac OS
