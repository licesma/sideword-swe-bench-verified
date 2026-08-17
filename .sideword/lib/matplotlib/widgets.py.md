---
style: numpy
---

## <module> {doc}

GUI neutral widgets
===================

Widgets that are designed to work for any of the GUI backends.
All of these widgets require you to predefine a `matplotlib.axes.Axes`
instance and pass that as the first parameter.  Matplotlib doesn't try to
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

    Abstract base class for GUI neutral widgets.
    

## Widget.set_active {doc}
Set whether the widget is active.

## Widget.get_active {doc}
Get whether the widget is active.

## Widget.active {lead}
set_active is overridden by SelectorWidgets.

## Widget.ignore {doc}

        Return whether *event* should be ignored.

        This method should be called at the beginning of any event callback.
        

## Widget._changed_canvas {doc}

        Someone has switched the canvas on us!

        This happens if `savefig` needs to save to a format the previous
        backend did not support (e.g. saving a figure using an Agg based
        backend saved to a vector format).

        Returns
        -------
        bool
           True if the canvas has been changed.

        

## AxesWidget {doc}

    Widget connected to a single `~matplotlib.axes.Axes`.

    To guarantee that the widget remains responsive and not garbage-collected,
    a reference to the object should be maintained by the user.

    This is necessary because the callback registry
    maintains only weak-refs to the functions, which are member
    functions of the widget.  If there are no references to the widget
    object it may be garbage collected which will disconnect the callbacks.

    Attributes
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.
    canvas : `~matplotlib.backend_bases.FigureCanvasBase`
        The parent figure canvas for the widget.
    active : bool
        If False, the widget does not respond to events.
    

## AxesWidget.connect_event {doc}

        Connect a callback function with an event.

        This should be used in lieu of ``figure.canvas.mpl_connect`` since this
        function stores callback ids for later clean up.
        

## AxesWidget.disconnect_events {doc}
Disconnect all events created by this widget.

## Button {doc}

    A GUI neutral button.

    For the button to remain responsive you must keep a reference to it.
    Call `.on_clicked` to connect to the button.

    Attributes
    ----------
    ax
        The `matplotlib.axes.Axes` the button renders into.
    label
        A `matplotlib.text.Text` instance.
    color
        The color of the button when not hovering.
    hovercolor
        The color of the button when hovering.
    

## Button.__init__ {doc}

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The `~.axes.Axes` instance the button will be placed into.
        label : str
            The button text.
        image : array-like or PIL Image
            The image to place in the button, if not *None*.  The parameter is
            directly forwarded to `~matplotlib.axes.Axes.imshow`.
        color : color
            The color of the button when not activated.
        hovercolor : color
            The color of the button when the mouse is over it.
        useblit : bool, default: True
            Use blitting for faster drawing if supported by the backend.
            See the tutorial :doc:`/tutorials/advanced/blitting` for details.
        

## Button.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## Button.disconnect {doc}
Remove the callback function with connection id *cid*.

## SliderBase {doc}

    The base class for constructing Slider widgets. Not intended for direct
    usage.

    For the slider to remain responsive you must maintain a reference to it.
    

## SliderBase.__init__#call:self._fmt.set_useOffset/arg:False {trail}
No additive offset.

## SliderBase.__init__#call:self._fmt.set_useMathText/arg:True {trail}
x sign before multiplicative offset.

## SliderBase._stepped_value {doc}
Return *val* coerced to closest number in the ``valstep`` grid.

## SliderBase.disconnect {doc}

        Remove the observer with connection id *cid*.

        Parameters
        ----------
        cid : int
            Connection id of the observer to be removed.
        

## SliderBase.reset {doc}
Reset the slider to the initial value.

## Slider {doc}

    A slider representing a floating point range.

    Create a slider from *valmin* to *valmax* in Axes *ax*. For the slider to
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

        valinit : float, default: 0.5
            The slider initial position.

        valfmt : str, default: None
            %-format string used to format the slider value.  If None, a
            `.ScalarFormatter` is used instead.

        closedmin : bool, default: True
            Whether the slider interval is closed on the bottom.

        closedmax : bool, default: True
            Whether the slider interval is closed on the top.

        slidermin : Slider, default: None
            Do not allow the current slider to have a value less than
            the value of the Slider *slidermin*.

        slidermax : Slider, default: None
            Do not allow the current slider to have a value greater than
            the value of the Slider *slidermax*.

        dragging : bool, default: True
            If True the slider can be dragged by the mouse.

        valstep : float or array-like, default: None
            If a float, the slider will snap to multiples of *valstep*.
            If an array the slider will snap to the values in the array.

        orientation : {'horizontal', 'vertical'}, default: 'horizontal'
            The orientation of the slider.

        initcolor : color, default: 'r'
            The color of the line at the *valinit* position. Set to ``'none'``
            for no line.

        track_color : color, default: 'lightgrey'
            The color of the background track. The track is accessible for
            further styling via the *track* attribute.

        handle_style : dict
            Properties of the slider handle. Default values are

            ========= ===== ======= ========================================
            Key       Value Default Description
            ========= ===== ======= ========================================
            facecolor color 'white' The facecolor of the slider handle.
            edgecolor color '.75'   The edgecolor of the slider handle.
            size      int   10      The size of the slider handle in points.
            ========= ===== ======= ========================================

            Other values will be transformed as marker{foo} and passed to the
            `~.Line2D` constructor. e.g. ``handle_style = {'style'='x'}`` will
            result in ``markerstyle = 'x'``.

        Notes
        -----
        Additional kwargs are passed on to ``self.poly`` which is the
        `~matplotlib.patches.Polygon` that draws the slider knob.  See the
        `.Polygon` documentation for valid property names (``facecolor``,
        ``edgecolor``, ``alpha``, etc.).
        

## Slider.hline {lead}
Drawing a longer line and clipping it to the track avoids
pixelation-related asymmetries.

## Slider._value_in_bounds {doc}
Makes sure *val* is with given bounds.

## Slider._update {doc}
Update the slider position.

## Slider._format {doc}
Pretty-print *val*.

## Slider._format#if:self.valfmt is not None/else/return {lead}
fmt.get_offset is actually the multiplicative factor, if any.

## Slider.set_val {doc}

        Set slider value to *val*.

        Parameters
        ----------
        val : float
        

## Slider.on_changed {doc}

        Connect *func* as callback function to changes of the slider value.

        Parameters
        ----------
        func : callable
            Function to call when slider is changed.
            The function must accept a single float as its arguments.

        Returns
        -------
        int
            Connection id (which can be used to disconnect *func*).
        

