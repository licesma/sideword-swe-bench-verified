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
  application, implemented with asyncio.

## _handle_key {doc}
Handle key values

## TimerTornado._timer_set_interval#if:self._timer is not None {lead}
Only stop and restart it if the timer has already been started

## TimerAsyncio._timer_set_interval#if:self._task is not None {lead}
Only stop and restart it if the timer has already been started

## FigureCanvasWebAggCore.supports_blit {lead}
Webagg and friends having the right methods, but still
having bugs in practice.  Do not advertise that it works until
we can debug this.

## FigureCanvasWebAggCore._png_is_old {lead}
Set to True when the renderer contains data that is newer
than the PNG buffer.

## FigureCanvasWebAggCore._force_full {lead}
Set to True by the `refresh` message so that the next frame
sent to the clients will be a full frame.

## FigureCanvasWebAggCore._last_buff {lead}
The last buffer, for diff mode.

## FigureCanvasWebAggCore._current_image_mode {lead}
Store the current image mode so that at any point, clients can
request the information. This should be changed by calling
self.set_image_mode(mode) so that the notification can be given
to the connected clients.

## FigureCanvasWebAggCore._last_mouse_xy {lead}
Track mouse events to fill in the x, y position of key events.

## FigureCanvasWebAggCore.show#import:matplotlib.pyplot {lead}
show the figure window

## FigureCanvasWebAggCore.draw#try/finally/call:self.manager.refresh_all {trail}
Swap the frames.

## FigureCanvasWebAggCore.set_cursor#assign:cursor {lead}
docstring inherited

## FigureCanvasWebAggCore.set_image_mode {doc}

        Set the image mode for any subsequent images which will be sent
        to the clients. The modes may currently be either 'full' or 'diff'.

        Note: diff images may not contain transparency, therefore upon
        draw this mode may be changed if the resulting image has any
        transparent component.
        

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:buff {lead}
The buffer is created as type uint32 so that entire
pixels can be compared in one numpy call, rather than
needing to compare each plane separately.

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:buff/arg:np.uint32 {post~1}
If the buffer has changed size we need to do a full draw.

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:buff/arg:np.uint32 {post~2}
If any pixels have transparency, we need to force a full
draw as we cannot overlay new on top of old.

## FigureCanvasWebAggCore.get_diff_image#if:self._png_is_old/assign:self._last_buff {lead}
Store the current buffer so we can compute the next diff.

## FigureCanvasWebAggCore.handle_ack#pass {lead}
Network latency tends to decrease if traffic is flowing
in both directions.  Therefore, the browser sends back
an "ack" message after each image frame is received.
This could also be used as a simple sanity check in the
future, but for now the performance increase is enough
to justify it, even if the server does nothing with it.

## FigureCanvasWebAggCore._handle_mouse#assign:button {lead}
JavaScript button numbers and Matplotlib button numbers are off by 1.

## FigureCanvasWebAggCore.handle_toolbar_button#call:getattr(self.toolbar, event['name']) {lead}
TODO: Be more suspicious of the input

## FigureCanvasWebAggCore.handle_refresh#if:self.toolbar/call:self.toolbar.set_history_buttons {lead}
Normal toolbar init would refresh this, but it happens before the
browser canvas is set up.

## FigureCanvasWebAggCore.handle_resize#call:fig.set_size_inches {lead}
An attempt at approximating the figure size in pixels.

## FigureCanvasWebAggCore.handle_resize#assign:self._png_is_old {lead}
Acknowledge the resize, and force the viewer to update the
canvas size to the figure's new size (which is hopefully
identical or within a pixel or so).

## FigureCanvasWebAggCore.handle_send_image_mode#call:self.send_event {lead}
The client requests notification of what the current image mode is.

## FigureCanvasWebAggCore.handle_set_dpi_ratio#call:self._handle_set_device_pixel_ratio {lead}
This handler is for backwards-compatibility with older ipympl.

## NavigationToolbar2WebAgg.toolitems {lead}
Use the standard toolbar items + download button

## NavigationToolbar2WebAgg.save_figure {doc}
Save the current figure

## FigureManagerWebAgg._toolbar2_class {lead}
This must be None to not break ipympl

## FigureManagerWebAgg.add_web_socket {lead}
The following methods are specific to FigureManagerWebAgg
