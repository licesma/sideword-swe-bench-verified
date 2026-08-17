---
style: numpy
---

## <module> {doc}

GUI neutral widgets
===================

Widgets that are designed to work for any of the GUI backends.
All of these widgets require you to predefine a :class:`matplotlib.axes.Axes`
instance and pass that as the first arg.  matplotlib doesn't try to
be too smart with respect to layout -- you will have to figure out how
wide and tall you want your Axes to be to accommodate your widget.


## LockDraw {doc}

    Some widgets, like the cursor, draw onto the canvas, and this is not
    desirable under all circumstances, like when the toolbar is in zoom-to-rect
    mode and drawing a rectangle.  To avoid this, a widget can acquire a
    canvas' lock with ``canvas.widgetlock(widget)`` before drawing on the
    canvas; this will prevent other widgets from doing so at the same time (if
    they also try to acquire the lock first).
    

## LockDraw.__call__ {doc}
Reserve the lock for *o*.

## LockDraw.release {doc}
Release the lock from *o*.

## LockDraw.available {doc}
Return whether drawing is available to *o*.

## LockDraw.isowner {doc}
Return whether *o* owns this lock.

## LockDraw.locked {doc}
Return whether the lock is currently held by an owner.

## Widget {doc}

    Abstract base class for GUI neutral widgets
    

## Widget.set_active {doc}
Set whether the widget is active.
        

## Widget.get_active {doc}
Get whether the widget is active.
        

## Widget.active {lead}
set_active is overridden by SelectorWidgets.

## Widget.ignore {doc}
Return True if event should be ignored.

        This method (or a version of it) should be called at the beginning
        of any event callback.
        

## AxesWidget {doc}
Widget that is connected to a single
    :class:`~matplotlib.axes.Axes`.

    To guarantee that the widget remains responsive and not garbage-collected,
    a reference to the object should be maintained by the user.

    This is necessary because the callback registry
    maintains only weak-refs to the functions, which are member
    functions of the widget.  If there are no references to the widget
    object it may be garbage collected which will disconnect the
    callbacks.

    Attributes:

    *ax* : :class:`~matplotlib.axes.Axes`
        The parent axes for the widget
    *canvas* : :class:`~matplotlib.backend_bases.FigureCanvasBase` subclass
        The parent figure canvas for the widget.
    *active* : bool
        If False, the widget does not respond to events.
    

## AxesWidget.connect_event {doc}
Connect callback with an event.

        This should be used in lieu of `figure.canvas.mpl_connect` since this
        function stores callback ids for later clean up.
        

## AxesWidget.disconnect_events {doc}
Disconnect all events created by this widget.

## Button {doc}

    A GUI neutral button.

    For the button to remain responsive you must keep a reference to it.
    Call :meth:`on_clicked` to connect to the button.

    Attributes
    ----------
    ax
        The :class:`matplotlib.axes.Axes` the button renders into.
    label
        A :class:`matplotlib.text.Text` instance.
    color
        The color of the button when not hovering.
    hovercolor
        The color of the button when hovering.
    

## Button.__init__ {doc}

        Parameters
        ----------
        ax : matplotlib.axes.Axes
            The :class:`matplotlib.axes.Axes` instance the button
            will be placed into.

        label : str
            The button text. Accepts string.

        image : array, mpl image, Pillow Image
            The image to place in the button, if not *None*.
            Can be any legal arg to imshow (numpy array,
            matplotlib Image instance, or Pillow Image).

        color : color
            The color of the button when not activated

        hovercolor : color
            The color of the button when the mouse is over it
        

## Button.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## Button.disconnect {doc}
Remove the callback function with connection id *cid*.

## Slider {doc}

    A slider representing a floating point range.

    Create a slider from *valmin* to *valmax* in axes *ax*. For the slider to
    remain responsive you must maintain a reference to it. Call
    :meth:`on_changed` to connect to the slider event.

    Attributes
    ----------
    val : float
        Slider value.
    

