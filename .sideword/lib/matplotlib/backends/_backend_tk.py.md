---
style: plain
---

## PIXELS_PER_INCH {lead}
the true dots per inch on the screen; should be display dependent
see http://groups.google.com/groups?q=screen+dpi+x11&hl=en&lr=&ie=UTF-8&oe=UTF-8&safe=off&selm=7077.26e81ad5%40swift.cs.tcd.ie&rnum=5 for some info about screen dpi

## blit {doc}

    Blit *aggimage* to *photoimage*.

    *offsets* is a tuple describing how to fill the ``offset`` field of the
    ``Tk_PhotoImageBlock`` struct: it should be (0, 1, 2, 3) for RGBA8888 data,
    (2, 1, 0, 3) for little-endian ARBG32 (i.e. GBRA8888) data and (1, 2, 3, 0)
    for big-endian ARGB32 (i.e. ARGB8888) data.

    If *bbox* is passed, it defines the region that gets blitted.
    

## TimerTk {doc}

    Subclass of :class:`backend_bases.TimerBase` that uses Tk's timer events.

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

    

## TimerTk._on_timer#if:not self._single and self._timer {lead}
Tk after() is only a single shot, so we need to add code here to
reset the timer if we're not operating in single shot mode.  However,
if _timer is None, this means that _timer_stop has been called; so
don't recreate the timer in that case.

## FigureCanvasTk.__init__#for:name in "<Button-4>", "<Button-5>" {lead}
Mouse wheel on Linux generates button 4/5 events

## FigureCanvasTk.__init__#assign:root {lead}
Mouse wheel for windows goes to the window with the focus.
Since the canvas won't usually have the focus, bind the
event to the window containing the canvas instead.
See http://wiki.tcl.tk/3893 (mousewheel) for details

## FigureCanvasTk.__init__.filter_destroy {lead}
Can't get destroy events by binding to _tkcanvas. Therefore, bind
to the window and filter.

## FigureCanvasTk.resize#assign:dpival {lead}
compute desired figure size in inches

## FigureCanvasTk.resize#call:self._update_pointer_position {lead}
a resizing will in general move the pointer position
relative to the canvas, so process it as a motion notify
event.  An intended side effect of this call is to allow
window raises (which trigger a resize) to get the cursor
position to the mpl event framework so key presses which are
over the axes will work w/o clicks or explicit motion

## FigureCanvasTk._update_pointer_position {doc}

        Figure out if we are inside the canvas or not and update the
        canvas enter/leave events
        

## FigureCanvasTk._update_pointer_position#param:self {post}
if the pointer if over the canvas, set the lastx and lasty
attrs of the canvas so it can process event w/o mouse click
or move

## FigureCanvasTk._update_pointer_position#assign:xw {lead}
the window's upper, left coords in screen coords

## FigureCanvasTk._update_pointer_position#assign:xp, yp {lead}
the pointer's location in screen coords

## FigureCanvasTk._update_pointer_position#assign:xc {lead}
not figure out the canvas coordinates of the pointer

## FigureCanvasTk._update_pointer_position#assign:yc~2 {lead}
flip top/bottom

## FigureCanvasTk._update_pointer_position#if:1 {lead~1}
JDH: this method was written originally to get the pointer
location to the backend lastx and lasty attrs so that events
like KeyEvent can be handled without mouse events.  e.g., if
the cursor is already above the axes, then key presses like
'g' should toggle the grid.  In order for this to work in
backend_bases, the canvas needs to know _lastx and _lasty.
There are three ways to get this info the canvas:

1) set it explicitly

2) call enter/leave events explicitly.  The downside of this
   in the impl below is that enter could be repeatedly
   triggered if the mouse is over the axes and one is
   resizing with the keyboard.  This is not entirely bad,
   because the mouse position relative to the canvas is
   changing, but it may be surprising to get repeated entries
   without leaves

3) process it as a motion notify event.  This also has pros
   and cons.  The mouse is moving relative to the window, but
   this may surprise an event handler writer who is getting
  motion_notify_events even if the mouse has not moved

## FigureCanvasTk._update_pointer_position#if:1 {lead~2}
here are the three scenarios

## FigureCanvasTk._update_pointer_position#if:1/assign:self._lastx, self._lasty {lead}
just manually set it

## FigureCanvasTk._update_pointer_position#if:1/elif:0~1/call:FigureCanvasBase.motion_notify_event {lead}
alternate implementation: process it as a motion

## FigureCanvasTk._update_pointer_position#if:1/elif:0~2/if:self.figure.bbox.contains(xc, yc) {lead}
alternate implementation -- process enter/leave events
instead of motion/notify

