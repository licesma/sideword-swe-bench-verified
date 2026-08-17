---
style: plain
---

## TimerMac {lead}
\#######################################################################

The following functions and classes are for pylab and implement
window/figure managers, etc...

\#######################################################################

## TimerMac {doc}

    Subclass of :class:`backend_bases.TimerBase` that uses CoreFoundation
    run loops for timer events.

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

    

## TimerMac {post}
completely implemented at the C-level (in _macosx.Timer)

## FigureCanvasMac {doc}

    The canvas the figure renders into.  Calls the draw and print fig
    methods, creates the renderers, etc...

    Events such as button presses, mouse movements, and key presses
    are handled in the C code and the base class methods
    button_press_event, button_release_event, motion_notify_event,
    key_press_event, and key_release_event are called from there.

    Attributes
    ----------
    figure : `matplotlib.figure.Figure`
        A high-level Figure instance

    

## FigureCanvasMac.draw#call:self.invalidate {lead}
docstring inherited

## FigureCanvasMac.draw_idle#call:self.invalidate {lead}
docstring inherited

## FigureCanvasMac.new_timer#return {lead}
docstring inherited

## FigureManagerMac {doc}

    Wrap everything up into a window for the pylab interface
    

## NavigationToolbar2Mac.save_figure#if:filename is None {trail}
Cancel

## _BackendMac#decorator:_Backend.export {lead}
\#######################################################################

Now just provide the standard names that backend.__init__ is expecting

\#######################################################################

## _BackendMac.trigger_manager_draw#call:manager.canvas.invalidate {lead}
For performance reasons, we don't want to redraw the figure after
each draw command. Instead, we mark the figure as invalid, so that it
will be redrawn as soon as the event loop resumes via PyOS_InputHook.
This function should be called after each draw event, even if
matplotlib is not running interactively.