## RangeSlider {doc}

    A slider representing a range of floating point values. Defines the min and
    max of the range via the *val* attribute as a tuple of (min, max).

    Create a slider that defines a range contained within [*valmin*, *valmax*]
    in Axes *ax*. For the slider to remain responsive you must maintain a
    reference to it. Call :meth:`on_changed` to connect to the slider event.

    Attributes
    ----------
    val : tuple of float
        Slider value.
    

## RangeSlider.__init__ {doc}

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

        valinit : tuple of float or None, default: None
            The initial positions of the slider. If None the initial positions
            will be at the 25th and 75th percentiles of the range.

        valfmt : str, default: None
            %-format string used to format the slider values.  If None, a
            `.ScalarFormatter` is used instead.

        closedmin : bool, default: True
            Whether the slider interval is closed on the bottom.

        closedmax : bool, default: True
            Whether the slider interval is closed on the top.

        dragging : bool, default: True
            If True the slider can be dragged by the mouse.

        valstep : float, default: None
            If given, the slider will snap to multiples of *valstep*.

        orientation : {'horizontal', 'vertical'}, default: 'horizontal'
            The orientation of the slider.

        track_color : color, default: 'lightgrey'
            The color of the background track. The track is accessible for
            further styling via the *track* attribute.

        handle_style : dict
            Properties of the slider handles. Default values are

            ========= ===== ======= =========================================
            Key       Value Default Description
            ========= ===== ======= =========================================
            facecolor color 'white' The facecolor of the slider handles.
            edgecolor color '.75'   The edgecolor of the slider handles.
            size      int   10      The size of the slider handles in points.
            ========= ===== ======= =========================================

            Other values will be transformed as marker{foo} and passed to the
            `~.Line2D` constructor. e.g. ``handle_style = {'style'='x'}`` will
            result in ``markerstyle = 'x'``.

        Notes
        -----
        Additional kwargs are passed on to ``self.poly`` which is the
        `~matplotlib.patches.Polygon` that draws the slider knob.  See the
        `.Polygon` documentation for valid property names (``facecolor``,
        ``edgecolor``, ``alpha``, etc.).
        

## RangeSlider.val {lead}
Set a value to allow _value_in_bounds() to work.

## RangeSlider.__init__#if:valinit is None/assign:extent {lead}
Place at the 25th and 75th percentiles

## RangeSlider._update_selection_poly {doc}

        Update the vertices of the *self.poly* slider in-place
        to cover the data range *vmin*, *vmax*.
        

## RangeSlider._update_selection_poly#assign:verts {lead}
The vertices are positioned
 1 ------ 2
 |        |
0, 4 ---- 3

## RangeSlider._min_in_bounds {doc}
Ensure the new min value is between valmin and self.val[1].

## RangeSlider._max_in_bounds {doc}
Ensure the new max value is between valmax and self.val[0].

## RangeSlider._value_in_bounds {doc}
Clip min, max values to the bounds.

## RangeSlider._update_val_from_pos {doc}
Update the slider value based on a given position.

## RangeSlider._update {doc}
Update the slider position.

## RangeSlider._update#if:self.orientation == "vertical"~1 {lead}
determine which handle was grabbed

## RangeSlider._update#if:handle is not self._active_handle {lead}
these checks ensure smooth behavior if the handles swap which one
has a higher value. i.e. if one is dragged over and past the other.

## RangeSlider._format {doc}
Pretty-print *val*.

## RangeSlider._format#if:self.valfmt is not None/else/assign:s1 {lead}
fmt.get_offset is actually the multiplicative factor, if any.

## RangeSlider._format#if:self.valfmt is not None/else/return {lead}
Use f string to avoid issues with backslashes when cast to a str

## RangeSlider.set_min {doc}

        Set the lower value of the slider to *min*.

        Parameters
        ----------
        min : float
        

## RangeSlider.set_max {doc}

        Set the lower value of the slider to *max*.

        Parameters
        ----------
        max : float
        

## RangeSlider.set_val {doc}

        Set slider value to *val*.

        Parameters
        ----------
        val : tuple or array-like of float
        

## RangeSlider.on_changed {doc}

        Connect *func* as callback function to changes of the slider value.

        Parameters
        ----------
        func : callable
            Function to call when slider is changed. The function
            must accept a 2-tuple of floats as its argument.

        Returns
        -------
        int
            Connection id (which can be used to disconnect *func*).
        

## CheckButtons {doc}

    A GUI neutral set of check buttons.

    For the check buttons to remain responsive you must keep a
    reference to this object.

    Connect to the CheckButtons with the `.on_clicked` method.

    Attributes
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.

    labels : list of `.Text`

    rectangles : list of `.Rectangle`

    lines : list of (`.Line2D`, `.Line2D`) pairs
        List of lines for the x's in the checkboxes.  These lines exist for
        each box, but have ``set_visible(False)`` when its box is not checked.
    

## CheckButtons.__init__ {doc}

        Add check buttons to `matplotlib.axes.Axes` instance *ax*.

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The parent Axes for the widget.
        labels : list of str
            The labels of the check buttons.
        actives : list of bool, optional
            The initial check states of the buttons. The list must have the
            same length as *labels*. If not given, all buttons are unchecked.
        useblit : bool, default: True
            Use blitting for faster drawing if supported by the backend.
            See the tutorial :doc:`/tutorials/advanced/blitting` for details.
        label_props : dict, optional
            Dictionary of `.Text` properties to be used for the labels.

            .. versionadded:: 3.7
        frame_props : dict, optional
            Dictionary of scatter `.Collection` properties to be used for the
            check button frame. Defaults (label font size / 2)**2 size, black
            edgecolor, no facecolor, and 1.0 linewidth.

            .. versionadded:: 3.7
        check_props : dict, optional
            Dictionary of scatter `.Collection` properties to be used for the
            check button check. Defaults to (label font size / 2)**2 size,
            black color, and 1.0 linewidth.

            .. versionadded:: 3.7
        

## CheckButtons.__init__#call:self._init_status {lead}
The user may have passed custom colours in check_props, so we need to
create the checks (above), and modify the visibility after getting
whatever the user set.

## CheckButtons._clear {doc}
Internal event handler to clear the buttons.

## CheckButtons.set_label_props {doc}

        Set properties of the `.Text` labels.

        .. versionadded:: 3.7

        Parameters
        ----------
        props : dict
            Dictionary of `.Text` properties to be used for the labels.
        

## CheckButtons.set_frame_props {doc}

        Set properties of the check button frames.

        .. versionadded:: 3.7

        Parameters
        ----------
        props : dict
            Dictionary of `.Collection` properties to be used for the check
            button frames.
        