## Slider.__init__ {doc}

        Parameters
        ----------
        ax : Axes
            The Axes to put the slider in.

        label : str
            Slider label.

        valmin : float
            The minimum value of the slider.

        valmax : float
            The maximum value of the slider.

        valinit : float, optional, default: 0.5
            The slider initial position.

        valfmt : str, optional, default: "%1.2f"
            Used to format the slider value, fprint format string.

        closedmin : bool, optional, default: True
            Indicate whether the slider interval is closed on the bottom.

        closedmax : bool, optional, default: True
            Indicate whether the slider interval is closed on the top.

        slidermin : Slider, optional, default: None
            Do not allow the current slider to have a value less than
            the value of the Slider `slidermin`.

        slidermax : Slider, optional, default: None
            Do not allow the current slider to have a value greater than
            the value of the Slider `slidermax`.

        dragging : bool, optional, default: True
            If True the slider can be dragged by the mouse.

        valstep : float, optional, default: None
            If given, the slider will snap to multiples of `valstep`.

        orientation : str, 'horizontal' or 'vertical', default: 'horizontal'
            The orientation of the slider.

        Notes
        -----
        Additional kwargs are passed on to ``self.poly`` which is the
        :class:`~matplotlib.patches.Rectangle` that draws the slider
        knob.  See the :class:`~matplotlib.patches.Rectangle` documentation for
        valid property names (e.g., `facecolor`, `edgecolor`, `alpha`).
        

## Slider._value_in_bounds {doc}
Makes sure *val* is with given bounds.

## Slider._update {doc}
Update the slider position.

## Slider.set_val {doc}

        Set slider value to *val*

        Parameters
        ----------
        val : float
        

## Slider.on_changed {doc}

        When the slider value is changed call *func* with the new
        slider value

        Parameters
        ----------
        func : callable
            Function to call when slider is changed.
            The function must accept a single float as its arguments.

        Returns
        -------
        cid : int
            Connection id (which can be used to disconnect *func*)
        

## Slider.disconnect {doc}

        Remove the observer with connection id *cid*

        Parameters
        ----------
        cid : int
            Connection id of the observer to be removed
        

## Slider.reset {doc}
Reset the slider to the initial value

## CheckButtons {doc}

    A GUI neutral set of check buttons.

    For the check buttons to remain responsive you must keep a
    reference to this object.

    The following attributes are exposed

     *ax*
        The :class:`matplotlib.axes.Axes` instance the buttons are
        located in

     *labels*
        List of :class:`matplotlib.text.Text` instances

     *lines*
        List of (line1, line2) tuples for the x's in the check boxes.
        These lines exist for each box, but have ``set_visible(False)``
        when its box is not checked.

     *rectangles*
        List of :class:`matplotlib.patches.Rectangle` instances

    Connect to the CheckButtons with the :meth:`on_clicked` method
    

## CheckButtons.__init__ {doc}

        Add check buttons to :class:`matplotlib.axes.Axes` instance *ax*

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The parent axes for the widget.

        labels : List[str]
            The labels of the check buttons.

        actives : List[bool], optional
            The initial check states of the buttons. The list must have the
            same length as *labels*. If not given, all buttons are unchecked.
        

## CheckButtons.set_active {doc}

        Directly (de)activate a check button by index.

        *index* is an index into the original label list
            that this object was constructed with.
            Raises ValueError if *index* is invalid.

        Callbacks will be triggered if :attr:`eventson` is True.

        

## CheckButtons.get_status {doc}

        Return a tuple of the status (True/False) of all of the check buttons.
        

## CheckButtons.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## CheckButtons.disconnect {doc}
remove the observer with connection id *cid*

## TextBox {doc}

    A GUI neutral text input box.

    For the text box to remain responsive you must keep a reference to it.

    The following attributes are accessible:

      *ax*
        The :class:`matplotlib.axes.Axes` the button renders into.

      *label*
        A :class:`matplotlib.text.Text` instance.

      *color*
        The color of the text box when not hovering.

      *hovercolor*
        The color of the text box when hovering.

    Call :meth:`on_text_change` to be updated whenever the text changes.

    Call :meth:`on_submit` to be updated whenever the user hits enter or
    leaves the text entry field.
    

