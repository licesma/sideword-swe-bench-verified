---
style: numpy
---

## <module> {doc}

================
Annotated cursor
================

Display a data cursor including a text box, which shows the plot point close
to the mouse pointer.

The new cursor inherits from `~matplotlib.widgets.Cursor` and demonstrates the
creation of new widgets and their event callbacks.

See also the :doc:`cross hair cursor
</gallery/event_handling/cursor_demo>`, which implements a cursor tracking the
plotted data, but without using inheritance and without displaying the
currently tracked coordinates.

.. note::
    The figure related to this example does not show the cursor, because that
    figure is automatically created in a build queue, where the first mouse
    movement, which triggers the cursor creation, is missing.



## AnnotatedCursor {doc}

    A crosshair cursor like `~matplotlib.widgets.Cursor` with a text showing \
    the current coordinates.

    For the cursor to remain responsive you must keep a reference to it.
    The data of the axis specified as *dataaxis* must be in ascending
    order. Otherwise, the `numpy.searchsorted` call might fail and the text
    disappears. You can satisfy the requirement by sorting the data you plot.
    Usually the data is already sorted (if it was created e.g. using
    `numpy.linspace`), but e.g. scatter plots might cause this problem.
    The cursor sticks to the plotted line.

    Parameters
    ----------
    line : `matplotlib.lines.Line2D`
        The plot line from which the data coordinates are displayed.

    numberformat : `python format string <https://docs.python.org/3/\
    library/string.html#formatstrings>`_, optional, default: "{0:.4g};{1:.4g}"
        The displayed text is created by calling *format()* on this string
        with the two coordinates.

    offset : (float, float) default: (5, 5)
        The offset in display (pixel) coordinates of the text position
        relative to the cross-hair.

    dataaxis : {"x", "y"}, optional, default: "x"
        If "x" is specified, the vertical cursor line sticks to the mouse
        pointer. The horizontal cursor line sticks to *line*
        at that x value. The text shows the data coordinates of *line*
        at the pointed x value. If you specify "y", it works in the opposite
        manner. But: For the "y" value, where the mouse points to, there might
        be multiple matching x values, if the plotted function is not biunique.
        Cursor and text coordinate will always refer to only one x value.
        So if you use the parameter value "y", ensure that your function is
        biunique.

    Other Parameters
    ----------------
    textprops : `matplotlib.text` properties as dictionary
        Specifies the appearance of the rendered text object.

    **cursorargs : `matplotlib.widgets.Cursor` properties
        Arguments passed to the internal `~matplotlib.widgets.Cursor` instance.
        The `matplotlib.axes.Axes` argument is mandatory! The parameter
        *useblit* can be set to *True* in order to achieve faster rendering.

    

## AnnotatedCursor.line {lead}
The line object, for which the coordinates are displayed

## AnnotatedCursor.numberformat {lead}
The format string, on which .format() is called for creating the text

## AnnotatedCursor.offset {lead}
Text position offset

## AnnotatedCursor.dataaxis {lead}
The axis in which the cursor position is looked up

## AnnotatedCursor.__init__#call:super().__init__ {lead}
First call baseclass constructor.
Draws cursor and remembers background for blitting.
Saves ax as class attribute.

## AnnotatedCursor.__init__#call:self.set_position {lead}
Default value for position of text.

## AnnotatedCursor.text {lead}
Create invisible animated text

## AnnotatedCursor.lastdrawnplotpoint {lead}
The position at which the cursor was last drawn

## AnnotatedCursor.onmove {doc}

        Overridden draw callback for cursor. Called when moving the mouse.
        

## AnnotatedCursor.onmove#if:self.ignore(event) {lead}
Leave method under the same conditions as in overridden method

## AnnotatedCursor.onmove#if:event.inaxes != self.ax {lead}
If the mouse left drawable area, we now make the text invisible.
Baseclass will redraw complete canvas after, which makes both text
and cursor disappear.

## AnnotatedCursor.onmove#assign:plotpoint {lead}
Get the coordinates, which should be displayed as text,
if the event coordinates are valid.

## AnnotatedCursor.onmove#if:event.xdata is not None and event.ydata is not None/assign:plotpoint {lead}
Get plot point related to current x position.
These coordinates are displayed in text.

## AnnotatedCursor.onmove#if:event.xdata is not None and event.ydata is not None/if:plotpoint is not None {lead}
Modify event, such that the cursor is displayed on the
plotted line, not at the mouse pointer,
if the returned plot point is valid

## AnnotatedCursor.onmove#if:plotpoint is not None and plotpoint == self.lastdrawnplotpoint {lead}
If the plotpoint is given, compare to last drawn plotpoint and
return if they are the same.
Skip even the call of the base class, because this would restore the
background, draw the cursor lines and would leave us the job to
re-draw the text.