## CheckButtons.set_frame_props#if:'s' in props {trail}
Keep API consistent with constructor.

## CheckButtons.set_check_props {doc}

        Set properties of the check button checks.

        .. versionadded:: 3.7

        Parameters
        ----------
        props : dict
            Dictionary of `.Collection` properties to be used for the check
            button check.
        

## CheckButtons.set_check_props#if:'s' in props {trail}
Keep API consistent with constructor.

## CheckButtons.set_check_props#call:self._init_status {lead}
If new colours are supplied, then we must re-apply the status.

## CheckButtons.set_active {doc}

        Toggle (activate or deactivate) a check button by index.

        Callbacks will be triggered if :attr:`eventson` is True.

        Parameters
        ----------
        index : int
            Index of the check button to toggle.

        Raises
        ------
        ValueError
            If *index* is invalid.
        

## CheckButtons._init_status {doc}

        Initialize properties to match active status.

        The user may have passed custom colours in *check_props* to the
        constructor, or to `.set_check_props`, so we need to modify the
        visibility after getting whatever the user set.
        

## CheckButtons.get_status {doc}

        Return a list of the status (True/False) of all of the check buttons.
        

## CheckButtons.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## CheckButtons.disconnect {doc}
Remove the observer with connection id *cid*.

## TextBox {doc}

    A GUI neutral text input box.

    For the text box to remain responsive you must keep a reference to it.

    Call `.on_text_change` to be updated whenever the text changes.

    Call `.on_submit` to be updated whenever the user hits enter or
    leaves the text entry field.

    Attributes
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.
    label : `.Text`

    color : color
        The color of the text box when not hovering.
    hovercolor : color
        The color of the text box when hovering.
    

## TextBox.__init__ {doc}

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The `~.axes.Axes` instance the button will be placed into.
        label : str
            Label for this text box.
        initial : str
            Initial value in the text box.
        color : color
            The color of the box.
        hovercolor : color
            The color of the box when the mouse is over it.
        label_pad : float
            The distance between the label and the right side of the textbox.
        textalignment : {'left', 'center', 'right'}
            The horizontal location of the text.
        

## TextBox.text_disp {lead}
TextBox's text object should not parse mathtext at all.

## TextBox.__init__#call:ax.set/arg:xlim/item:0 {trail}
s.t. cursor appears from first click.

## TextBox._rendercursor#param:self {post}
this is a hack to figure out where the cursor should go.
we draw the text up to where the cursor should go, measure
and save its dimensions, draw the real text, then put the cursor
at the saved dimensions

## TextBox._rendercursor#if:self.ax.figure._get_renderer() is None {lead}
This causes a single extra draw if the figure has never been rendered
yet, which should be fine as we're going to repeatedly re-render the
figure later anyways.

## TextBox._rendercursor#assign:text {trail}
Save value before overwriting it.

## TextBox._rendercursor#if:bb_text.y0 == bb_text.y1 {trail}
Restoring the height if no text.

## TextBox._rendercursor#if:bb_text.y0 == bb_text.y1/elif:not widthtext {trail}
Keep width to 0.

## TextBox._rendercursor#if:bb_text.y0 == bb_text.y1/else {trail}
Move the cursor using width of bb_widthtext.

## TextBox.begin_typing#assign:stack {lead}
Disable keypress shortcuts, which may otherwise cause the figure to
be saved, closed, etc., until the user stops typing.  The way to
achieve this depends on whether toolmanager is in use.

## TextBox.begin_typing#assign:stack {trail}
Register cleanup actions when user stops typing.

## TextBox.begin_typing#if:toolmanager is not None/call:toolmanager.keypresslock {lead}
If using toolmanager, lock keypresses, and plan to release the
lock when typing stops.

## TextBox.begin_typing#if:toolmanager is not None/else/with:_api.suppress_matplotlib_deprecation_warning() {lead}
If not using toolmanager, disable all keypress-related rcParams.
Avoid spurious warnings if keymaps are getting deprecated.

## TextBox.stop_typing#if:notifysubmit and self.eventson/call:self._observers.process {lead}
Because process() might throw an error in the user's code, only
call it once we've already done our cleanup.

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

    Connect to the RadioButtons with the `.on_clicked` method.

    Attributes
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.
    activecolor : color
        The color of the selected button.
    labels : list of `.Text`
        The button labels.
    circles : list of `~.patches.Circle`
        The buttons.
    value_selected : str
        The label text of the currently selected button.
    

## RadioButtons.__init__ {doc}

        Add radio buttons to an `~.axes.Axes`.

        Parameters
        ----------
        ax : `~matplotlib.axes.Axes`
            The Axes to add the buttons to.
        labels : list of str
            The button labels.
        active : int
            The index of the initially selected button.
        activecolor : color
            The color of the selected button. The default is ``'blue'`` if not
            specified here or in *radio_props*.
        useblit : bool, default: True
            Use blitting for faster drawing if supported by the backend.
            See the tutorial :doc:`/tutorials/advanced/blitting` for details.
        label_props : dict or list of dict, optional
            Dictionary of `.Text` properties to be used for the labels.

            .. versionadded:: 3.7
        radio_props : dict, optional
            Dictionary of scatter `.Collection` properties to be used for the
            radio buttons. Defaults to (label font size / 2)**2 size, black
            edgecolor, and *activecolor* facecolor (when active).

            .. note::
                If a facecolor is supplied in *radio_props*, it will override
                *activecolor*. This may be used to provide an active color per
                button.

            .. versionadded:: 3.7
        

## RadioButtons.__init__#if:activecolor is not None/else/assign:activecolor {trail}
Default.

## RadioButtons._active_colors {lead}
The user may have passed custom colours in radio_props, so we need to
create the radios, and modify the visibility after getting whatever
the user set.

## RadioButtons._clear {doc}
Internal event handler to clear the buttons.

## RadioButtons._clicked#if:hasattr(self, "_circles") {trail}
Remove once circles is removed.

## RadioButtons.set_label_props {doc}

        Set properties of the `.Text` labels.

        .. versionadded:: 3.7

        Parameters
        ----------
        props : dict
            Dictionary of `.Text` properties to be used for the labels.
        

## RadioButtons.set_radio_props {doc}

        Set properties of the `.Text` labels.

        .. versionadded:: 3.7

        Parameters
        ----------
        props : dict
            Dictionary of `.Collection` properties to be used for the radio
            buttons.
        

## RadioButtons.set_radio_props#if:'s' in props {trail}
Keep API consistent with constructor.

