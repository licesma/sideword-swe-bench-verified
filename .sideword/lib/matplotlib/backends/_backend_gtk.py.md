---
style: plain
---

## <module> {doc}

Common code for GTK3 and GTK4 backends.


## <module>#import:gi.repository {lead}
The GTK3/GTK4 backends will have already called `gi.require_version` to set
the desired GTK.

## _application {trail}
Placeholder

## _shutdown_application#for:win in app.get_windows() {lead}
The application might prematurely shut down if Ctrl-C'd out of IPython,
so close all windows.

## _shutdown_application#assign:app._created_by_matplotlib {lead}
The PyGObject wrapper incorrectly thinks that None is not allowed, or we
would call this:
Gio.Application.set_default(None)
Instead, we set this property and ignore default applications with it:

## _create_application#if:_application is None/if:app is None or getattr(app, '_created_by_matplotlib', False)/if:not mpl._c_internal_utils.display_is_valid() {lead}
display_is_valid returns False only if on Linux and neither X11
nor Wayland display can be opened.

## _create_application#if:_application is None/if:app is None or getattr(app, '_created_by_matplotlib', False)/call:_application.connect~1 {lead}
The activate signal must be connected, but we don't care for
handling it, since we don't do any remote processing.

## TimerGTK {doc}
Subclass of `.TimerBase` using GTK timer events.

## TimerGTK._timer_start#call:self._timer_stop {lead}
Need to stop it, otherwise we potentially leak a timer id that will
never be stopped.

## TimerGTK._timer_set_interval#if:self._timer is not None {lead}
Only stop and restart it if the timer has already been started.

## TimerGTK._on_timer#if:self.callbacks and not self._single {lead}
Gtk timeout_add() requires that the callback returns True if it
is to be called again.

## _FigureManagerGTK {doc}

    Attributes
    ----------
    canvas : `FigureCanvas`
        The FigureCanvas instance
    num : int or str
        The Figure number
    toolbar : Gtk.Toolbar or Gtk.Box
        The toolbar
    vbox : Gtk.VBox
        The Gtk.VBox containing the canvas and toolbar
    window : Gtk.Window
        The Gtk.Window
    

## _FigureManagerGTK.__init__#assign:w, h {lead}
calculate size for window

## _FigureManagerGTK.destroy#if:self._destroying/return {lead}
Otherwise, this can be called twice when the user presses 'q',
which calls Gcf.destroy(self), then this destroy(), then triggers
Gcf.destroy(self) once again via
`connect("destroy", lambda *args: Gcf.destroy(self))`.

## _FigureManagerGTK.start_main_loop#try/call:_application.run {trail}
Quits when all added windows close.

## _FigureManagerGTK.start_main_loop#try/except:KeyboardInterrupt/assign:context {lead}
Ensure all windows can process their close event from
_shutdown_application.

## _FigureManagerGTK.start_main_loop#try/finally/assign:_application {lead}
Running after quit is undefined, so create a new one next time.

## _FigureManagerGTK.show#call:self.window.show {lead}
show the figure window

## _FigureManagerGTK.show#if:mpl.rcParams["figure.raise_window"]/if:getattr(self.window, meth_name)()/else/call:_api.warn_external {lead}
If this is called by a callback early during init,
self.window (a GtkWindow) may not have an associated
low-level GdkWindow (on GTK3) or GdkSurface (on GTK4) yet,
and present() would crash.

## _FigureManagerGTK.resize#if:self._gtk_ver >= 4 or canvas_size.width == canvas_size.height == 1/call:self.window.set_default_size {lead}
A canvas size of (1, 1) cannot exist in most cases, because
window decorations would prevent such a small window. This call
must be before the window has been mapped and widgets have been
sized, so just change the window's starting size.

## _NavigationToolbar2GTK.set_message {lead}
Must be implemented in GTK3/GTK4 backends:
* __init__
* save_figure