## FigureCanvasTk.draw_idle#if:not self._idle {lead}
docstring inherited

## FigureCanvasTk.get_tk_widget {doc}
Return the Tk widget used to implement FigureCanvasTkAgg.
        Although the initial implementation uses a Tk canvas,  this routine
        is intended to hide that fact.
        

## FigureCanvasTk.motion_notify_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasTk.enter_notify_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasTk.button_press_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasTk.button_press_event#if:sys.platform == 'darwin'/if:num == 2 {lead}
2 and 3 were reversed on the OSX platform I tested under tkagg.

## FigureCanvasTk.button_release_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasTk.button_release_event#if:sys.platform == 'darwin'/if:num == 2 {lead}
2 and 3 were reversed on the OSX platform I tested under tkagg.

## FigureCanvasTk.scroll_event_windows {doc}
MouseWheel event processor

## FigureCanvasTk.scroll_event_windows#assign:w {lead}
need to find the window that contains the mouse

## FigureCanvasTk._get_key#if:sys.platform == 'win32' {lead}
add modifier keys to the key string. Bit details originate from
http://effbot.org/tkinterbook/tkinter-events-and-bindings.htm
BIT_SHIFT = 0x001; BIT_CAPSLOCK = 0x002; BIT_CONTROL = 0x004;
BIT_LEFT_ALT = 0x008; BIT_NUMLOCK = 0x010; BIT_RIGHT_ALT = 0x080;
BIT_MB_1 = 0x100; BIT_MB_2 = 0x200; BIT_MB_3 = 0x400;
In general, the modifier key is excluded from the modifier flag,
however this is not the case on "darwin", so double check that
we aren't adding repeat modifier flags to a modifier key.

## FigureCanvasTk._get_key#if:key is not None/for:bitmask, prefix, key_name in modifiers {lead}
shift is not added to the keys as this is already accounted for

## FigureCanvasTk.new_timer#return {lead}
docstring inherited

## FigureCanvasTk.flush_events#call:self._master.update {lead}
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

    

## FigureManagerTk.toolmanager {lead}
If using toolmanager it has to be present when initializing the
toolbar

## FigureManagerTk.toolbar {lead}
packing toolbar first, because if space is getting low, last packed
widget is getting shrunk first (-> the canvas)

## FigureManagerTk.show {doc}

        this function doesn't segfault but causes the
        PyEval_RestoreThread: NULL state bug on win32
        

## FigureManagerTk.show#with:_restore_foreground_window_at_end()/call:self.canvas.manager.window.attributes~1 {lead}
Raise the new window.

## FigureManagerTk.destroy#if:self.window is not None/if:self.canvas._idle_callback {lead}
self.toolbar.destroy()

## NavigationToolbar2Tk {doc}

    Attributes
    ----------
    canvas : `FigureCanvas`
        the figure canvas on which to operate
    win : tk.Window
        the tk.Window which owns this toolbar

    

## NavigationToolbar2Tk.window {lead}
Avoid using self.window (prefer self.canvas.get_tk_widget().master),
so that Tool implementations can reuse the methods.

## NavigationToolbar2Tk._Spacer#assign:s {lead}
Buttons are 30px high. Make this 26px tall +2px padding to center it.

## NavigationToolbar2Tk._init_toolbar#call:self.update {trail}
Make axes menu

## NavigationToolbar2Tk._init_toolbar#for:text, tooltip_text, image_file, callback in self.toolitems/if:text is None/call:self._Spacer {lead}
Add a spacer; return value is unused.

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
Display text in tooltip window

## ToolTip.showtip#try/call:tw.tk.call {lead}
For Mac OS

## ToolbarTk._Button#if:not toggle/else/assign:var {lead}
There is a bug in tkinter included in some python 3.6 versions
that without this variable, produces a "visual" toggling of
other near checkbuttons
https://bugs.python.org/issue29402
https://bugs.python.org/issue25684

## _BackendTk.new_figure_manager_given_figure {doc}

        Create a new figure manager instance for the given figure.
        

## _BackendTk.new_figure_manager_given_figure#with:_restore_foreground_window_at_end()/assign:icon_fname {lead}
Put a mpl icon on the window rather than the default tk icon.
Tkinter doesn't allow colour icons on linux systems, but tk>=8.5
has a iconphoto command which we call directly. Source:
http://mail.python.org/pipermail/tkinter-discuss/2006-November/000954.html

## _BackendTk.new_figure_manager_given_figure#with:_restore_foreground_window_at_end()/try/except:Exception/call:_log.info {lead}
log the failure (due e.g. to Tk version), but carry on