## TextBox.__init__ {doc}

        Parameters
        ----------
        ax : matplotlib.axes.Axes
            The :class:`matplotlib.axes.Axes` instance the button
            will be placed into.

        label : str
            Label for this text box. Accepts string.

        initial : str
            Initial value in the text box

        color : color
            The color of the box

        hovercolor : color
            The color of the box when the mouse is over it

        label_pad : float
            the distance between the label and the right side of the textbox
        

## TextBox.__init__#call:self.ax.set_xlim {lead}
If these lines are removed, the cursor won't appear the first
time the box is clicked:

## TextBox.cursor {lead}
Because this is initialized, _render_cursor
can assume that cursor exists.

## TextBox._rendercursor#param:self {post}
this is a hack to figure out where the cursor should go.
we draw the text up to where the cursor should go, measure
and save its dimensions, draw the real text, then put the cursor
at the saved dimensions

## TextBox._rendercursor#call:self.cursor.set_visible {lead}
hack done

## TextBox.reset_params {lead}
disable command keys so that the user can type without
command keys causing figure to be saved, etc

## TextBox.stop_typing#if:self.capturekeystrokes {lead}
because _notify_submit_users might throw an error in the
user's code, we only want to call it once we've already done
our cleanup.

## TextBox.stop_typing#if:self.capturekeystrokes/for:key in self.params_to_disable {lead}
since the user is no longer typing,
reactivate the standard command keys

## TextBox.position_cursor#if:len(self.text) == 0 {lead}
now, we have to figure out where the cursor goes.
approximate it based on assuming all characters the same length

## TextBox.on_text_change {doc}

        When the text changes, call this *func* with event.

        A connection id is returned which can be used to disconnect.
        

## TextBox.on_submit {doc}

        When the user hits enter or leaves the submission box, call this
        *func* with event.

        A connection id is returned which can be used to disconnect.
        

## TextBox.disconnect {doc}
Remove the observer with connection id *cid*.

## RadioButtons {doc}

    A GUI neutral radio button.

    For the buttons to remain responsive you must keep a reference to this
    object.

    Connect to the RadioButtons with the :meth:`on_clicked` method.


    Attributes
    ----------
    ax
        The containing `~.axes.Axes` instance.
    activecolor
        The color of the selected button.
    labels
        A list of `~.text.Text` instances containing the button labels.
    circles
        A list of `~.patches.Circle` instances defining the buttons.
    value_selected : str
        The label text of the currently selected button.

    

## RadioButtons.__init__ {doc}

        Add radio buttons to an `~.axes.Axes`.

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The axes to add the buttons to.
        labels : list of str
            The button labels.
        active : int
            The index of the initially selected button.
        activecolor : color
            The color of the selected button.
        

## RadioButtons.__init__#assign:circle_radius {lead}
scale the radius of the circle with the spacing between each one

## RadioButtons.__init__#if:circle_radius > 0.05 {lead}
defaul to hard-coded value if the radius becomes too large

## RadioButtons.set_active {doc}

        Select button with number *index*.

        Callbacks will be triggered if :attr:`eventson` is True.
        

## RadioButtons.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## RadioButtons.disconnect {doc}
Remove the observer with connection id *cid*.

## SubplotTool {doc}

    A tool to adjust the subplot params of a :class:`matplotlib.figure.Figure`.
    

## SubplotTool.__init__ {doc}

        *targetfig*
            The figure instance to adjust.

        *toolfig*
            The figure instance to embed the subplot tool into. If
            *None*, a default figure will be created. If you are using
            this from the GUI
        

## SubplotTool.__init__#param:self {post}
FIXME: The docstring seems to just abruptly end without...

## SubplotTool.__init__#assign:self.sliderleft.slidermax {lead}
constraints

## SubplotTool.__init__.func#assign:bs {lead}
store the drawon state of each slider

## SubplotTool.__init__.func#for:slider in sliders~2 {lead}
reset the slider to the initial position

## SubplotTool.__init__.func#for:slider, b in zip(sliders, bs) {lead}
reset drawon

## SubplotTool.__init__.func#assign:self.drawon~2 {lead}
draw the canvas

## SubplotTool.__init__#assign:validate {lead}
during reset there can be a temporary invalid state
depending on the order of the reset so we turn off
validation for the resetting

