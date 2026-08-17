---
style: numpy
---

## <module> {doc}

This provides several classes used for blocking interaction with figure
windows:

`BlockingInput`
    Creates a callable object to retrieve events in a blocking way for
    interactive sessions.  Base class of the other classes listed here.

`BlockingKeyMouseInput`
    Creates a callable object to retrieve key or mouse clicks in a blocking
    way for interactive sessions.  Used by `waitforbuttonpress`.

`BlockingMouseInput`
    Creates a callable object to retrieve mouse clicks in a blocking way for
    interactive sessions.  Used by `ginput`.

`BlockingContourLabeler`
    Creates a callable object to retrieve mouse clicks in a blocking way that
    will then be used to place labels on a `ContourSet`.  Used by `clabel`.


## BlockingInput {doc}
Callable for retrieving events in a blocking way.

## BlockingInput.on_event {doc}

        Event handler; will be passed to the current figure to retrieve events.
        

## BlockingInput.on_event#call:self.add_event {lead}
Add a new event to list - using a separate function is overkill for
the base class, but this is consistent with subclasses.

## BlockingInput.on_event#call:self.post_event {lead}
This will extract info from events.

## BlockingInput.on_event#if:len(self.events) >= self.n > 0 {lead}
Check if we have enough events already.

## BlockingInput.post_event {doc}
For baseclass, do nothing but collect events.

## BlockingInput.cleanup {doc}
Disconnect all callbacks.

## BlockingInput.add_event {doc}
For base class, this just appends an event to events.

## BlockingInput.pop_event {doc}

        Remove an event from the event list -- by default, the last.

        Note that this does not check that there are events, much like the
        normal pop method.  If no events exist, this will throw an exception.
        

## BlockingInput.__call__ {doc}
Blocking call to retrieve *n* events.

## BlockingInput.__call__#if:hasattr(self.fig.canvas, "manager")/call:self.fig.show {lead}
Ensure that the figure is shown, if we are managing it.

## BlockingInput.__call__#assign:self.callbacks {lead}
Connect the events to the on_event function call.

## BlockingInput.__call__#try/call:self.fig.canvas.start_event_loop {lead}
Start event loop.

## BlockingInput.__call__#try/finally {trail}
Run even on exception like ctrl-c.

## BlockingInput.__call__#try/finally/call:self.cleanup {lead}
Disconnect the callbacks.

## BlockingInput.__call__#return {lead}
Return the events in this case.

## BlockingMouseInput {doc}

    Callable for retrieving mouse clicks in a blocking way.

    This class will also retrieve keypresses and map them to mouse clicks:
    delete and backspace are like mouse button 3, enter is like mouse button 2
    and all others are like mouse button 1.
    

## BlockingMouseInput.post_event {doc}
Process an event.

## BlockingMouseInput.mouse_event {doc}
Process a mouse click event.

## BlockingMouseInput.key_event {doc}

        Process a key press event, mapping keys to appropriate mouse clicks.
        

## BlockingMouseInput.key_event#if:event.key is None/return {lead}
At least in OSX gtk backend some keys return None.

## BlockingMouseInput.mouse_event_add {doc}

        Process an button-1 event (add a click if inside axes).

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingMouseInput.mouse_event_add#if:event.inaxes/else {trail}
If not a valid click, remove from event list.

## BlockingMouseInput.mouse_event_stop {doc}

        Process an button-2 event (end blocking input).

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingMouseInput.mouse_event_stop#call:BlockingInput.pop {lead}
Remove last event just for cleanliness.

## BlockingMouseInput.mouse_event_stop#call:self.fig.canvas.stop_event_loop {lead}
This will exit even if not in infinite mode.  This is consistent with
MATLAB and sometimes quite useful, but will require the user to test
how many points were actually returned before using data.

## BlockingMouseInput.mouse_event_pop {doc}

        Process an button-3 event (remove the last click).

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingMouseInput.mouse_event_pop#call:BlockingInput.pop {lead}
Remove this last event.

## BlockingMouseInput.mouse_event_pop#if:self.events {lead}
Now remove any existing clicks if possible.

## BlockingMouseInput.add_click {doc}

        Add the coordinates of an event to the list of clicks.

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingMouseInput.add_click#if:self.show_clicks {lead}
If desired, plot up click.

## BlockingMouseInput.pop_click {doc}

        Remove a click (by default, the last) from the list of clicks.

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingMouseInput.pop {doc}

        Removes a click and the associated event from the list of clicks.

        Defaults to the last click.
        

## BlockingMouseInput.cleanup {doc}

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`, optional
            Not used
        

## BlockingMouseInput.cleanup#if:self.show_clicks {lead}
Clean the figure.

## BlockingMouseInput.cleanup#call:BlockingInput.cleanup {lead}
Call base class to remove callbacks.

## BlockingMouseInput.__call__ {doc}

        Blocking call to retrieve *n* coordinate pairs through mouse clicks.
        

## BlockingContourLabeler {doc}

    Callable for retrieving mouse clicks and key presses in a blocking way.

    Used to place contour labels.
    

## BlockingContourLabeler.button1 {doc}

        Process an button-1 event (add a label to a contour).

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingContourLabeler.button1#if:event.inaxes == self.cs.ax {lead}
Shorthand

## BlockingContourLabeler.button1#if:event.inaxes == self.cs.ax/else {trail}
Remove event if not valid

## BlockingContourLabeler.button3 {doc}

        Process an button-3 event (remove a label if not in inline mode).

        Unfortunately, if one is doing inline labels, then there is currently
        no way to fix the broken contour - once humpty-dumpty is broken, he
        can't be put back together.  In inline mode, this does nothing.

        Parameters
        ----------
        event : `~.backend_bases.MouseEvent`
        

## BlockingKeyMouseInput {doc}

    Callable for retrieving mouse clicks and key presses in a blocking way.
    

## BlockingKeyMouseInput.post_event {doc}
Determine if it is a key event.

## BlockingKeyMouseInput.__call__ {doc}

        Blocking call to retrieve a single mouse click or key press.

        Returns ``True`` if key press, ``False`` if mouse click, or ``None`` if
        timed out.
        