## RadioButtons.activecolor~2#assign:labels {lead}
Make sure the deprecated version is updated.
Remove once circles is removed.

## RadioButtons.set_active {doc}

        Select button with number *index*.

        Callbacks will be triggered if :attr:`eventson` is True.
        

## RadioButtons.set_active#if:hasattr(self, "_circles") {trail}
Remove once circles is removed.

## RadioButtons.on_clicked {doc}

        Connect the callback function *func* to button click events.

        Returns a connection id, which can be used to disconnect the callback.
        

## RadioButtons.disconnect {doc}
Remove the observer with connection id *cid*.

## SubplotTool {doc}

    A tool to adjust the subplot params of a `matplotlib.figure.Figure`.
    

## SubplotTool.__init__ {doc}

        Parameters
        ----------
        targetfig : `.Figure`
            The figure instance to adjust.
        toolfig : `.Figure`
            The figure instance to embed the subplot tool into.
        

## SubplotTool.__init__#for:name, ax in zip(names, toolfig.subplots(len(names) + 1)) {lead}
The last subplot, removed below, keeps space for the "Reset" button.

## SubplotTool.__init__#assign:self.sliderleft.slidermax {lead}
constraints

## SubplotTool._on_reset#with:ExitStack()/call:stack.enter_context {lead}
Temporarily disable drawing on self and self's sliders, and
disconnect slider events (as the subplotparams can be temporarily
invalid, depending on the order in which they are restored).

## SubplotTool._on_reset#with:ExitStack()/for:slider in self._sliders~2 {lead}
Reset the slider to the initial position.

## SubplotTool._on_reset#if:self.drawon/call:event.canvas.draw {trail}
Redraw the subplottool canvas.

## SubplotTool._on_reset#call:self._on_slider_changed/arg:None {trail}
Apply changes to the target window.

## Cursor {doc}

    A crosshair cursor that spans the Axes and moves with mouse cursor.

    For the cursor to remain responsive you must keep a reference to it.

    Parameters
    ----------
    ax : `matplotlib.axes.Axes`
        The `~.axes.Axes` to attach the cursor to.
    horizOn : bool, default: True
        Whether to draw the horizontal line.
    vertOn : bool, default: True
        Whether to draw the vertical line.
    useblit : bool, default: False
        Use blitting for faster drawing if supported by the backend.
        See the tutorial :doc:`/tutorials/advanced/blitting` for details.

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
    multiple Axes.

    For the cursor to remain responsive you must keep a reference to it.

    Parameters
    ----------
    canvas : object
        This parameter is entirely unused and only kept for back-compatibility.

    axes : list of `matplotlib.axes.Axes`
        The `~.axes.Axes` to attach the cursor to.

    useblit : bool, default: True
        Use blitting for faster drawing if supported by the backend.
        See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.

    horizOn : bool, default: False
        Whether to draw the horizontal line.

    vertOn : bool, default: True
        Whether to draw the vertical line.

    Other Parameters
    ----------------
    **lineprops
        `.Line2D` properties that control the appearance of the lines.
        See also `~.Axes.axhline`.

    Examples
    --------
    See :doc:`/gallery/widgets/multicursor`.
    

## MultiCursor._canvas {lead}
canvas is stored only to provide the deprecated .canvas attribute;
once it goes away the unused argument won't need to be stored at all.

## MultiCursor.connect {doc}
Connect events.

## MultiCursor.disconnect {doc}
Disconnect events.

## MultiCursor.clear {doc}
Clear the cursor.

## MultiCursor.clear#if:self.useblit/for:canvas, info in self._canvas_infos.items()/if:canvas is not canvas.figure.canvas {lead}
someone has switched the canvas on us!  This happens if
`savefig` needs to save to a format the previous backend did
not support (e.g. saving a figure using an Agg based backend
saved to a vector format).

## _SelectorWidget._selection_completed {lead}
Set to True when a selection is completed, otherwise is False

## _SelectorWidget._eventpress {lead}
will save the data (position at mouseclick)

## _SelectorWidget._eventrelease {lead}
will save the data (pos. at mouserelease)

## _SelectorWidget._get_animated_artists {doc}

        Convenience method to get all animated artists of the figure containing
        this widget, excluding those already present in self.artists.
        The returned tuple is not sorted by 'z_order': z_order sorting is
        valid only when considering all artists and not only a subset of all
        artists.
        

## _SelectorWidget.update_background {doc}
Force an update of the background.

## _SelectorWidget.update_background#if:not self.useblit {lead}
If you add a call to `ignore` here, you'll want to check edge case:
`release` can call a draw event even when `ignore` is True.

## _SelectorWidget.update_background#assign:artists {lead}
Make sure that widget artists don't get accidentally included in the
background, by re-rendering the background if needed (and then
re-re-rendering the canvas with the visible widget artists).
We need to remove all artists which will be drawn when updating
the selector: if we have animated artists in the figure, it is safer
to redrawn by default, in case they have updated by the callback
zorder needs to be respected when redrawing

## _SelectorWidget.connect_default_events {doc}
Connect the major canvas events to methods.

## _SelectorWidget.ignore#if:not self.active or not self.ax.get_visible() {lead}
docstring inherited

## _SelectorWidget.ignore#if:not self.canvas.widgetlock.available(self) {lead}
If canvas was locked

## _SelectorWidget.ignore#if:self.validButtons is not None and event.button not in self.validButtons {lead}
Only do rectangle selection if event was triggered
with a desired button

## _SelectorWidget.ignore#if:self._eventpress is None {lead}
If no button was pressed yet ignore the event if it was out
of the Axes

## _SelectorWidget.ignore#if:event.button == self._eventpress.button {lead}
If a button was pressed, check if the release-button is the same.

## _SelectorWidget.ignore#return {lead}
If a button was pressed, check if the release-button is the same.

## _SelectorWidget.update {doc}
Draw using blit() or draw_idle(), depending on ``self.useblit``.

## _SelectorWidget.update#if:self.useblit/assign:artists {lead}
We need to draw all artists, which are not included in the
background, therefore we also draw self._get_animated_artists()
and we make sure that we respect z_order

## _SelectorWidget._get_data {doc}
Get the xdata and ydata for event, with limits.

## _SelectorWidget._clean_event {doc}

        Preprocess an event:

        - Replace *event* by the previous event if *event* has no ``xdata``.
        - Clip ``xdata`` and ``ydata`` to the axes limits.
        - Update the previous event.
        

## _SelectorWidget.press {doc}
Button press handler and validator.

## _SelectorWidget.press#if:not self.ignore(event)/if:key == self._state_modifier_keys['move'] {lead}
move state is locked in on a button press

