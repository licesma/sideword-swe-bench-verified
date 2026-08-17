---
style: plain
---

## <module>#try~2/call:gi.require_version {lead}
:raises ValueError: If module/version is already loaded, already
required, or unavailable.

## <module>#try~2/except:ValueError/raise:ImportError {lead}
in this case we want to re-raise as ImportError so the
auto-backend selection logic correctly skips.

## PIXELS_PER_INCH {lead}
the true dots per inch on the screen; should be display dependent
see http://groups.google.com/groups?q=screen+dpi+x11&hl=en&lr=&ie=UTF-8&oe=UTF-8&safe=off&selm=7077.26e81ad5%40swift.cs.tcd.ie&rnum=5 for some info about screen dpi

## <module>#try~3/except:TypeError/raise:ImportError {lead}
Happens when running headless.  Convert to ImportError to cooperate with
backend switching.

## TimerGTK3 {doc}

    Subclass of :class:`backend_bases.TimerBase` using GTK3 for timer events.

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

    

## TimerGTK3._timer_start#call:self._timer_stop {lead}
Need to stop it, otherwise we potentially leak a timer id that will
never be stopped.

## TimerGTK3._timer_set_interval#if:self._timer is not None {lead}
Only stop and restart it if the timer has already been started

## TimerGTK3._on_timer#if:self.callbacks and not self._single {lead}
Gtk timeout_add() requires that the callback returns True if it
is to be called again.

## FigureCanvasGTK3.event_mask {lead}
Setting this as a static constant prevents
this resulting expression from leaking

## FigureCanvasGTK3.destroy#call:self.close_event {lead}
Gtk.DrawingArea.destroy(self)

## FigureCanvasGTK3.scroll_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasGTK3.scroll_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.button_press_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasGTK3.button_press_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.button_release_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasGTK3.button_release_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.key_press_event#return {trail}
stop event propagation

## FigureCanvasGTK3.key_release_event#return {trail}
stop event propagation

## FigureCanvasGTK3.motion_notify_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasGTK3.motion_notify_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.enter_notify_event#assign:y {lead}
flipy so y=0 is bottom of canvas

## FigureCanvasGTK3.configure_event#if:w < 3 or h < 3/return {trail}
empty fig

## FigureCanvasGTK3.configure_event#assign:dpi {lead}
resize the figure (in inches)

## FigureCanvasGTK3.configure_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.on_draw_event#pass {lead}
to be overwritten by GTK3Agg or GTK3Cairo

## FigureCanvasGTK3.draw#if:self.is_drawable() {lead}
docstring inherited

## FigureCanvasGTK3.draw_idle#if:self._idle_draw_id != 0 {lead}
docstring inherited

## FigureCanvasGTK3.new_timer#return {lead}
docstring inherited

## FigureCanvasGTK3.flush_events#call:Gdk.threads_enter {lead}
docstring inherited

## FigureManagerGTK3 {doc}

    Attributes
    ----------
    canvas : `FigureCanvas`
        The FigureCanvas instance
    num : int or str
        The Figure number
    toolbar : Gtk.Toolbar
        The Gtk.Toolbar
    vbox : Gtk.VBox
        The Gtk.VBox containing the canvas and toolbar
    window : Gtk.Window
        The Gtk.Window

    

## FigureManagerGTK3.__init__#try/except:Exception/call:_log.info {lead}
Some versions of gtk throw a glib.GError but not all, so I am not
sure how to catch it.  I am unhappy doing a blanket catch here,
but am not sure what a better way is - JDH

## FigureManagerGTK3.__init__#assign:w {lead}
calculate size for window

## FigureManagerGTK3.show#call:self.window.show {lead}
show the figure window

## FigureManagerGTK3._get_toolbar#if:rcParams['toolbar'] == 'toolbar2' {lead}
must be inited after the window, drawingArea and figure
attrs are set

## FigureManagerGTK3._get_toolmanager#if:rcParams['toolbar'] == 'toolmanager' {lead}
must be initialised after toolbar has been set

## FigureManagerGTK3.resize {doc}
set the canvas size in pixels

## FigureManagerGTK3.resize#call:self.window.resize {lead}
_, _, cw, ch = self.canvas.allocation
_, _, ww, wh = self.window.allocation
self.window.resize (width-cw+ww, height-ch+wh)

## NavigationToolbar2GTK3.draw_rubberband {doc}
adapted from http://aspn.activestate.com/ASPN/Cookbook/Python/Recipe/189744

## NavigationToolbar2GTK3.draw_rubberband#call:self.canvas.draw {lead}
todo: instead of redrawing the entire figure, copy the part of
the figure that was covered by the previous rubberband rectangle

## NavigationToolbar2GTK3.save_figure#assign:ff {trail}
Doesn't autoadjust to filename :/

## NavigationToolbar2GTK3.save_figure#if:rcParams['savefig.directory'] {lead}
Save dir for next time, unless empty str (which means use cwd).

## NavigationToolbar2GTK3.configure_subplots#try/except:Exception/pass {lead}
we presumably already logged a message on the
failure of the main plot, don't keep reporting

## FileChooserDialog {doc}
GTK+ file selector which remembers the last file/directory
    selected and presents the user with a menu of supported image formats
    

## FileChooserDialog.__init__#call:self.set_current_folder {lead}
create an extra widget to list supported image formats

## FileChooserDialog.__init__.cb_cbox_changed {doc}
File extension changed

## ConfigureSubplotsGTK3.init_window#try/except:Exception/pass {lead}
we presumably already logged a message on the
failure of the main plot, don't keep reporting

## HelpGTK3._normalize_shortcut {doc}

        Convert Matplotlib key presses to GTK+ accelerator identifiers.

        Related to `FigureCanvasGTK3._get_key`.
        

## HelpGTK3._show_shortcuts_window#for:name, tool in sorted(self.toolmanager.tools.items())/assign:group {lead}
Putting everything in a separate group allows GTK to
automatically split them into separate columns/pages, which is
useful because we have lots of shortcuts, some with many keys
that are very wide.

## HelpGTK3._show_shortcuts_window#for:name, tool in sorted(self.toolmanager.tools.items())/call:group.forall {lead}
A hack to remove the title since we have no group naming.

## HelpGTK3._show_shortcuts_window#for:name, tool in sorted(self.toolmanager.tools.items())/assign:shortcut/arg:accelerator/arg:self._normalize_shortcut(key) for key in self.toolmanager.get_tool_keymap(name) if 'cmd+' not in key {lead}
Will never be sent:

## HelpGTK3._show_shortcuts_window#call:section.show {trail}
Must be done explicitly before add!

## <module>#if:sys.platform == 'win32' {lead}
Define the file to use as the GTk icon

## error_msg_gtk#if:parent is not None {trail}
find the toplevel Gtk.Window