## Cursor {doc}

    A crosshair cursor that spans the axes and moves with mouse cursor.

    For the cursor to remain responsive you must keep a reference to it.

    Parameters
    ----------
    ax : `matplotlib.axes.Axes`
        The `~.axes.Axes` to attach the cursor to.
    horizOn : bool, optional, default: True
        Whether to draw the horizontal line.
    vertOn : bool, optional, default: True
        Whether to draw the vertical line.
    useblit : bool, optional, default: False
        Use blitting for faster drawing if supported by the backend.

    Other Parameters
    ----------------
    **lineprops
        `.Line2D` properties that control the appearance of the lines.
        See also `~.Axes.axhline`.

    Examples
    --------
    See :doc:`/gallery/widgets/cursor`.
    

## Cursor.clear {doc}
Internal event handler to clear the cursor.

## Cursor.onmove {doc}
Internal event handler to draw the cursor when the mouse moves.

## MultiCursor {doc}

    Provide a vertical (default) and/or horizontal line cursor shared between
    multiple axes.

    For the cursor to remain responsive you must keep a reference to
    it.

    Example usage::

        from matplotlib.widgets import MultiCursor
        import matplotlib.pyplot as plt
        import numpy as np

        fig, (ax1, ax2) = plt.subplots(nrows=2, sharex=True)
        t = np.arange(0.0, 2.0, 0.01)
        ax1.plot(t, np.sin(2*np.pi*t))
        ax2.plot(t, np.sin(4*np.pi*t))

        multi = MultiCursor(fig.canvas, (ax1, ax2), color='r', lw=1,
                            horizOn=False, vertOn=True)
        plt.show()

    

## MultiCursor.connect {doc}
connect events

## MultiCursor.disconnect {doc}
disconnect events

## MultiCursor.clear {doc}
clear the cursor

## _SelectorWidget.eventpress {lead}
will save the data (position at mouseclick)

## _SelectorWidget.eventrelease {lead}
will save the data (pos. at mouserelease)

## _SelectorWidget.update_background {doc}
force an update of the background

## _SelectorWidget.update_background#if:self.useblit {lead}
If you add a call to `ignore` here, you'll want to check edge case:
`release` can call a draw event even when `ignore` is True.

## _SelectorWidget.connect_default_events {doc}
Connect the major canvas events to methods.

## _SelectorWidget.ignore {doc}
return *True* if *event* should be ignored

## _SelectorWidget.ignore#if:not self.canvas.widgetlock.available(self) {lead}
If canvas was locked

## _SelectorWidget.ignore#if:self.validButtons is not None {lead}
Only do rectangle selection if event was triggered
with a desired button

## _SelectorWidget.ignore#if:self.eventpress is None {lead}
If no button was pressed yet ignore the event if it was out
of the axes

## _SelectorWidget.ignore#if:event.button == self.eventpress.button {lead}
If a button was pressed, check if the release-button is the
same.

## _SelectorWidget.ignore#return {lead}
If a button was pressed, check if the release-button is the
same.

## _SelectorWidget.update {doc}
draw using newfangled blit or oldfangled draw depending on
        useblit

        

## _SelectorWidget._get_data {doc}
Get the xdata and ydata for event, with limits

## _SelectorWidget._clean_event {doc}
Clean up an event

        Use prev event if there is no xdata
        Limit the xdata and ydata to the axes limits
        Set the prev event
        

## _SelectorWidget.press {doc}
Button press handler and validator

## _SelectorWidget.press#if:not self.ignore(event)/if:key == self.state_modifier_keys['move'] {lead}
move state is locked in on a button press

## _SelectorWidget._press {doc}
Button press handler

## _SelectorWidget.release {doc}
Button release event handler and validator

## _SelectorWidget._release {doc}
Button release event handler

## _SelectorWidget.onmove {doc}
Cursor move event handler and validator

## _SelectorWidget._onmove {doc}
Cursor move event handler

## _SelectorWidget.on_scroll {doc}
Mouse scroll event handler and validator

## _SelectorWidget._on_scroll {doc}
Mouse scroll event handler

## _SelectorWidget.on_key_press {doc}
Key press event handler and validator for all selection widgets

## _SelectorWidget._on_key_press {doc}
Key press event handler - use for widget-specific key press actions.
        