## _SelectorWidget._press {doc}
Button press event handler.

## _SelectorWidget.release {doc}
Button release event handler and validator.

## _SelectorWidget._release {doc}
Button release event handler.

## _SelectorWidget.onmove {doc}
Cursor move event handler and validator.

## _SelectorWidget._onmove {doc}
Cursor move event handler.

## _SelectorWidget.on_scroll {doc}
Mouse scroll event handler and validator.

## _SelectorWidget._on_scroll {doc}
Mouse scroll event handler.

## _SelectorWidget.on_key_press {doc}
Key press event handler and validator for all selection widgets.

## _SelectorWidget.on_key_press#if:self.active/for:(state, modifier) in self._state_modifier_keys.items()/if:modifier in key.split('+')/if:state == 'rotate' {lead}
'rotate' is changing _state on press and is not removed
from _state when releasing

## _SelectorWidget._on_key_press {doc}
Key press event handler - for widget-specific key press actions.

## _SelectorWidget.on_key_release {doc}
Key release event handler and validator.

## _SelectorWidget.on_key_release#if:self.active/for:(state, modifier) in self._state_modifier_keys.items()/if:modifier in key.split('+') and state != 'rotate' {lead}
'rotate' is changing _state on press and is not removed
from _state when releasing

## _SelectorWidget._on_key_release {doc}
Key release event handler.

## _SelectorWidget.set_visible {doc}
Set the visibility of the selector artists.

## _SelectorWidget.get_visible {doc}
Get the visibility of the selector artists.

## _SelectorWidget.clear {doc}
Clear the selection and set the selector ready to make a new one.

## _SelectorWidget.artists {doc}
Tuple of the artists of the selector.

## _SelectorWidget.set_props {doc}

        Set the properties of the selector artist. See the `props` argument
        in the selector docstring to know which properties are supported.
        

## _SelectorWidget.set_handle_props {doc}

        Set the properties of the handles selector artist. See the
        `handle_props` argument in the selector docstring to know which
        properties are supported.
        

## _SelectorWidget.add_state {doc}

        Add a state to define the widget's behavior. See the
        `state_modifier_keys` parameters for details.

        Parameters
        ----------
        state : str
            Must be a supported state of the selector. See the
            `state_modifier_keys` parameters for details.

        Raises
        ------
        ValueError
            When the state is not supported by the selector.

        

## _SelectorWidget.remove_state {doc}

        Remove a state to define the widget's behavior. See the
        `state_modifier_keys` parameters for details.

        Parameters
        ----------
        value : str
            Must be a supported state of the selector. See the
            `state_modifier_keys` parameters for details.

        Raises
        ------
        ValueError
            When the state is not supported by the selector.

        

## SpanSelector._pressv {lead}
self._pressv is deprecated and we don't use it internally anymore
but we maintain it until it is removed

## SpanSelector.canvas {lead}
Reset canvas so that `new_axes` connects events.

## SpanSelector._handle_props {lead}
Setup handles

## SpanSelector._prev {lead}
prev attribute is deprecated but we still need to maintain it

## SpanSelector.new_axes {doc}
Set SpanSelector to operate on a new Axes.

## SpanSelector._selection_completed {lead}
Reset

## SpanSelector._setup_edge_handles#if:self.direction == 'horizontal' {lead}
Define initial position using the axis bounds to keep the same bounds

## SpanSelector._set_cursor {doc}
Update the canvas cursor based on direction of the selector.

## SpanSelector.connect_default_events#call:super().connect_default_events {lead}
docstring inherited

## SpanSelector._press {doc}
Button press event handler.

## SpanSelector._press#if:self._active_handle is None or not self._interactive/call:self.update {lead}
Clear previous rectangle before drawing new rectangle.

## SpanSelector._press#assign:self._pressv {lead}
self._pressv and self._prev are deprecated but we still need to
maintain them

## SpanSelector._visible {lead}
when the press event outside the span, we initially set the
visibility to False and extents to (v, v)
update will be called when setting the extents

## SpanSelector._press#if:self._active_handle is None and not self.ignore_event_outside/assign:self._visible~2 {lead}
We need to set the visibility back, so the span selector will be
drawn when necessary (span width > 0)

## SpanSelector.direction~1 {doc}
Direction of the span selector: 'vertical' or 'horizontal'.

## SpanSelector.direction~2 {doc}
Set the direction of the span selector.

## SpanSelector.direction~2#if:hasattr(self, '_direction') and direction != self._direction/call:self._selection_artist.remove {lead}
remove previous artists

## SpanSelector._release {doc}
Button release event handler.

## SpanSelector._release#assign:self._pressv {lead}
self._pressv is deprecated but we still need to maintain it

## SpanSelector._release#if:span <= self.minspan/call:self.set_visible {lead}
Remove span and set self._selection_completed = False

## SpanSelector._release#if:span <= self.minspan/if:self._selection_completed/call:self.onselect {lead}
Call onselect, only when the span is already existing

## SpanSelector._hover {doc}
Update the canvas cursor if it's over a handle.

## SpanSelector._hover#if:self._active_handle is not None or not self._selection_completed/return {lead}
Do nothing if button is pressed and a handle is active, which may
occur with drag_from_anywhere=True.
Do nothing if selection is not completed, which occurs when
a selector has been cleared

## SpanSelector._onmove {doc}
Motion notify event handler.

## SpanSelector._onmove#assign:self._prev {lead}
self._prev are deprecated but we still need to maintain it

## SpanSelector._onmove#if:self._active_handle == 'C' and self._extents_on_press is not None {lead}
move existing span
When "dragging from anywhere", `self._active_handle` is set to 'C'
(match notation used in the RectangleSelector)

## SpanSelector._onmove#if:self._active_handle == 'C' and self._extents_on_press is not None/elif:self._active_handle and self._active_handle != 'C' {lead}
resize an existing shape

## SpanSelector._onmove#if:self._active_handle == 'C' and self._extents_on_press is not None/else {lead}
new shape

## SpanSelector._onmove#if:self._active_handle == 'C' and self._extents_on_press is not None/else/if:self.ignore_event_outside and self._selection_completed {lead}
Don't create a new span if there is already one when
ignore_event_outside=True

## SpanSelector._set_active_handle {doc}
Set active handle based on the location of the mouse event.

## SpanSelector._set_active_handle#assign:e_idx, e_dist {lead}
Note: event.xdata/ydata in data coordinates, event.x/y in pixels

## SpanSelector._set_active_handle#if:'move' in self._state {lead}
Prioritise center handle over other handles
Use 'C' to match the notation used in the RectangleSelector

