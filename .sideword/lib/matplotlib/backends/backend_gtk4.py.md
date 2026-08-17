---
style: plain
---

## <module>#try~2/call:gi.require_version {lead}
:raises ValueError: If module/version is already loaded, already
required, or unavailable.

## <module>#try~2/except:ValueError/raise:ImportError {lead}
in this case we want to re-raise as ImportError so the
auto-backend selection logic correctly skips.

## FigureCanvasGTK4.__init__#call:click.set_button/arg:0 {trail}
All buttons.

## FigureCanvasGTK4.pick#call:FigureCanvasBase.pick {lead}
GtkWidget defines pick in GTK4, so we need to override here to work
with the base implementation we want.

## FigureCanvasGTK4.set_cursor#call:self.set_cursor_from_name {lead}
docstring inherited

## FigureCanvasGTK4._mouse_event_coords {doc}

        Calculate mouse coordinates in physical pixels.

        GTK use logical pixels, but the figure is scaled to physical pixels for
        rendering.  Transform to physical pixels so that all of the down-stream
        transforms work as expected.

        Also, the origin is different and needs to be corrected.
        

## FigureCanvasGTK4._mouse_event_coords#assign:y {lead}
flip y so y=0 is bottom of canvas

## FigureCanvasGTK4._update_device_pixel_ratio#if:self._set_device_pixel_ratio(self.get_scale_factor()) {lead}
We need to be careful in cases with mixed resolution displays if
device_pixel_ratio changes.

## FigureCanvasGTK4._draw_rubberband#call:self.queue_draw {lead}
TODO: Only update the rubberband area.

## FigureCanvasGTK4._post_draw#call:ctx.move_to~1 {lead}
Draw the lines from x0, y0 towards x1, y1 so that the
dashes don't "jump" when moving the zoom box.

## FigureCanvasGTK4.on_draw_event#pass {lead}
to be overwritten by GTK4Agg or GTK4Cairo

## FigureCanvasGTK4.draw#if:self.is_drawable() {lead}
docstring inherited

## FigureCanvasGTK4.draw_idle#if:self._idle_draw_id != 0 {lead}
docstring inherited

## FigureCanvasGTK4.flush_events#assign:context {lead}
docstring inherited

## NavigationToolbar2GTK4.__init__#for:text, tooltip_text, image_file, callback in self.toolitems/assign:button._signal_handler {lead}
Save the handler id, so that we can block it as needed.

## NavigationToolbar2GTK4.__init__#assign:label {lead}
This filler item ensures the toolbar is always at least two text
lines high. Otherwise the canvas gets redrawn as the mouse hovers
over images because those use two-line messages which resize the
toolbar.

## NavigationToolbar2GTK4.__init__#call:label.set_hexpand/arg:True {trail}
Push real message to the right.

## NavigationToolbar2GTK4._save_dialog {trail}
Must keep a reference.

## NavigationToolbar2GTK4.save_figure#assign:formats~2 {lead}
Setting the choice doesn't always work, so make sure the default
format is first.

## NavigationToolbar2GTK4.save_figure.on_response#if:mpl.rcParams['savefig.directory'] {lead}
Save dir for next time, unless empty str (which means use cwd).

## ToolbarGTK4._tool_box {lead}
Tool items are created later, but must appear before the message.

## ToolbarGTK4.__init__#assign:label {lead}
This filler item ensures the toolbar is always at least two text
lines high. Otherwise the canvas gets redrawn as the mouse hovers
over images because those use two-line messages which resize the
toolbar.

## ToolbarGTK4.__init__#call:label.set_hexpand/arg:True {trail}
Push real message to the right.

## HelpGTK4._normalize_shortcut {doc}

        Convert Matplotlib key presses to GTK+ accelerator identifiers.

        Related to `FigureCanvasGTK4._get_key`.
        

## HelpGTK4._is_valid_shortcut {doc}

        Check for a valid shortcut to be displayed.

        - GTK will never send 'cmd+' (see `FigureCanvasGTK4._get_key`).
        - The shortcut window only shows keyboard shortcuts, not mouse buttons.
        

## HelpGTK4.trigger#for:name, tool in sorted(self.toolmanager.tools.items())/assign:group {lead}
Putting everything in a separate group allows GTK to
automatically split them into separate columns/pages, which is
useful because we have lots of shortcuts, some with many keys
that are very wide.

## HelpGTK4.trigger#for:name, tool in sorted(self.toolmanager.tools.items())/assign:child {lead}
A hack to remove the title since we have no group naming.
