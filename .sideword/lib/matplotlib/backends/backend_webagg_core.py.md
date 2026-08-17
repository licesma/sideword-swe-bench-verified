---
style: plain
---

## <module> {doc}

Displays Agg images in the browser, with interactivity


## <module> {lead}
The WebAgg backend is divided into two modules:

- `backend_webagg_core.py` contains code necessary to embed a WebAgg
  plot inside of a web application, and communicate in an abstract
  way over a web socket.

- `backend_webagg.py` contains a concrete implementation of a basic
  application, implemented with tornado.

## _SHIFT_LUT {lead}
http://www.cambiaresearch.com/articles/15/javascript-char-codes-key-codes

## _handle_key {doc}
Handle key codes

## _handle_key#if:65 <= code <= 90 {lead}
letter keys

## _handle_key#if:65 <= code <= 90/elif:48 <= code <= 57 {lead}
number keys

## _handle_key#if:65 <= code <= 90/elif:112 <= code <= 123 {lead}
function keys

## _handle_key#if:65 <= code <= 90/elif:96 <= code <= 105 {lead}
number pad keys

## _handle_key#if:65 <= code <= 90/elif:code in _SHIFT_LUT and 'shift+' in key {lead}
keys with shift alternatives

## FigureCanvasWebAggCore._png_is_old {lead}
Set to True when the renderer contains data that is newer
than the PNG buffer.

## FigureCanvasWebAggCore._force_full {lead}
Set to True by the `refresh` message so that the next frame
sent to the clients will be a full frame.

## FigureCanvasWebAggCore._current_image_mode {lead}
Store the current image mode so that at any point, clients can
request the information. This should be changed by calling
self.set_image_mode(mode) so that the notification can be given
to the connected clients.

## FigureCanvasWebAggCore._dpi_ratio {lead}
Store the DPI ratio of the browser.  This is the scaling that
occurs automatically for all images on a HiDPI display.

## FigureCanvasWebAggCore.show#import:matplotlib.pyplot {lead}
show the figure window

## FigureCanvasWebAggCore.draw#try/finally/call:self.manager.refresh_all {trail}
Swap the frames.

## FigureCanvasWebAggCore.set_image_mode {doc}

        Set the image mode for any subsequent images which will be sent
        to the clients. The modes may currently be either 'full' or 'diff'.

        Note: diff images may not contain transparency, therefore upon
        draw this mode may be changed if the resulting image has any
        transparent component.
        

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:buff~1 {lead}
The buffer is created as type uint32 so that entire
pixels can be compared in one numpy call, rather than
needing to compare each plane separately.

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:pixels {lead}
If any pixels have transparency, we need to force a full
draw as we cannot overlay new on top of old.

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:buff~2 {lead}
TODO: We should write a new version of write_png that
handles the differencing inline

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:self._renderer, self._last_renderer {lead}
Swap the renderer frames

## FigureCanvasWebAggCore.get_renderer#assign:_, _, w, h {lead}
Mirrors super.get_renderer, but caches the old one
so that we can do things such as produce a diff image
in get_diff_image

## FigureCanvasWebAggCore.handle_ack#pass {lead}
Network latency tends to decrease if traffic is flowing
in both directions.  Therefore, the browser sends back
an "ack" message after each image frame is received.
This could also be used as a simple sanity check in the
future, but for now the performance increase is enough
to justify it, even if the server does nothing with it.

## FigureCanvasWebAggCore._handle_mouse#assign:button {lead}
Javascript button numbers and matplotlib button numbers are
off by 1

## FigureCanvasWebAggCore._handle_mouse#if:button == 2 {lead}
The right mouse button pops up a context menu, which
doesn't work very well, so use the middle mouse button
instead.  It doesn't seem that it's possible to disable
the context menu in recent versions of Chrome.  If this
is resolved, please also adjust the docstring in MouseEvent.

## FigureCanvasWebAggCore.handle_toolbar_button#call:getattr(self.toolbar, event['name']) {lead}
TODO: Be more suspicious of the input

## FigureCanvasWebAggCore.handle_resize#call:fig.set_size_inches {lead}
An attempt at approximating the figure size in pixels.

## FigureCanvasWebAggCore.handle_resize#assign:self._png_is_old {lead}
Acknowledge the resize, and force the viewer to update the
canvas size to the figure's new size (which is hopefully
identical or within a pixel or so).

## FigureCanvasWebAggCore.handle_send_image_mode#call:self.send_event {lead}
The client requests notification of what the current image mode is.

## FigureCanvasWebAggCore.handle_set_dpi_ratio#if:dpi_ratio != self._dpi_ratio/if:not hasattr(self.figure, '_original_dpi') {lead}
We don't want to scale up the figure dpi more than once.

## NavigationToolbar2WebAgg.toolitems {lead}
Use the standard toolbar items + download button

## NavigationToolbar2WebAgg.save_figure {doc}
Save the current figure

## FigureManagerWebAgg.add_web_socket {lead}
The following methods are specific to FigureManagerWebAgg

## FigureManagerWebAgg.get_javascript#for:filetype, ext in sorted(FigureCanvasWebAggCore. get_supported_filetypes_grouped(). items())/if:not ext[0] == 'pgf' {trail}
pgf does not support BytesIO

## TimerTornado._timer_set_interval#if:self._timer is not None {lead}
Only stop and restart it if the timer has already been started