## SpanSelector._set_active_handle#if:'move' in self._state/elif:e_dist > self.grab_range/assign:self._active_handle {lead}
Not close to any handles

## SpanSelector._set_active_handle#if:'move' in self._state/elif:e_dist > self.grab_range/if:self.drag_from_anywhere and self._contains(event)/assign:self._active_handle {lead}
Check if we've clicked inside the region

## SpanSelector._set_active_handle#if:'move' in self._state/else/assign:self._active_handle {lead}
Closest to an edge handle

## SpanSelector._set_active_handle#assign:self._extents_on_press {lead}
Save coordinates of rectangle at the start of handle movement.

## SpanSelector._contains {doc}
Return True if event is within the patch.

## SpanSelector._snap {doc}
Snap values to a given array values (snap_values).

## SpanSelector._snap#assign:eps {lead}
take into account machine precision

## SpanSelector.extents~1 {doc}
Return extents of the span selector.

## SpanSelector.extents~2#if:self.snap_values is not None {lead}
Update displayed shape

## SpanSelector.extents~2#if:self._interactive/call:self._edge_handles.set_data {lead}
Update displayed handles

## ToolLineHandles {doc}

    Control handles for canvas tools.

    Parameters
    ----------
    ax : `matplotlib.axes.Axes`
        Matplotlib Axes where tool handles are displayed.
    positions : 1D array
        Positions of handles in data coordinates.
    direction : {"horizontal", "vertical"}
        Direction of handles, either 'vertical' or 'horizontal'
    line_props : dict, optional
        Additional line properties. See `matplotlib.lines.Line2D`.
    useblit : bool, default: True
        Whether to use blitting for faster drawing (if supported by the
        backend). See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.
    

## ToolLineHandles.positions {doc}
Positions of the handle in data coordinates.

## ToolLineHandles.direction {doc}
Direction of the handle: 'vertical' or 'horizontal'.

## ToolLineHandles.set_data {doc}

        Set x- or y-positions of handles, depending on if the lines are
        vertical or horizontal.

        Parameters
        ----------
        positions : tuple of length 2
            Set the positions of the handle in data coordinates
        

## ToolLineHandles.set_visible {doc}
Set the visibility state of the handles artist.

## ToolLineHandles.set_animated {doc}
Set the animated state of the handles artist.

## ToolLineHandles.remove {doc}
Remove the handles artist from the figure.

## ToolLineHandles.closest {doc}

        Return index and pixel distance to closest handle.

        Parameters
        ----------
        x, y : float
            x, y position from which the distance will be calculated to
            determinate the closest handle

        Returns
        -------
        index, distance : index of the handle and its distance from
            position x, y
        

## ToolHandles {doc}

    Control handles for canvas tools.

    Parameters
    ----------
    ax : `matplotlib.axes.Axes`
        Matplotlib Axes where tool handles are displayed.
    x, y : 1D arrays
        Coordinates of control handles.
    marker : str, default: 'o'
        Shape of marker used to display handle. See `matplotlib.pyplot.plot`.
    marker_props : dict, optional
        Additional marker properties. See `matplotlib.lines.Line2D`.
    useblit : bool, default: True
        Whether to use blitting for faster drawing (if supported by the
        backend). See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.
    

## ToolHandles.set_data {doc}
Set x and y positions of handles.

## ToolHandles.closest {doc}
Return index and pixel distance to closest index.

## ToolHandles.closest#assign:pts~2 {lead}
Transform data coordinates to pixel coordinates.

## RectangleSelector._allow_creation {lead}
State to allow the option of an interactive selector that can't be
interactively drawn. This is used in PolygonSelector as an
interactive bounding box to allow the polygon to be easily resized

## RectangleSelector._press {doc}
Button press event handler.

## RectangleSelector._press#if:self._interactive and self._selection_artist.get_visible() {lead}
make the drawn box/line visible get the click-coordinates,
button, ...

## RectangleSelector._press#if:(self._active_handle is None or not self._interactive) and self._allow_creation/call:self.update {lead}
Clear previous rectangle before drawing new rectangle.

## RectangleSelector._release {doc}
Button release event handler.

## RectangleSelector._release#assign:x0, x1, y0, y1 {lead}
update the eventpress and eventrelease with the resulting extents

## RectangleSelector._release#if:self.spancoords == 'data' {lead}
calculate dimensions of box or line

## RectangleSelector._release#if:spanx <= self.minspanx or spany <= self.minspany {lead}
check if drawn distance (if it exists) is not too small in
either x or y-direction

## RectangleSelector._release#if:spanx <= self.minspanx or spany <= self.minspany/if:self._selection_completed/call:self.onselect {lead}
Call onselect, only when the selection is already existing

## RectangleSelector._onmove {doc}

        Motion notify event handler.

        This can do one of four things:
        - Translate
        - Rotate
        - Re-size
        - Continue the creation of a new shape
        

## RectangleSelector._onmove#assign:state {lead}
The calculations are done for rotation at zero: we apply inverse
transformation to events except when we rotate and move

## RectangleSelector._onmove#assign:refmax {lead}
refmax is used when moving the corner handle with the square state
and is the maximum between refx and refy

## RectangleSelector._onmove#if:self._use_data_coordinates/else/assign:refx {lead}
Get dx/dy in display coordinates

## RectangleSelector._onmove#if:rotate {lead}
rotate an existing shape

## RectangleSelector._onmove#if:rotate/assign:a {lead}
calculate angle abc

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state {lead}
Keeping the center fixed

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state/if:'square' in state {lead}
hh, hw are half-height and half-width

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state/if:'square' in state/if:self._active_handle in self._corner_order {lead}
when using a corner, find which reference to use

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state/if:'square' in state/else/if:self._active_handle in ['E', 'W'] + self._corner_order {lead}
cancel changes in perpendicular direction

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state/else/if:'W' in self._active_handle {lead}
change sign of relative changes to simplify calculation
Switch variables so that x1 and/or y1 are updated on move

## RectangleSelector._onmove#if:rotate/elif:resize/if:'center' in state/else/if:'square' in state/if:self._active_handle in self._corner_order {lead}
when using a corner, find which reference to use

## RectangleSelector._onmove#if:rotate/else/assign:self._rotation {lead}
Create a new shape

## RectangleSelector._onmove#if:rotate/else/if:(self.ignore_event_outside and self._selection_completed) or not self._allow_creation {lead}
Don't create a new rectangle if there is already one when
ignore_event_outside=True

## RectangleSelector._onmove#if:rotate/else/if:'square' in state {lead}
square shape

