---
style: plain
---

## TimerMac {doc}
Subclass of `.TimerBase` using CFRunLoop timer events.

## TimerMac {post}
completely implemented at the C-level (in _macosx.Timer)

## FigureCanvasMac.required_interactive_framework {lead~1}
docstring inherited

## FigureCanvasMac.required_interactive_framework {lead~2}
Ideally this class would be `class FCMacAgg(FCAgg, FCMac)`
(FC=FigureCanvas) where FCMac would be an ObjC-implemented mac-specific
class also inheriting from FCBase (this is the approach with other GUI
toolkits).  However, writing an extension type inheriting from a Python
base class is slightly tricky (the extension type must be a heap type),
and we can just as well lift the FCBase base up one level, keeping it *at
the end* to have the right method resolution order.

## FigureCanvasMac.required_interactive_framework {lead~3}
Events such as button presses, mouse movements, and key presses are
handled in C and events (MouseEvent, etc.) are triggered from there.

## FigureCanvasMac.draw {doc}
Render the figure and update the macosx canvas.

## FigureCanvasMac.draw#if:self._is_drawing {lead}
The renderer draw is done here; delaying causes problems with code
that uses the result of the draw() to update plot elements.

## FigureCanvasMac.draw_idle#if:not (getattr(self, '_draw_pending', False) or getattr(self, '_is_drawing', False)) {lead}
docstring inherited

## FigureCanvasMac.draw_idle#if:not (getattr(self, '_draw_pending', False) or getattr(self, '_is_drawing', False))/call:self._single_shot_timer {lead}
Add a singleshot timer to the eventloop that will call back
into the Python method _draw_idle to take care of the draw

## FigureCanvasMac._single_shot_timer {doc}
Add a single shot timer with the given callback

## FigureCanvasMac._single_shot_timer.callback_func {lead}
We need to explicitly stop (called from delete) the timer after
firing, otherwise segfaults will occur when trying to deallocate
the singleshot timers.

## FigureCanvasMac._draw_idle {doc}

        Draw method for singleshot timer

        This draw method can be added to a singleshot timer, which can
        accumulate draws while the eventloop is spinning. This method will
        then only draw the first time and short-circuit the others.
        

## FigureCanvasMac._draw_idle#with:self._idle_draw_cntx()/if:not self._draw_pending/return {lead}
Short-circuit because our draw request has already been
taken care of

## FigureCanvasMac.blit#call:super().blit {lead}
docstring inherited

## FigureCanvasMac.resize#assign:scale {lead}
Size from macOS is logical pixels, dpi is physical.

## NavigationToolbar2Mac.save_figure#if:filename is None {trail}
Cancel

## NavigationToolbar2Mac.save_figure#if:mpl.rcParams['savefig.directory'] {lead}
Save dir for next time, unless empty str (which means use cwd).

## NavigationToolbar2Mac.prepare_configure_subplots#assign:_tool {lead}
Need to keep a reference to the tool.
