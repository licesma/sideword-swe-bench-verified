---
style: plain
---

## <module>#try~2/call:gi.require_version {lead}
:raises ValueError: If module/version is already loaded, already
required, or unavailable.

## <module>#try~2/except:ValueError/raise:ImportError {lead}
in this case we want to re-raise as ImportError so the
auto-backend selection logic correctly skips.

## __getattr__#decorator:_api.caching_module_getattr {trail}
module-level deprecations

## FigureCanvasGTK3.event_mask {lead}
Setting this as a static constant prevents
this resulting expression from leaking

## FigureCanvasGTK3.set_cursor#assign:window {lead}
docstring inherited

## FigureCanvasGTK3._mpl_coords {doc}

        Convert the position of a GTK event, or of the current cursor position
        if *event* is None, to Matplotlib coordinates.

        GTK use logical pixels, but the figure is scaled to physical pixels for
        rendering.  Transform to physical pixels so that all of the down-stream
        transforms work as expected.

        Also, the origin is different and needs to be corrected.
        

## FigureCanvasGTK3._mpl_coords#assign:y {lead}
flip y so y=0 is bottom of canvas

## FigureCanvasGTK3.scroll_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.button_press_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.button_release_event#return {trail}
finish event propagation?

## FigureCanvasGTK3.key_press_event#return {trail}
stop event propagation

## FigureCanvasGTK3.key_release_event#return {trail}
stop event propagation

## FigureCanvasGTK3.motion_notify_event#return {trail}
finish event propagation?

## FigureCanvasGTK3._update_device_pixel_ratio#if:self._set_device_pixel_ratio(self.get_scale_factor()) {lead}
We need to be careful in cases with mixed resolution displays if
device_pixel_ratio changes.

## FigureCanvasGTK3._update_device_pixel_ratio#if:self._set_device_pixel_ratio(self.get_scale_factor())/call:self.queue_resize {lead}
The easiest way to resize the canvas is to emit a resize event
since we implement all the logic for resizing the canvas for that
event.

## FigureCanvasGTK3.configure_event#if:w < 3 or h < 3/return {trail}
empty fig

## FigureCanvasGTK3.configure_event#assign:dpi {lead}
resize the figure (in inches)

## FigureCanvasGTK3.configure_event#return {trail}
finish event propagation?

## FigureCanvasGTK3._draw_rubberband#call:self.queue_draw {lead}
TODO: Only update the rubberband area.

## FigureCanvasGTK3._post_draw#call:ctx.move_to~1 {lead}
Draw the lines from x0, y0 towards x1, y1 so that the
dashes don't "jump" when moving the zoom box.

## FigureCanvasGTK3.on_draw_event#pass {lead}
to be overwritten by GTK3Agg or GTK3Cairo

## FigureCanvasGTK3.draw#if:self.is_drawable() {lead}
docstring inherited

## FigureCanvasGTK3.draw_idle#if:self._idle_draw_id != 0 {lead}
docstring inherited

## FigureCanvasGTK3.flush_events#assign:context {lead}
docstring inherited

## NavigationToolbar2GTK3.__init__#for:text, tooltip_text, image_file, callback in self.toolitems/assign:button._signal_handler {lead}
Save the handler id, so that we can block it as needed.

## NavigationToolbar2GTK3.__init__#assign:toolitem~1 {lead}
This filler item ensures the toolbar is always at least two text
lines high. Otherwise the canvas gets redrawn as the mouse hovers
over images because those use two-line messages which resize the
toolbar.

## NavigationToolbar2GTK3.__init__#call:toolitem.set_expand/arg:True {trail}
Push real message to the right.

## NavigationToolbar2GTK3.save_figure#assign:ff {trail}
Doesn't autoadjust to filename :/

## NavigationToolbar2GTK3.save_figure#if:mpl.rcParams['savefig.directory'] {lead}
Save dir for next time, unless empty str (which means use cwd).

## HelpGTK3._normalize_shortcut {doc}

        Convert Matplotlib key presses to GTK+ accelerator identifiers.

        Related to `FigureCanvasGTK3._get_key`.
        

## HelpGTK3._is_valid_shortcut {doc}

        Check for a valid shortcut to be displayed.

        - GTK will never send 'cmd+' (see `FigureCanvasGTK3._get_key`).
        - The shortcut window only shows keyboard shortcuts, not mouse buttons.
        

## HelpGTK3._show_shortcuts_window#for:name, tool in sorted(self.toolmanager.tools.items())/assign:group {lead}
Putting everything in a separate group allows GTK to
automatically split them into separate columns/pages, which is
useful because we have lots of shortcuts, some with many keys
that are very wide.

## HelpGTK3._show_shortcuts_window#for:name, tool in sorted(self.toolmanager.tools.items())/call:group.forall {lead}
A hack to remove the title since we have no group naming.

## HelpGTK3._show_shortcuts_window#call:section.show {trail}
Must be done explicitly before add!

## error_msg_gtk#if:parent is not None {trail}
find the toplevel Gtk.Window