## RectangleSelector._onmove#if:rotate/else/if:'center' in state {lead}
from center

## RectangleSelector._onmove#if:rotate/else/if:'center' in state/else {lead}
from corner

## RectangleSelector.corners {doc}

        Corners of rectangle in data coordinates from lower left,
        moving clockwise.
        

## RectangleSelector.edge_centers {doc}

        Midpoint of rectangle edges in data coordinates from left,
        moving anti-clockwise.
        

## RectangleSelector.center {doc}
Center of rectangle in data coordinates.

## RectangleSelector.extents~1 {doc}

        Return (xmin, xmax, ymin, ymax) in data coordinates as defined by the
        bounding box before rotation.
        

## RectangleSelector.extents~2#call:self._draw_shape {lead}
Update displayed shape

## RectangleSelector.extents~2#if:self._interactive/call:self._corner_handles.set_data {lead}
Update displayed handles

## RectangleSelector.rotation~1 {doc}

        Rotation in degree in interval [-45°, 45°]. The rotation is limited in
        range to keep the implementation simple.
        

## RectangleSelector.rotation~2#if:-45 <= value and value <= 45 {lead}
Restrict to a limited range of rotation [-45°, 45°] to avoid changing
order of handles

## RectangleSelector.rotation~2#if:-45 <= value and value <= 45/assign:self.extents {lead}
call extents setter to draw shape and update handles positions

## RectangleSelector._set_active_handle {doc}
Set active handle based on the location of the mouse event.

## RectangleSelector._set_active_handle#assign:c_idx, c_dist {lead}
Note: event.xdata/ydata in data coordinates, event.x/y in pixels

## RectangleSelector._set_active_handle#if:'move' in self._state/elif:m_dist < self.grab_range * 2 {lead}
Set active handle as closest handle, if mouse click is close enough.

## RectangleSelector._set_active_handle#if:'move' in self._state/elif:m_dist < self.grab_range * 2/assign:self._active_handle {lead}
Prioritise center handle over other handles

## RectangleSelector._set_active_handle#if:'move' in self._state/elif:c_dist > self.grab_range and e_dist > self.grab_range/if:self.drag_from_anywhere and self._contains(event) {lead}
Not close to any handles

## RectangleSelector._set_active_handle#if:'move' in self._state/elif:c_dist > self.grab_range and e_dist > self.grab_range/if:self.drag_from_anywhere and self._contains(event)/assign:self._active_handle {lead}
Check if we've clicked inside the region

## RectangleSelector._set_active_handle#if:'move' in self._state/elif:c_dist < e_dist/assign:self._active_handle {lead}
Closest to a corner handle

## RectangleSelector._set_active_handle#if:'move' in self._state/else/assign:self._active_handle {lead}
Closest to an edge handle

## RectangleSelector._contains {doc}
Return True if event is within the patch.

## RectangleSelector.geometry {doc}

        Return an array of shape (2, 5) containing the
        x (``RectangleSelector.geometry[1, :]``) and
        y (``RectangleSelector.geometry[0, :]``) data coordinates of the four
        corners of the rectangle starting and ending in the top left corner.
        

## EllipseSelector {doc}

    Select an elliptical region of an Axes.

    For the cursor to remain responsive you must keep a reference to it.

    Press and release events triggered at the same coordinates outside the
    selection will clear the selector, except when
    ``ignore_event_outside=True``.

    %s

    Examples
    --------
    :doc:`/gallery/widgets/rectangle_selector`
    

## LassoSelector {doc}

    Selection curve of an arbitrary shape.

    For the selector to remain responsive you must keep a reference to it.

    The selected path can be used in conjunction with `~.Path.contains_point`
    to select data points from an image.

    In contrast to `Lasso`, `LassoSelector` is written with an interface
    similar to `RectangleSelector` and `SpanSelector`, and will continue to
    interact with the Axes until disconnected.

    Example usage::

        ax = plt.subplot()
        ax.plot(x, y)

        def onselect(verts):
            print(verts)
        lasso = LassoSelector(ax, onselect)

    Parameters
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.
    onselect : function
        Whenever the lasso is released, the *onselect* function is called and
        passed the vertices of the selected path.
    useblit : bool, default: True
        Whether to use blitting for faster drawing (if supported by the
        backend). See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.
    props : dict, optional
        Properties with which the line is drawn, see `matplotlib.lines.Line2D`
        for valid properties. Default values are defined in ``mpl.rcParams``.
    button : `.MouseButton` or list of `.MouseButton`, optional
        The mouse buttons used for rectangle selection.  Default is ``None``,
        which corresponds to all buttons.
    

## LassoSelector.__init__#assign:props/key:visible {lead}
Note that self.useblit may be != useblit, if the canvas doesn't
support blitting.

## PolygonSelector {doc}

    Select a polygon region of an Axes.

    Place vertices with each mouse click, and make the selection by completing
    the polygon (clicking on the first vertex). Once drawn individual vertices
    can be moved by clicking and dragging with the left mouse button, or
    removed by clicking the right mouse button.

    In addition, the following modifier keys can be used:

    - Hold *ctrl* and click and drag a vertex to reposition it before the
      polygon has been completed.
    - Hold the *shift* key and click and drag anywhere in the Axes to move
      all vertices.
    - Press the *esc* key to start a new polygon.

    For the selector to remain responsive you must keep a reference to it.

    Parameters
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.

    onselect : function
        When a polygon is completed or modified after completion,
        the *onselect* function is called and passed a list of the vertices as
        ``(xdata, ydata)`` tuples.

    useblit : bool, default: False
        Whether to use blitting for faster drawing (if supported by the
        backend). See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.

    props : dict, optional
        Properties with which the line is drawn, see `matplotlib.lines.Line2D`
        for valid properties.
        Default:

            ``dict(color='k', linestyle='-', linewidth=2, alpha=0.5)``

    handle_props : dict, optional
        Artist properties for the markers drawn at the vertices of the polygon.
        See the marker arguments in `matplotlib.lines.Line2D` for valid
        properties.  Default values are defined in ``mpl.rcParams`` except for
        the default value of ``markeredgecolor`` which will be the same as the
        ``color`` property in *props*.

    grab_range : float, default: 10
        A vertex is selected (to complete the polygon or to move a vertex) if
        the mouse click is within *grab_range* pixels of the vertex.

    draw_bounding_box : bool, optional
        If `True`, a bounding box will be drawn around the polygon selector
        once it is complete. This box can be used to move and resize the
        selector.

    box_handle_props : dict, optional
        Properties to set for the box handles. See the documentation for the
        *handle_props* argument to `RectangleSelector` for more info.

    box_props : dict, optional
        Properties to set for the box. See the documentation for the *props*
        argument to `RectangleSelector` for more info.

    Examples
    --------
    :doc:`/gallery/widgets/polygon_selector_simple`
    :doc:`/gallery/widgets/polygon_selector_demo`

    Notes
    -----
    If only one point remains after removing points, the selector reverts to an
    incomplete state and you can start drawing a new polygon from the existing
    point.
    