## AnnotatedCursor.onmove#call:super().onmove {lead}
Baseclass redraws canvas and cursor. Due to blitting,
the added text is removed in this call, because the
background is redrawn.

## AnnotatedCursor.onmove#if:not self.get_active() or not self.visible {lead}
Check if the display of text is still necessary.
If not, just return.
This behaviour is also cloned from the base class.

## AnnotatedCursor.onmove#if:plotpoint is not None {lead}
Draw the widget, if event coordinates are valid.

## AnnotatedCursor.onmove#if:plotpoint is not None/assign:temp~1 {lead}
Update position and displayed text.
Position: Where the event occurred.
Text: Determined by set_position() method earlier
Position is transformed to pixel coordinates,
an offset is added there and this is transformed back.

## AnnotatedCursor.needclear {lead}
Tell base class, that we have drawn something.
Baseclass needs to know, that it needs to restore a clean
background, if the cursor leaves our figure context.

## AnnotatedCursor.onmove#if:plotpoint is not None/assign:self.lastdrawnplotpoint {lead}
Remember the recently drawn cursor position, so events for the
same position (mouse moves slightly between two plot points)
can be skipped

## AnnotatedCursor.onmove#if:plotpoint is not None/else {lead}
otherwise, make text invisible

## AnnotatedCursor.onmove#if:self.useblit {lead}
Draw changes. Cannot use _update method of baseclass,
because it would first restore the background, which
is done already and is not necessary.

## AnnotatedCursor.onmove#if:self.useblit/else/call:self.canvas.draw_idle {lead}
If blitting is deactivated, the overridden _update call made
by the base class immediately returned.
We still have to draw the changes.

## AnnotatedCursor.set_position {doc}

        Finds the coordinates, which have to be shown in text.

        The behaviour depends on the *dataaxis* attribute. Function looks
        up the matching plot coordinate for the given mouse position.

        Parameters
        ----------
        xpos : float
            The current x position of the cursor in data coordinates.
            Important if *dataaxis* is set to 'x'.
        ypos : float
            The current y position of the cursor in data coordinates.
            Important if *dataaxis* is set to 'y'.

        Returns
        -------
        ret : {2D array-like, None}
            The coordinates which should be displayed.
            *None* is the fallback value.
        

## AnnotatedCursor.set_position#assign:xdata {lead}
Get plot line data

## AnnotatedCursor.set_position#if:self.dataaxis == 'x' {lead}
The dataaxis attribute decides, in which axis we look up which cursor
coordinate.

## AnnotatedCursor.set_position#if:pos is not None and lim[0] <= pos <= lim[-1] {lead}
If position is valid and in valid plot data range.

## AnnotatedCursor.set_position#if:pos is not None and lim[0] <= pos <= lim[-1]/assign:index {lead}
Find closest x value in sorted x vector.
This requires the plotted data to be sorted.

## AnnotatedCursor.set_position#if:pos is not None and lim[0] <= pos <= lim[-1]/if:index < 0 or index >= len(data) {lead}
Return none, if this index is out of range.

## AnnotatedCursor.set_position#if:pos is not None and lim[0] <= pos <= lim[-1]/return {lead}
Return plot point as tuple.

## AnnotatedCursor.set_position#return {lead}
Return none if there is no good related point for this x position.

## AnnotatedCursor.clear {doc}

        Overridden clear callback for cursor, called before drawing the figure.
        

## AnnotatedCursor.clear#call:super().clear {lead}
The base class saves the clean background for blitting.
Text and cursor are invisible,
until the first mouse move event occurs.

## AnnotatedCursor._update {doc}

        Overridden method for either blitting or drawing the widget canvas.

        Passes call to base class if blitting is activated, only.
        In other cases, one draw_idle call is enough, which is placed
        explicitly in this class (see *onmove()*).
        In that case, `~matplotlib.widgets.Cursor` is not supposed to draw
        something using this method.
        

## cursor {lead~1}
A minimum call
Set useblit=True on most backends for enhanced performance
and pass the ax parameter to the Cursor base class.
cursor = AnnotatedCursor(line=lin[0], ax=ax, useblit=True)

## cursor {lead~2}
A more advanced call. Properties for text and lines are passed.
Watch the passed color names and the color of cursor line and text, to
relate the passed options to graphical elements.
The dataaxis parameter is still the default.

## t {lead}
Simulate a mouse move to (-2, 10), needed for online docs

## <module>#assign:fig, ax~2 {lead}
Trouble with non-biunique functions
-----------------------------------
A call demonstrating problems with the *dataaxis=y* parameter.
The text now looks up the matching x value for the current cursor y position
instead of vice versa. Hover your cursor to y=4. There are two x values
producing this y value: -2 and 2. The function is only unique,
but not biunique. Only one value is shown in the text.

## <module>#assign:t~2 {lead}
Simulate a mouse move to (-2, 10), needed for online docs