## _SelectorWidget.on_key_release {doc}
Key release event handler and validator.

## _SelectorWidget._on_key_release {doc}
Key release event handler.

## _SelectorWidget.set_visible {doc}
Set the visibility of our artists.

## SpanSelector.prev {lead}
Needed when dragging out of axes

## SpanSelector.canvas {lead}
Reset canvas so that `new_axes` connects events.

## SpanSelector.new_axes {doc}
Set SpanSelector to operate on a new Axes

## SpanSelector.ignore {doc}
return *True* if *event* should be ignored

## SpanSelector._press {doc}
on button press event

## SpanSelector._press#if:self.span_stays/if:self.useblit {lead}
really force a draw so that the stay rect is not in
the blit background

## SpanSelector._release {doc}
on button release event

## SpanSelector._onmove {doc}
on motion notify event

## SpanSelector._set_span_xy {doc}
Setting the span coordinates

## ToolHandles {doc}
Control handles for canvas tools.

    Parameters
    ----------
    ax : :class:`matplotlib.axes.Axes`
        Matplotlib axes where tool handles are displayed.
    x, y : 1D arrays
        Coordinates of control handles.
    marker : str
        Shape of marker used to display handle. See `matplotlib.pyplot.plot`.
    marker_props : dict
        Additional marker properties. See :class:`matplotlib.lines.Line2D`.
    

## ToolHandles.set_data {doc}
Set x and y positions of handles

## ToolHandles.closest {doc}
Return index and pixel distance to closest index.

## ToolHandles.closest#assign:pts~2 {lead}
Transform data coordinates to pixel coordinates.

## RectangleSelector {doc}

    Select a rectangular region of an axes.

    For the cursor to remain responsive you must keep a reference to
    it.

    Example usage::

        import numpy as np
        import matplotlib.pyplot as plt
        from matplotlib.widgets import RectangleSelector

        def onselect(eclick, erelease):
            "eclick and erelease are matplotlib events at press and release."
            print('startposition: (%f, %f)' % (eclick.xdata, eclick.ydata))
            print('endposition  : (%f, %f)' % (erelease.xdata, erelease.ydata))
            print('used button  : ', eclick.button)

        def toggle_selector(event):
            print('Key pressed.')
            if event.key in ['Q', 'q'] and toggle_selector.RS.active:
                print('RectangleSelector deactivated.')
                toggle_selector.RS.set_active(False)
            if event.key in ['A', 'a'] and not toggle_selector.RS.active:
                print('RectangleSelector activated.')
                toggle_selector.RS.set_active(True)

        x = np.arange(100.) / 99
        y = np.sin(x)
        fig, ax = plt.subplots()
        ax.plot(x, y)

        toggle_selector.RS = RectangleSelector(ax, onselect, drawtype='line')
        fig.canvas.mpl_connect('key_press_event', toggle_selector)
        plt.show()
    