## PolygonSelector.__init__#assign:state_modifier_keys {lead}
The state modifiers 'move', 'square', and 'center' are expected by
_SelectorWidget but are not supported by PolygonSelector
Note: could not use the existing 'move' state modifier in-place of
'move_all' because _SelectorWidget automatically discards 'move'
from the state on button release.

## PolygonSelector._add_box#assign:self._box._allow_creation {lead}
Set state that prevents the RectangleSelector from being created
by the user

## PolygonSelector._update_box#if:self._box is not None {lead}
Update selection box extents to the extents of the polygon

## PolygonSelector._old_box_extents {lead}
Save a copy

## PolygonSelector._scale_polygon {doc}

        Scale the polygon selector points when the bounding box is moved or
        scaled.

        This is set as a callback on the bounding box RectangleSelector.
        

## PolygonSelector._scale_polygon#assign:x1, y1, w1, h1 {lead}
Create transform from old box to new box

## PolygonSelector._scale_polygon#assign:new_verts {lead}
Update polygon verts.  Must be a list of tuples for consistency.

## PolygonSelector._remove_vertex {doc}
Remove vertex with index i.

## PolygonSelector._remove_vertex#if:len(self._xys) > 2 and self._selection_completed and i in (0, len(self._xys) - 1)/call:self._xys.pop~1 {lead}
If selecting the first or final vertex, remove both first and
last vertex as they are the same for a closed polygon

## PolygonSelector._remove_vertex#if:len(self._xys) > 2 and self._selection_completed and i in (0, len(self._xys) - 1)/call:self._xys.append {lead}
Close the polygon again by appending the new first vertex to the
end

## PolygonSelector._selection_completed {lead}
If only one point left, return to incomplete state to let user
start drawing again

## PolygonSelector._press {doc}
Button press event handler.

## PolygonSelector._press#if:(self._selection_completed or 'move_vertex' in self._state) and len(self._xys) > 0 {lead}
Check for selection of a tool handle.

## PolygonSelector._xys_at_press {lead}
Save the vertex positions at the time of the press event (needed to
support the 'move_all' state modifier).

## PolygonSelector._release {doc}
Button release event handler.

## PolygonSelector._release#if:self._active_handle_idx >= 0 {lead}
Release active tool handle.

## PolygonSelector._release#if:self._active_handle_idx >= 0/elif:len(self._xys) > 3 and self._xys[-1] == self._xys[0] {lead}
Complete the polygon.

## PolygonSelector._release#if:self._active_handle_idx >= 0/elif:not self._selection_completed and 'move_all' not in self._state and 'move_vertex' not in self._state {lead}
Place new vertex.

## PolygonSelector.onmove {doc}
Cursor move event handler and validator.

## PolygonSelector.onmove#if:not self.ignore(event) {lead}
Method overrides _SelectorWidget.onmove because the polygon selector
needs to process the move callback even if there is no button press.
_SelectorWidget.onmove include logic to ignore move event if
_eventpress is None.

## PolygonSelector._onmove {doc}
Cursor move event handler.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0 {lead}
Move the active vertex (ToolHandle).

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/if:idx == 0 and self._selection_completed {lead}
Also update the end of the polygon line if the first vertex is
the active handle and the polygon is completed.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/elif:'move_all' in self._state and self._eventpress {lead}
Move all vertices.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/elif:self._selection_completed or 'move_vertex' in self._state or 'move_all' in self._state {lead}
Do nothing if completed or waiting for a move.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else {lead}
Position pending vertex.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else/assign:x0, y0 {lead}
Calculate distance to the start vertex.

## PolygonSelector._onmove#if:self._active_handle_idx >= 0/else/if:len(self._xys) > 3 and v0_dist < self.grab_range {lead}
Lock on to the start vertex if near it and ready to complete.

## PolygonSelector._on_key_press {doc}
Key press event handler.

## PolygonSelector._on_key_press#if:not self._selection_completed and ('move_vertex' in self._state or 'move_all' in self._state) {lead}
Remove the pending vertex if entering the 'move_vertex' or
'move_all' mode

## PolygonSelector._on_key_release {doc}
Key release event handler.

## PolygonSelector._on_key_release#if:not self._selection_completed and (event.key == self._state_modifier_keys.get('move_vertex') or event.key == self._state_modifier_keys.get('move_all')) {lead}
Add back the pending vertex if leaving the 'move_vertex' or
'move_all' mode (by checking the released key)

## PolygonSelector._on_key_release#if:not self._selection_completed and (event.key == self._state_modifier_keys.get('move_vertex') or event.key == self._state_modifier_keys.get('move_all'))/elif:event.key == self._state_modifier_keys.get('clear') {lead}
Reset the polygon if the released key is the 'clear' key.

## PolygonSelector._draw_polygon {doc}
Redraw the polygon based on the new vertex positions.

## PolygonSelector._draw_polygon#if:self._selection_completed or (len(self._xys) > 3 and self._xys[-1] == self._xys[0]) {lead}
Only show one tool handle at the start and end vertex of the polygon
if the polygon is completed or the user is locked on to the start
vertex.

## PolygonSelector.verts~1 {doc}
The polygon vertices, as a list of ``(x, y)`` pairs.

## PolygonSelector.verts~2 {doc}

        Set the polygon vertices.

        This will remove any preexisting vertices, creating a complete polygon
        with the new vertices.
        

## Lasso {doc}

    Selection curve of an arbitrary shape.

    The selected path can be used in conjunction with
    `~matplotlib.path.Path.contains_point` to select data points from an image.

    Unlike `LassoSelector`, this must be initialized with a starting
    point *xy*, and the `Lasso` events are destroyed upon release.

    Parameters
    ----------
    ax : `~matplotlib.axes.Axes`
        The parent Axes for the widget.
    xy : (float, float)
        Coordinates of the start of the lasso.
    callback : callable
        Whenever the lasso is released, the *callback* function is called and
        passed the vertices of the selected path.
    useblit : bool, default: True
        Whether to use blitting for faster drawing (if supported by the
        backend). See the tutorial :doc:`/tutorials/advanced/blitting`
        for details.
    
