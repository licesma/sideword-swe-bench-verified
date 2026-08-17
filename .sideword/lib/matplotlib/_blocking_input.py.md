---
style: numpy
---

## blocking_input_loop {doc}

    Run *figure*'s event loop while listening to interactive events.

    The events listed in *event_names* are passed to *handler*.

    This function is used to implement `.Figure.waitforbuttonpress`,
    `.Figure.ginput`, and `.Axes.clabel`.

    Parameters
    ----------
    figure : `~matplotlib.figure.Figure`
    event_names : list of str
        The names of the events passed to *handler*.
    timeout : float
        If positive, the event loop is stopped after *timeout* seconds.
    handler : Callable[[Event], Any]
        Function called for each event; it can force an early exit of the event
        loop by calling ``canvas.stop_event_loop()``.
    

## blocking_input_loop#if:figure.canvas.manager/call:figure.show {trail}
Ensure that the figure is shown if we are managing it.

## blocking_input_loop#assign:cids {lead}
Connect the events to the on_event function call.

## blocking_input_loop#try/call:figure.canvas.start_event_loop/arg:timeout {trail}
Start event loop.

## blocking_input_loop#try/finally {trail}
Run even on exception like ctrl-c.

## blocking_input_loop#try/finally/for:cid in cids {lead}
Disconnect the callbacks.