## RectangleSelector.__init__ {doc}

        Create a selector in *ax*.  When a selection is made, clear
        the span and call onselect with::

          onselect(pos_1, pos_2)

        and clear the drawn box/line. The ``pos_1`` and ``pos_2`` are
        arrays of length 2 containing the x- and y-coordinate.

        If *minspanx* is not *None* then events smaller than *minspanx*
        in x direction are ignored (it's the same for y).

        The rectangle is drawn with *rectprops*; default::

          rectprops = dict(facecolor='red', edgecolor = 'black',
                           alpha=0.2, fill=True)

        The line is drawn with *lineprops*; default::

          lineprops = dict(color='black', linestyle='-',
                           linewidth = 2, alpha=0.5)

        Use *drawtype* if you want the mouse to draw a line,
        a box or nothing between click and actual position by setting

        ``drawtype = 'line'``, ``drawtype='box'`` or ``drawtype = 'none'``.
        Drawing a line would result in a line from vertex A to vertex C in
        a rectangle ABCD.

        *spancoords* is one of 'data' or 'pixels'.  If 'data', *minspanx*
        and *minspanx* will be interpreted in the same coordinates as
        the x and y axis. If 'pixels', they are in pixels.

        *button* is a list of integers indicating which mouse buttons should
        be used for rectangle selection.  You can also specify a single
        integer if only a single button is desired.  Default is *None*,
        which does not limit which button can be used.

        Note, typically:
         1 = left mouse button
         2 = center mouse button (scroll wheel)
         3 = right mouse button

        *interactive* will draw a set of handles and allow you interact
        with the widget after it is drawn.

        *state_modifier_keys* are keyboard modifiers that affect the behavior
        of the widget.

        The defaults are:
        dict(move=' ', clear='escape', square='shift', center='ctrl')

        Keyboard modifiers, which:
        'move': Move the existing shape.
        'clear': Clear the current shape.
        'square': Makes the shape square.
        'center': Make the initial point the center of the shape.
        'square' and 'center' can be combined.
        

## RectangleSelector.__init__#if:drawtype == 'none'/assign:drawtype {trail}
draw a line but make it

## RectangleSelector.__init__#if:drawtype == 'none'/assign:self.visible {trail}
invisible

## RectangleSelector._press {doc}
on button press event

## RectangleSelector._press#if:self.interactive and self.to_draw.get_visible() {lead}
make the drawed box/line visible get the click-coordinates,
button, ...

## RectangleSelector._press#if:self.active_handle is None or not self.interactive/call:self.update {lead}
Clear previous rectangle before drawing new rectangle.

## RectangleSelector._release {doc}
on button release event

## RectangleSelector._release#assign:x1, x2, y1, y2 {lead}
update the eventpress and eventrelease with the resulting extents

## RectangleSelector._release#if:self.spancoords == 'data'/assign:xmax, ymax/item:self.eventrelease.xdata {post}
calculate dimensions of box or line get values in the right order

## RectangleSelector._release#if:self.drawtype != 'none' and (xproblems or yproblems) {lead}
check if drawn distance (if it exists) is not too small in
either x or y-direction

## RectangleSelector._release#call:self.onselect {lead}
call desired function

## RectangleSelector._onmove {doc}
on motion notify event if box/line is wanted

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C' {lead}
resize an existing shape

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C'/elif:('move' in self.state or self.active_handle == 'C') and self._extents_on_press is not None {lead}
move existing shape

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C'/else {lead}
new shape

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C'/else/if:'square' in self.state {lead}
square shape

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C'/else/if:'center' in self.state {lead}
from center

## RectangleSelector._onmove#if:self.active_handle and not self.active_handle == 'C'/else/if:'center' in self.state/else {lead}
from corner

## RectangleSelector.corners {doc}
Corners of rectangle from lower left, moving clockwise.

## RectangleSelector.edge_centers {doc}
Midpoint of rectangle edges from left, moving clockwise.

## RectangleSelector.center {doc}
Center of rectangle

## RectangleSelector.extents~1 {doc}
Return (xmin, xmax, ymin, ymax).

## RectangleSelector.extents~2#call:self.draw_shape {lead}
Update displayed shape

## RectangleSelector.extents~2#call:self._corner_handles.set_data {lead}
Update displayed handles

## RectangleSelector._set_active_handle {doc}
Set active handle based on the location of the mouse event

## RectangleSelector._set_active_handle#assign:c_idx, c_dist {lead}
Note: event.xdata/ydata in data coordinates, event.x/y in pixels

## RectangleSelector._set_active_handle#if:'move' in self.state/elif:m_dist < self.maxdist * 2 {lead}
Set active handle as closest handle, if mouse click is close enough.

## RectangleSelector._set_active_handle#assign:x1, x2, y1, y2 {lead}
Save coordinates of rectangle at the start of handle movement.

## RectangleSelector._set_active_handle#if:self.active_handle in ['W', 'SW', 'NW'] {lead}
Switch variables so that only x2 and/or y2 are updated on move.

## RectangleSelector.geometry {doc}

        Returns numpy.ndarray of shape (2,5) containing
        x (``RectangleSelector.geometry[1,:]``) and
        y (``RectangleSelector.geometry[0,:]``)
        coordinates of the four corners of the rectangle starting
        and ending in the top left corner.
        

## EllipseSelector {doc}

    Select an elliptical region of an axes.

    For the cursor to remain responsive you must keep a reference to
    it.

    Example usage::

        import numpy as np
        import matplotlib.pyplot as plt
        from matplotlib.widgets import EllipseSelector

        def onselect(eclick, erelease):
            "eclick and erelease are matplotlib events at press and release."
            print('startposition: (%f, %f)' % (eclick.xdata, eclick.ydata))
            print('endposition  : (%f, %f)' % (erelease.xdata, erelease.ydata))
            print('used button  : ', eclick.button)

        def toggle_selector(event):
            print(' Key pressed.')
            if event.key in ['Q', 'q'] and toggle_selector.ES.active:
                print('EllipseSelector deactivated.')
                toggle_selector.RS.set_active(False)
            if event.key in ['A', 'a'] and not toggle_selector.ES.active:
                print('EllipseSelector activated.')
                toggle_selector.ES.set_active(True)

        x = np.arange(100.) / 99
        y = np.sin(x)
        fig, ax = plt.subplots()
        ax.plot(x, y)

        toggle_selector.ES = EllipseSelector(ax, onselect, drawtype='line')
        fig.canvas.mpl_connect('key_press_event', toggle_selector)
        plt.show()
    

## LassoSelector {doc}

    Selection curve of an arbitrary shape.

    For the selector to remain responsive you must keep a reference to it.

    The selected path can be used in conjunction with `~.Path.contains_point`
    to select data points from an image.

    In contrast to `Lasso`, `LassoSelector` is written with an interface
    similar to `RectangleSelector` and `SpanSelector`, and will continue to
    interact with the axes until disconnected.

    Example usage::

        ax = subplot(111)
        ax.plot(x,y)

        def onselect(verts):
            print(verts)
        lasso = LassoSelector(ax, onselect)

    Parameters
    ----------
    ax : :class:`~matplotlib.axes.Axes`
        The parent axes for the widget.
    onselect : function
        Whenever the lasso is released, the *onselect* function is called and
        passed the vertices of the selected path.
    button : List[Int], optional
        A list of integers indicating which mouse buttons should be used for
        rectangle selection. You can also specify a single integer if only a
        single button is desired.  Default is ``None``, which does not limit
        which button can be used.

        Note, typically:

        - 1 = left mouse button
        - 2 = center mouse button (scroll wheel)
        - 3 = right mouse button

    

## PolygonSelector {doc}
Select a polygon region of an axes.

    Place vertices with each mouse click, and make the selection by completing
    the polygon (clicking on the first vertex). Hold the *ctrl* key and click
    and drag a vertex to reposition it (the *ctrl* key is not necessary if the
    polygon has already been completed). Hold the *shift* key and click and
    drag anywhere in the axes to move all vertices. Press the *esc* key to
    start a new polygon.

    For the selector to remain responsive you must keep a reference to
    it.

    Parameters
    ----------
    ax : :class:`~matplotlib.axes.Axes`
        The parent axes for the widget.
    onselect : function
        When a polygon is completed or modified after completion,
        the `onselect` function is called and passed a list of the vertices as
        ``(xdata, ydata)`` tuples.
    useblit : bool, optional
    lineprops : dict, optional
        The line for the sides of the polygon is drawn with the properties
        given by `lineprops`. The default is ``dict(color='k', linestyle='-',
        linewidth=2, alpha=0.5)``.
    markerprops : dict, optional
        The markers for the vertices of the polygon are drawn with the
        properties given by `markerprops`. The default is ``dict(marker='o',
        markersize=7, mec='k', mfc='k', alpha=0.5)``.
    vertex_select_radius : float, optional
        A vertex is selected (to complete the polygon or to move a vertex)
        if the mouse click is within `vertex_select_radius` pixels of the
        vertex. The default radius is 15 pixels.

    Examples
    --------
    :doc:`/gallery/widgets/polygon_selector_demo`
    

## PolygonSelector.__init__#assign:state_modifier_keys {lead}
The state modifiers 'move', 'square', and 'center' are expected by
_SelectorWidget but are not supported by PolygonSelector
Note: could not use the existing 'move' state modifier in-place of
'move_all' because _SelectorWidget automatically discards 'move'
from the state on button release.

## PolygonSelector._press {doc}
Button press event handler

## PolygonSelector._press#if:(self._polygon_completed or 'move_vertex' in self.state) and len(self._xs) > 0 {lead}
Check for selection of a tool handle.

## PolygonSelector._press#assign:self._xs_at_press, self._ys_at_press {lead}
Save the vertex positions at the time of the press event (needed to
support the 'move_all' state modifier).

## PolygonSelector._release {doc}
Button release event handler

## PolygonSelector._release#if:self._active_handle_idx >= 0 {lead}
Release active tool handle.

## PolygonSelector._release#if:self._active_handle_idx >= 0/elif:len(self._xs) > 3 and self._xs[-1] == self._xs[0] and self._ys[-1] == self._ys[0] {lead}
Complete the polygon.

## PolygonSelector._release#if:self._active_handle_idx >= 0/elif:not self._polygon_completed and 'move_all' not in self.state and 'move_vertex' not in self.state {lead}
Place new vertex.

## PolygonSelector.onmove {doc}
Cursor move event handler and validator

## PolygonSelector.onmove#if:not self.ignore(event) {lead}
Method overrides _SelectorWidget.onmove because the polygon selector
needs to process the move callback even if there is no button press.
_SelectorWidget.onmove include logic to ignore move event if
eventpress is None.

## PolygonSelector._onmove {doc}
Cursor move event handler

## PolygonSelector._onmove#if:self._active_handle_idx >= 0 {lead}
Move the active vertex (ToolHandle).

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/if:idx == 0 and self._polygon_completed {lead}
Also update the end of the polygon line if the first vertex is
the active handle and the polygon is completed.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/elif:'move_all' in self.state and self.eventpress {lead}
Move all vertices.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/elif:self._polygon_completed or 'move_vertex' in self.state or 'move_all' in self.state {lead}
Do nothing if completed or waiting for a move.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else {lead}
Position pending vertex.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else/assign:x0, y0 {lead}
Calculate distance to the start vertex.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else/if:len(self._xs) > 3 and v0_dist < self.vertex_select_radius {lead}
Lock on to the start vertex if near it and ready to complete.

## PolygonSelector._on_key_press {doc}
Key press event handler

## PolygonSelector._on_key_press#if:not self._polygon_completed and ('move_vertex' in self.state or 'move_all' in self.state) {lead}
Remove the pending vertex if entering the 'move_vertex' or
'move_all' mode

## PolygonSelector._on_key_release {doc}
Key release event handler

## PolygonSelector._on_key_release#if:not self._polygon_completed and (event.key == self.state_modifier_keys.get('move_vertex') or event.key == self.state_modifier_keys.get('move_all')) {lead}
Add back the pending vertex if leaving the 'move_vertex' or
'move_all' mode (by checking the released key)

## PolygonSelector._on_key_release#if:not self._polygon_completed and (event.key == self.state_modifier_keys.get('move_vertex') or event.key == self.state_modifier_keys.get('move_all'))/elif:event.key == self.state_modifier_keys.get('clear') {lead}
Reset the polygon if the released key is the 'clear' key.

## PolygonSelector._draw_polygon {doc}
Redraw the polygon based on the new vertex positions.

## PolygonSelector._draw_polygon#if:self._polygon_completed or (len(self._xs) > 3 and self._xs[-1] == self._xs[0] and self._ys[-1] == self._ys[0]) {lead}
Only show one tool handle at the start and end vertex of the polygon
if the polygon is completed or the user is locked on to the start
vertex.

## PolygonSelector.verts {doc}
Get the polygon vertices.

        Returns
        -------
        list
            A list of the vertices of the polygon as ``(xdata, ydata)`` tuples.
        

## Lasso {doc}
Selection curve of an arbitrary shape.

    The selected path can be used in conjunction with
    :func:`~matplotlib.path.Path.contains_point` to select data points
    from an image.

    Unlike :class:`LassoSelector`, this must be initialized with a starting
    point `xy`, and the `Lasso` events are destroyed upon release.

    Parameters
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent axes for the widget.
    xy : (float, float)
        Coordinates of the start of the lasso.
    callback : callable
        Whenever the lasso is released, the `callback` function is called and
        passed the vertices of the selected path.
    
