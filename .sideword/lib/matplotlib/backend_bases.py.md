---
style: numpy
---

## <module> {doc}

Abstract base classes define the primitives that renderers and
graphics contexts must implement to serve as a Matplotlib backend.

`RendererBase`
    An abstract base class to handle drawing/rendering operations.

`FigureCanvasBase`
    The abstraction layer that separates the `.Figure` from the backend
    specific details like a user interface drawing area.

`GraphicsContextBase`
    An abstract base class that provides color, line styles, etc.

`Event`
    The base class for all of the Matplotlib event handling.  Derived classes
    such as `KeyEvent` and `MouseEvent` store the meta data like keys and
    buttons pressed, x and y locations in pixel and `~.axes.Axes` coordinates.

`ShowBase`
    The base class for the ``Show`` class of each interactive backend; the
    'show' callable is then set to ``Show.__call__``.

`ToolContainerBase`
    The base class for the Toolbar class of each interactive backend.


## _safe_pyplot_import {doc}

    Import and return ``pyplot``, correctly setting the backend if one is
    already forced.
    

## _safe_pyplot_import#try/except:ImportError {trail}
Likely due to a framework mismatch.

## _safe_pyplot_import#try/except:ImportError/if:current_framework is None/raise {trail}
No, something else went wrong, likely with the install...

## _safe_pyplot_import#try/except:ImportError/import:matplotlib.pyplot {trail}
Now this should succeed.

## register_backend {doc}

    Register a backend for saving to a given file format.

    Parameters
    ----------
    format : str
        File extension
    backend : module string or canvas class
        Backend for handling file output
    description : str, default: ""
        Description of the file type.
    

## get_registered_canvas_class {doc}

    Return the registered default canvas for given file format.
    Handles deferred import of required backend.
    

## RendererBase {doc}

    An abstract base class to handle drawing/rendering operations.

    The following methods must be implemented in the backend for full
    functionality (though just implementing `draw_path` alone would give a
    highly capable backend):

    * `draw_path`
    * `draw_image`
    * `draw_gouraud_triangles`

    The following methods *should* be implemented in the backend for
    optimization reasons:

    * `draw_text`
    * `draw_markers`
    * `draw_path_collection`
    * `draw_quad_mesh`
    

## RendererBase.open_group {doc}

        Open a grouping element with label *s* and *gid* (if set) as id.

        Only used by the SVG renderer.
        

## RendererBase.close_group {doc}

        Close a grouping element with label *s*.

        Only used by the SVG renderer.
        

## RendererBase.draw_path {doc}
Draw a `~.path.Path` instance using the given affine transform.

## RendererBase.draw_markers {doc}

        Draw a marker at each of *path*'s vertices (excluding control points).

        The base (fallback) implementation makes multiple calls to `draw_path`.
        Backends may want to override this method in order to draw the marker
        only once and reuse it multiple times.

        Parameters
        ----------
        gc : `.GraphicsContextBase`
            The graphics context.
        marker_trans : `matplotlib.transforms.Transform`
            An affine transform applied to the marker.
        trans : `matplotlib.transforms.Transform`
            An affine transform applied to the path.
        

## RendererBase.draw_path_collection {doc}

        Draw a collection of *paths*.

        Each path is first transformed by the corresponding entry
        in *all_transforms* (a list of (3, 3) matrices) and then by
        *master_transform*.  They are then translated by the corresponding
        entry in *offsets*, which has been first transformed by *offset_trans*.

        *facecolors*, *edgecolors*, *linewidths*, *linestyles*, and
        *antialiased* are lists that set the corresponding properties.

        *offset_position* is unused now, but the argument is kept for
        backwards compatibility.

        The base (fallback) implementation makes multiple calls to `draw_path`.
        Backends may want to override this in order to render each set of
        path data only once, and then reference that path multiple times with
        the different offsets, colors, styles etc.  The generator methods
        `_iter_collection_raw_paths` and `_iter_collection` are provided to
        help with (and standardize) the implementation across backends.  It
        is highly recommended to use those generators, so that changes to the
        behavior of `draw_path_collection` can be made globally.
        

## RendererBase.draw_path_collection#for:xo, yo, path_id, gc0, rgbFace in self._iter_collection( gc, list(path_ids), offsets, offset_trans, facecolors, edgecolors, linewidths, linestyles, antialiaseds, urls, offset_position)/if:xo != 0 or yo != 0 {lead}
Only apply another translation if we have an offset, else we
reuse the initial transform.

## RendererBase.draw_path_collection#for:xo, yo, path_id, gc0, rgbFace in self._iter_collection( gc, list(path_ids), offsets, offset_trans, facecolors, edgecolors, linewidths, linestyles, antialiaseds, urls, offset_position)/if:xo != 0 or yo != 0/assign:transform {lead}
The transformation can be used by multiple paths. Since
translate is a inplace operation, we need to copy the
transformation by .frozen() before applying the translation.

## RendererBase.draw_quad_mesh {doc}

        Draw a quadmesh.

        The base (fallback) implementation converts the quadmesh to paths and
        then calls `draw_path_collection`.
        

## RendererBase.draw_gouraud_triangle {doc}

        Draw a Gouraud-shaded triangle.

        Parameters
        ----------
        gc : `.GraphicsContextBase`
            The graphics context.
        points : (3, 2) array-like
            Array of (x, y) points for the triangle.
        colors : (3, 4) array-like
            RGBA colors for each point of the triangle.
        transform : `matplotlib.transforms.Transform`
            An affine transform to apply to the points.
        

## RendererBase.draw_gouraud_triangles {doc}

        Draw a series of Gouraud triangles.

        Parameters
        ----------
        points : (N, 3, 2) array-like
            Array of *N* (x, y) points for the triangles.
        colors : (N, 3, 4) array-like
            Array of *N* RGBA colors for each point of the triangles.
        transform : `matplotlib.transforms.Transform`
            An affine transform to apply to the points.
        

## RendererBase._iter_collection_raw_paths {doc}

        Helper method (along with `_iter_collection`) to implement
        `draw_path_collection` in a memory-efficient manner.

        This method yields all of the base path/transform combinations, given a
        master transform, a list of paths and list of transforms.

        The arguments should be exactly what is passed in to
        `draw_path_collection`.

        The backend should take each yielded path and transform and create an
        object that can be referenced (reused) later.
        

## RendererBase._iter_collection_uses_per_path {doc}

        Compute how many times each raw path object returned by
        `_iter_collection_raw_paths` would be used when calling
        `_iter_collection`. This is intended for the backend to decide
        on the tradeoff between using the paths in-line and storing
        them once and reusing. Rounds up in case the number of uses
        is not the same for every path.
        

## RendererBase._iter_collection {doc}

        Helper method (along with `_iter_collection_raw_paths`) to implement
        `draw_path_collection` in a memory-efficient manner.

        This method yields all of the path, offset and graphics context
        combinations to draw the path collection.  The caller should already
        have looped over the results of `_iter_collection_raw_paths` to draw
        this collection.

        The arguments should be the same as that passed into
        `draw_path_collection`, with the exception of *path_ids*, which is a
        list of arbitrary objects that the backend will use to reference one of
        the paths created in the `_iter_collection_raw_paths` stage.

        Each yielded result is of the form::

           xo, yo, path_id, gc, rgbFace

        where *xo*, *yo* is an offset; *path_id* is one of the elements of
        *path_ids*; *gc* is a graphics context and *rgbFace* is a color to
        use for filling the path.
        

## RendererBase._iter_collection.cycle_or_default#return {lead}
Cycle over *seq* if it is not empty; else always yield *default*.

## RendererBase.get_image_magnification {doc}

        Get the factor by which to magnify images passed to `draw_image`.
        Allows a backend to have images at a different resolution to other
        artists.
        

## RendererBase.draw_image {doc}

        Draw an RGBA image.

        Parameters
        ----------
        gc : `.GraphicsContextBase`
            A graphics context with clipping information.

        x : scalar
            The distance in physical units (i.e., dots or pixels) from the left
            hand side of the canvas.

        y : scalar
            The distance in physical units (i.e., dots or pixels) from the
            bottom side of the canvas.

        im : (N, M, 4) array-like of np.uint8
            An array of RGBA pixels.

        transform : `matplotlib.transforms.Affine2DBase`
            If and only if the concrete backend is written such that
            `option_scale_image` returns ``True``, an affine transformation
            (i.e., an `.Affine2DBase`) *may* be passed to `draw_image`.  The
            translation vector of the transformation is given in physical units
            (i.e., dots or pixels). Note that the transformation does not
            override *x* and *y*, and has to be applied *before* translating
            the result by *x* and *y* (this can be accomplished by adding *x*
            and *y* to the translation vector defined by *transform*).
        

## RendererBase.option_image_nocomposite {doc}

        Return whether image composition by Matplotlib should be skipped.

        Raster backends should usually return False (letting the C-level
        rasterizer take care of image composition); vector backends should
        usually return ``not rcParams["image.composite_image"]``.
        

## RendererBase.option_scale_image {doc}

        Return whether arbitrary affine transformations in `draw_image` are
        supported (True for most vector backends).
        

## RendererBase.draw_tex {doc}

        Draw a TeX instance.

        Parameters
        ----------
        gc : `.GraphicsContextBase`
            The graphics context.
        x : float
            The x location of the text in display coords.
        y : float
            The y location of the text baseline in display coords.
        s : str
            The TeX text string.
        prop : `~matplotlib.font_manager.FontProperties`
            The font properties.
        angle : float
            The rotation angle in degrees anti-clockwise.
        mtext : `matplotlib.text.Text`
            The original text object to be rendered.
        

## RendererBase.draw_text {doc}

        Draw a text instance.

        Parameters
        ----------
        gc : `.GraphicsContextBase`
            The graphics context.
        x : float
            The x location of the text in display coords.
        y : float
            The y location of the text baseline in display coords.
        s : str
            The text string.
        prop : `~matplotlib.font_manager.FontProperties`
            The font properties.
        angle : float
            The rotation angle in degrees anti-clockwise.
        ismath : bool or "TeX"
            If True, use mathtext parser. If "TeX", use tex for rendering.
        mtext : `matplotlib.text.Text`
            The original text object to be rendered.

        Notes
        -----
        **Note for backend implementers:**

        When you are trying to determine if you have gotten your bounding box
        right (which is what enables the text layout/alignment to work
        properly), it helps to change the line in text.py::

            if 0: bbox_artist(self, renderer)

        to if 1, and then the actual bounding box will be plotted along with
        your text.
        

## RendererBase._get_text_path_transform {doc}

        Return the text path and transform.

        Parameters
        ----------
        x : float
            The x location of the text in display coords.
        y : float
            The y location of the text baseline in display coords.
        s : str
            The text to be converted.
        prop : `~matplotlib.font_manager.FontProperties`
            The font property.
        angle : float
            Angle in degrees to render the text at.
        ismath : bool or "TeX"
            If True, use mathtext parser. If "TeX", use tex for rendering.
        

## RendererBase._draw_text_as_path {doc}

        Draw the text by converting them to paths using `.TextToPath`.

        Parameters
        ----------
        x : float
            The x location of the text in display coords.
        y : float
            The y location of the text baseline in display coords.
        s : str
            The text to be converted.
        prop : `~matplotlib.font_manager.FontProperties`
            The font property.
        angle : float
            Angle in degrees to render the text at.
        ismath : bool or "TeX"
            If True, use mathtext parser. If "TeX", use tex for rendering.
        

## RendererBase.get_text_width_height_descent {doc}

        Get the width, height, and descent (offset from the bottom
        to the baseline), in display coords, of the string *s* with
        `.FontProperties` *prop*.
        

## RendererBase.get_text_width_height_descent#if:ismath == 'TeX'/return {lead}
todo: handle properties

## RendererBase.get_text_width_height_descent#if:ismath/return {trail}
return width, height, descent

## RendererBase.get_text_width_height_descent#call:font.set_text {lead}
the width and height of unrotated string

## RendererBase.get_text_width_height_descent#assign:w {trail}
convert from subpixels

## RendererBase.flipy {doc}

        Return whether y values increase from top to bottom.

        Note that this only affects drawing of texts.
        

## RendererBase.get_canvas_width_height {doc}
Return the canvas width and height in display coords.

## RendererBase.get_texmanager {doc}
Return the `.TexManager` instance.

## RendererBase.new_gc {doc}
Return an instance of a `.GraphicsContextBase`.

## RendererBase.points_to_pixels {doc}

        Convert points to display units.

        You need to override this function (unless your backend
        doesn't have a dpi, e.g., postscript or svg).  Some imaging
        systems assume some value for pixels per inch::

            points to pixels = points * pixels_per_inch/72 * dpi/72

        Parameters
        ----------
        points : float or array-like

        Returns
        -------
        Points converted to pixels
        

## RendererBase.start_rasterizing {doc}

        Switch to the raster renderer.

        Used by `.MixedModeRenderer`.
        

## RendererBase.stop_rasterizing {doc}

        Switch back to the vector renderer and draw the contents of the raster
        renderer as an image on the vector renderer.

        Used by `.MixedModeRenderer`.
        

## RendererBase.start_filter {doc}

        Switch to a temporary renderer for image filtering effects.

        Currently only supported by the agg renderer.
        

## RendererBase.stop_filter {doc}

        Switch back to the original renderer.  The contents of the temporary
        renderer is processed with the *filter_func* and is drawn on the
        original renderer as an image.

        Currently only supported by the agg renderer.
        

## RendererBase._draw_disabled {doc}

        Context manager to temporary disable drawing.

        This is used for getting the drawn size of Artists.  This lets us
        run the draw process to update any Python state but does not pay the
        cost of the draw_XYZ calls on the canvas.
        

## GraphicsContextBase {doc}
An abstract base class that provides color, line styles, etc.

## GraphicsContextBase._forced_alpha {trail}
if True, _alpha overrides A from RGBA

## GraphicsContextBase._antialiased {trail}
use 0, 1 not True, False for extension code

## GraphicsContextBase.copy_properties {doc}
Copy properties from *gc* to self.

## GraphicsContextBase.restore {doc}

        Restore the graphics context from the stack - needed only
        for backends that save graphics contexts on a stack.
        

## GraphicsContextBase.get_alpha {doc}

        Return the alpha value used for blending - not supported on all
        backends.
        

## GraphicsContextBase.get_antialiased {doc}
Return whether the object should try to do antialiased rendering.

## GraphicsContextBase.get_capstyle {doc}
Return the `.CapStyle`.

## GraphicsContextBase.get_clip_rectangle {doc}

        Return the clip rectangle as a `~matplotlib.transforms.Bbox` instance.
        

## GraphicsContextBase.get_clip_path {doc}

        Return the clip path in the form (path, transform), where path
        is a `~.path.Path` instance, and transform is
        an affine transform to apply to the path before clipping.
        

## GraphicsContextBase.get_dashes {doc}

        Return the dash style as an (offset, dash-list) pair.

        See `.set_dashes` for details.

        Default value is (None, None).
        

## GraphicsContextBase.get_forced_alpha {doc}

        Return whether the value given by get_alpha() should be used to
        override any other alpha-channel values.
        

## GraphicsContextBase.get_joinstyle {doc}
Return the `.JoinStyle`.

## GraphicsContextBase.get_linewidth {doc}
Return the line width in points.

## GraphicsContextBase.get_rgb {doc}
Return a tuple of three or four floats from 0-1.

## GraphicsContextBase.get_url {doc}
Return a url if one is set, None otherwise.

## GraphicsContextBase.get_gid {doc}
Return the object identifier if one is set, None otherwise.

## GraphicsContextBase.get_snap {doc}

        Return the snap setting, which can be:

        * True: snap vertices to the nearest pixel center
        * False: leave vertices as-is
        * None: (auto) If the path contains only rectilinear line segments,
          round to the nearest pixel center
        

## GraphicsContextBase.set_alpha {doc}

        Set the alpha value used for blending - not supported on all backends.

        If ``alpha=None`` (the default), the alpha components of the
        foreground and fill colors will be used to set their respective
        transparencies (where applicable); otherwise, ``alpha`` will override
        them.
        

## GraphicsContextBase.set_antialiased {doc}
Set whether object should be drawn with antialiased rendering.

## GraphicsContextBase.set_antialiased#assign:self._antialiased {lead}
Use ints to make life easier on extension code trying to read the gc.

## GraphicsContextBase.set_capstyle {doc}

        Set how to draw endpoints of lines.

        Parameters
        ----------
        cs : `.CapStyle` or %(CapStyle)s
        

## GraphicsContextBase.set_clip_rectangle {doc}
Set the clip rectangle to a `.Bbox` or None.

## GraphicsContextBase.set_clip_path {doc}
Set the clip path to a `.TransformedPath` or None.

## GraphicsContextBase.set_dashes {doc}

        Set the dash style for the gc.

        Parameters
        ----------
        dash_offset : float
            Distance, in points, into the dash pattern at which to
            start the pattern. It is usually set to 0.
        dash_list : array-like or None
            The on-off sequence as points.  None specifies a solid line. All
            values must otherwise be non-negative (:math:`\\ge 0`).

        Notes
        -----
        See p. 666 of the PostScript
        `Language Reference
        <https://www.adobe.com/jp/print/postscript/pdfs/PLRM.pdf>`_
        for more info.
        

## GraphicsContextBase.set_foreground {doc}

        Set the foreground color.

        Parameters
        ----------
        fg : color
        isRGBA : bool
            If *fg* is known to be an ``(r, g, b, a)`` tuple, *isRGBA* can be
            set to True to improve performance.
        

## GraphicsContextBase.set_joinstyle {doc}

        Set how to draw connections between line segments.

        Parameters
        ----------
        js : `.JoinStyle` or %(JoinStyle)s
        

## GraphicsContextBase.set_linewidth {doc}
Set the linewidth in points.

## GraphicsContextBase.set_url {doc}
Set the url for links in compatible backends.

## GraphicsContextBase.set_gid {doc}
Set the id.

## GraphicsContextBase.set_snap {doc}

        Set the snap setting which may be:

        * True: snap vertices to the nearest pixel center
        * False: leave vertices as-is
        * None: (auto) If the path contains only rectilinear line segments,
          round to the nearest pixel center
        

## GraphicsContextBase.set_hatch {doc}
Set the hatch style (for fills).

## GraphicsContextBase.get_hatch {doc}
Get the current hatch style.

## GraphicsContextBase.get_hatch_path {doc}
Return a `.Path` for the current hatch.

## GraphicsContextBase.get_hatch_color {doc}
Get the hatch color.

## GraphicsContextBase.set_hatch_color {doc}
Set the hatch color.

## GraphicsContextBase.get_hatch_linewidth {doc}
Get the hatch linewidth.

## GraphicsContextBase.get_sketch_params {doc}

        Return the sketch parameters for the artist.

        Returns
        -------
        tuple or `None`

            A 3-tuple with the following elements:

            * ``scale``: The amplitude of the wiggle perpendicular to the
              source line.
            * ``length``: The length of the wiggle along the line.
            * ``randomness``: The scale factor by which the length is
              shrunken or expanded.

            May return `None` if no sketch parameters were set.
        

## GraphicsContextBase.set_sketch_params {doc}

        Set the sketch parameters.

        Parameters
        ----------
        scale : float, optional
            The amplitude of the wiggle perpendicular to the source line, in
            pixels.  If scale is `None`, or not provided, no sketch filter will
            be provided.
        length : float, default: 128
            The length of the wiggle along the line, in pixels.
        randomness : float, default: 16
            The scale factor by which the length is shrunken or expanded.
        

## TimerBase {doc}

    A base class for providing timer events, useful for things animations.
    Backends need to implement a few specific methods in order to use their
    own timing mechanisms so that the timer events are integrated into their
    event loops.

    Subclasses must override the following methods:

    - ``_timer_start``: Backend-specific code for starting the timer.
    - ``_timer_stop``: Backend-specific code for stopping the timer.

    Subclasses may additionally override the following methods:

    - ``_timer_set_single_shot``: Code for setting the timer to single shot
      operating mode, if supported by the timer object.  If not, the `Timer`
      class itself will store the flag and the ``_on_timer`` method should be
      overridden to support such behavior.

    - ``_timer_set_interval``: Code for setting the interval on the timer, if
      there is a method for doing so on the timer object.

    - ``_on_timer``: The internal function that any timer object should call,
      which will handle the task of running all callbacks that have been set.
    

## TimerBase.__init__ {doc}

        Parameters
        ----------
        interval : int, default: 1000ms
            The time between timer events in milliseconds.  Will be stored as
            ``timer.interval``.
        callbacks : list[tuple[callable, tuple, dict]]
            List of (func, args, kwargs) tuples that will be called upon
            timer events.  This list is accessible as ``timer.callbacks`` and
            can be manipulated directly, or the functions `add_callback` and
            `remove_callback` can be used.
        

## TimerBase.__init__#assign:self.interval {lead}
Set .interval and not ._interval to go through the property setter.

## TimerBase.__del__ {doc}
Need to stop timer and possibly disconnect timer.

## TimerBase.start {doc}

        Start the timer object.

        Parameters
        ----------
        interval : int, optional
            Timer interval in milliseconds; overrides a previously set interval
            if provided.
        

## TimerBase.stop {doc}
Stop the timer.

## TimerBase.interval~1 {doc}
The time between timer events, in milliseconds.

## TimerBase.interval~2#assign:interval {lead}
Force to int since none of the backends actually support fractional
milliseconds, and some error or give warnings.

## TimerBase.single_shot~1 {doc}
Whether this timer should stop after a single run.

## TimerBase.add_callback {doc}

        Register *func* to be called by timer when the event fires. Any
        additional arguments provided will be passed to *func*.

        This function returns *func*, which makes it possible to use it as a
        decorator.
        

## TimerBase.remove_callback {doc}

        Remove *func* from list of callbacks.

        *args* and *kwargs* are optional and used to distinguish between copies
        of the same function registered to be called with different arguments.
        This behavior is deprecated.  In the future, ``*args, **kwargs`` won't
        be considered anymore; to keep a specific callback removable by itself,
        pass it to `add_callback` as a `functools.partial` object.
        

## TimerBase._timer_set_interval {doc}
Used to set interval on underlying timer object.

## TimerBase._timer_set_single_shot {doc}
Used to set single shot on underlying timer object.

## TimerBase._on_timer {doc}

        Runs all function that have been registered as callbacks. Functions
        can return False (or 0) if they should not be called any more. If there
        are no callbacks, the timer is automatically stopped.
        

## TimerBase._on_timer#for:func, args, kwargs in self.callbacks/if:ret == 0 {lead}
docstring above explains why we use `if ret == 0` here,
instead of `if not ret`.
This will also catch `ret == False` as `False == 0`
but does not annoy the linters
https://docs.python.org/3/library/stdtypes.html#boolean-values

## Event {doc}

    A Matplotlib event.

    The following attributes are defined and shown with their default values.
    Subclasses may define additional attributes.

    Attributes
    ----------
    name : str
        The event name.
    canvas : `FigureCanvasBase`
        The backend-specific canvas instance generating the event.
    guiEvent
        The GUI event that triggered the Matplotlib event.
    

## Event._process {doc}
Generate an event with name ``self.name`` on ``self.canvas``.

## DrawEvent {doc}

    An event triggered by a draw operation on the canvas.

    In most backends, callbacks subscribed to this event will be fired after
    the rendering is complete but before the screen is updated. Any extra
    artists drawn to the canvas's renderer will be reflected without an
    explicit call to ``blit``.

    .. warning::

       Calling ``canvas.draw`` and ``canvas.blit`` in these callbacks may
       not be safe with all backends and may cause infinite recursion.

    A DrawEvent has a number of special attributes in addition to those defined
    by the parent `Event` class.

    Attributes
    ----------
    renderer : `RendererBase`
        The renderer for the draw event.
    

## ResizeEvent {doc}

    An event triggered by a canvas resize.

    A ResizeEvent has a number of special attributes in addition to those
    defined by the parent `Event` class.

    Attributes
    ----------
    width : int
        Width of the canvas in pixels.
    height : int
        Height of the canvas in pixels.
    

## CloseEvent {doc}
An event triggered by a figure being closed.

## LocationEvent {doc}

    An event that has a screen location.

    A LocationEvent has a number of special attributes in addition to those
    defined by the parent `Event` class.

    Attributes
    ----------
    x, y : int or None
        Event location in pixels from bottom left of canvas.
    inaxes : `~.axes.Axes` or None
        The `~.axes.Axes` instance over which the mouse is, if any.
    xdata, ydata : float or None
        Data coordinates of the mouse within *inaxes*, or *None* if the mouse
        is not over an Axes.
    modifiers : frozenset
        The keyboard modifiers currently being pressed (except for KeyEvent).
    

## LocationEvent._lastevent {lead}
Fully delete all occurrences of lastevent after deprecation elapses.

## LocationEvent.x {lead}
x position - pixels from left of canvas

## LocationEvent.y {lead}
y position - pixels from right of canvas

## LocationEvent.inaxes {trail}
the Axes instance the mouse is over

## LocationEvent.xdata {trail}
x coord of mouse in data coords

## LocationEvent.ydata {trail}
y coord of mouse in data coords

## LocationEvent.__init__#if:x is None or y is None/return {lead}
cannot check if event was in Axes if no (x, y) info

## LocationEvent._set_inaxes {lead}
Splitting _set_inaxes out is useful for the axes_leave_event handler: it
needs to generate synthetic LocationEvents with manually-set inaxes.  In
that latter case, xy has already been cast to int so it can directly be
read from self.x, self.y; in the normal case, however, it is more
accurate to pass the untruncated float x, y values passed to the ctor.

## MouseEvent {doc}

    A mouse event ('button_press_event', 'button_release_event', \
'scroll_event', 'motion_notify_event').

    A MouseEvent has a number of special attributes in addition to those
    defined by the parent `Event` and `LocationEvent` classes.

    Attributes
    ----------
    button : None or `MouseButton` or {'up', 'down'}
        The button pressed. 'up' and 'down' are used for scroll events.

        Note that LEFT and RIGHT actually refer to the "primary" and
        "secondary" buttons, i.e. if the user inverts their left and right
        buttons ("left-handed setting") then the LEFT button will be the one
        physically on the right.

        If this is unset, *name* is "scroll_event", and *step* is nonzero, then
        this will be set to "up" or "down" depending on the sign of *step*.

    key : None or str
        The key pressed when the mouse event triggered, e.g. 'shift'.
        See `KeyEvent`.

        .. warning::
           This key is currently obtained from the last 'key_press_event' or
           'key_release_event' that occurred within the canvas.  Thus, if the
           last change of keyboard state occurred while the canvas did not have
           focus, this attribute will be wrong.  On the other hand, the
           ``modifiers`` attribute should always be correct, but it can only
           report on modifier keys.

    step : float
        The number of scroll steps (positive for 'up', negative for 'down').
        This applies only to 'scroll_event' and defaults to 0 otherwise.

    dblclick : bool
        Whether the event is a double-click. This applies only to
        'button_press_event' and is False otherwise. In particular, it's
        not used in 'button_release_event'.

    Examples
    --------
    ::

        def on_press(event):
            print('you pressed', event.button, event.xdata, event.ydata)

        cid = fig.canvas.mpl_connect('button_press_event', on_press)
    

## PickEvent {doc}

    A pick event.

    This event is fired when the user picks a location on the canvas
    sufficiently close to an artist that has been made pickable with
    `.Artist.set_picker`.

    A PickEvent has a number of special attributes in addition to those defined
    by the parent `Event` class.

    Attributes
    ----------
    mouseevent : `MouseEvent`
        The mouse event that generated the pick.
    artist : `matplotlib.artist.Artist`
        The picked artist.  Note that artists are not pickable by default
        (see `.Artist.set_picker`).
    other
        Additional attributes may be present depending on the type of the
        picked object; e.g., a `.Line2D` pick may define different extra
        attributes than a `.PatchCollection` pick.

    Examples
    --------
    Bind a function ``on_pick()`` to pick events, that prints the coordinates
    of the picked data point::

        ax.plot(np.rand(100), 'o', picker=5)  # 5 points tolerance

        def on_pick(event):
            line = event.artist
            xdata, ydata = line.get_data()
            ind = event.ind
            print(f'on pick line: {xdata[ind]:.3f}, {ydata[ind]:.3f}')

        cid = fig.canvas.mpl_connect('pick_event', on_pick)
    

## KeyEvent {doc}

    A key event (key press, key release).

    A KeyEvent has a number of special attributes in addition to those defined
    by the parent `Event` and `LocationEvent` classes.

    Attributes
    ----------
    key : None or str
        The key(s) pressed. Could be *None*, a single case sensitive Unicode
        character ("g", "G", "#", etc.), a special key ("control", "shift",
        "f1", "up", etc.) or a combination of the above (e.g., "ctrl+alt+g",
        "ctrl+alt+G").

    Notes
    -----
    Modifier keys will be prefixed to the pressed key and will be in the order
    "ctrl", "alt", "super". The exception to this rule is when the pressed key
    is itself a modifier key, therefore "ctrl+alt" and "alt+control" can both
    be valid key values.

    Examples
    --------
    ::

        def on_key(event):
            print('you pressed', event.key, event.xdata, event.ydata)

        cid = fig.canvas.mpl_connect('key_press_event', on_key)
    

## _key_handler {lead}
Default callback for key events.

## _key_handler#if:event.name == "key_press_event" {lead}
Dead reckoning of key.

## _mouse_handler {lead}
Default callback for mouse events.

## _mouse_handler#if:event.name == "button_press_event" {lead}
Dead-reckoning of button and key.

## _mouse_handler#if:event.name == "motion_notify_event" {lead}
Emit axes_enter/axes_leave.

## _mouse_handler#if:event.name == "motion_notify_event"/if:last_axes != event.inaxes/if:last_axes is not None/try {lead}
Create a synthetic LocationEvent for the axes_leave_event.
Its inaxes attribute needs to be manually set (because the
cursor is actually *out* of that axes at that point); this is
done with the internal _set_inaxes method which ensures that
the xdata and ydata attributes are also correct.

## _mouse_handler#if:event.name == "motion_notify_event"/if:last_axes != event.inaxes/if:last_axes is not None/try/except:Exception/pass {trail}
The last canvas may already have been torn down.

## _get_renderer {doc}

    Get the renderer that would be used to save a `.Figure`.

    If you need a renderer without any active draw methods use
    renderer._draw_disabled to temporary patch them out at your call site.
    

## _get_renderer#param:figure {post}
This is implemented by triggering a draw, then immediately jumping out of
Figure.draw() by raising an exception.

## _get_renderer#with:cbook._setattr_cm(figure, draw=_draw), ExitStack()/if:print_method is None/assign:print_method {lead}
Even for a canvas' default output type, a canvas switch may be
needed, e.g. for FigureCanvasBase.

## _no_output_draw#call:figure.draw_without_rendering {lead}
_no_output_draw was promoted to the figure level, but
keep this here in case someone was calling it...

## _is_non_interactive_terminal_ipython {doc}

    Return whether we are in a terminal IPython, but non interactive.

    When in _terminal_ IPython, ip.parent will have and `interact` attribute,
    if this attribute is False we do not setup eventloop integration as the
    user will _not_ interact with IPython. In all other case (ZMQKernel, or is
    interactive), we do.
    

## FigureCanvasBase {doc}

    The canvas the figure renders into.

    Attributes
    ----------
    figure : `matplotlib.figure.Figure`
        A high-level figure instance.
    

## FigureCanvasBase.required_interactive_framework {lead}
Set to one of {"qt", "gtk3", "gtk4", "wx", "tk", "macosx"} if an
interactive framework is required, or None otherwise.

## FigureCanvasBase.manager_class {lead}
The manager class instantiated by new_manager.
(This is defined as a classproperty because the manager class is
currently defined *after* the canvas class, but one could also assign
``FigureCanvasBase.manager_class = FigureManagerBase``
after defining both classes.)

## FigureCanvasBase.supports_blit {doc}
If this Canvas sub-class supports blitting.

## FigureCanvasBase._button {trail}
the button pressed

## FigureCanvasBase._key {trail}
the key pressed

## FigureCanvasBase.mouse_grabber {trail}
the Axes currently grabbing mouse

## FigureCanvasBase.toolbar {trail}
NavigationToolbar2 will set me

## FigureCanvasBase.__init__#assign:figure._original_dpi {lead}
We don't want to scale up the figure DPI more than once.

## FigureCanvasBase.__init__#call:super().__init__ {trail}
Typically the GUI widget init (if any).

## FigureCanvasBase._fix_ipython_backend2gui#if:sys.modules.get("IPython") is None {lead}
Fix hard-coded module -> toolkit mapping in IPython (used for
`ipython --auto`).  This cannot be done at import time due to
ordering issues, so we do it when creating a canvas, and should only
be done once per class (hence the `cache`).

## FigureCanvasBase._fix_ipython_backend2gui#if:not hasattr(pt, "backend2gui") or not hasattr(ip, "enable_matplotlib")/return {lead}
In case we ever move the patch to IPython and remove these APIs,
don't break on our side.

## FigureCanvasBase.new_manager {doc}

        Create a new figure manager for *figure*, using this canvas class.

        Notes
        -----
        This method should not be reimplemented in subclasses.  If
        custom manager creation logic is needed, please reimplement
        ``FigureManager.create_with_canvas``.
        

## FigureCanvasBase.is_saving {doc}

        Return whether the renderer is in the process of saving
        to a file, rather than rendering for an on-screen buffer.
        

## FigureCanvasBase.blit {doc}
Blit the canvas in bbox (default entire canvas).

## FigureCanvasBase.resize {doc}

        UNUSED: Set the canvas size in pixels.

        Certain backends may implement a similar method internally, but this is
        not a requirement of, nor is it used by, Matplotlib itself.
        

## FigureCanvasBase.resize#if:hasattr(super(), "resize") {lead}
The entire method is actually deprecated, but we allow pass-through
to a parent class to support e.g. QWidget.resize.

## FigureCanvasBase.draw_event {doc}
Pass a `DrawEvent` to all functions connected to ``draw_event``.

## FigureCanvasBase.resize_event {doc}

        Pass a `ResizeEvent` to all functions connected to ``resize_event``.
        

## FigureCanvasBase.close_event {doc}

        Pass a `CloseEvent` to all functions connected to ``close_event``.
        

## FigureCanvasBase.close_event#try/except:(TypeError, AttributeError)/pass {post}
Suppress the TypeError when the python session is being killed.
It may be that a better solution would be a mechanism to
disconnect all callbacks upon shutdown.
AttributeError occurs on OSX with qt4agg upon exiting
with an open window; 'callbacks' attribute no longer exists.

## FigureCanvasBase.key_press_event {doc}

        Pass a `KeyEvent` to all functions connected to ``key_press_event``.
        

## FigureCanvasBase.key_release_event {doc}

        Pass a `KeyEvent` to all functions connected to ``key_release_event``.
        

## FigureCanvasBase.pick_event {doc}

        Callback processing for pick events.

        This method will be called by artists who are picked and will
        fire off `PickEvent` callbacks registered listeners.

        Note that artists are not pickable by default (see
        `.Artist.set_picker`).
        

## FigureCanvasBase.scroll_event {doc}

        Callback processing for scroll events.

        Backend derived classes should call this function on any
        scroll wheel event.  (*x*, *y*) are the canvas coords ((0, 0) is lower
        left).  button and key are as defined in `MouseEvent`.

        This method will call all functions connected to the 'scroll_event'
        with a `MouseEvent` instance.
        

## FigureCanvasBase.button_press_event {doc}

        Callback processing for mouse button press events.

        Backend derived classes should call this function on any mouse
        button press.  (*x*, *y*) are the canvas coords ((0, 0) is lower left).
        button and key are as defined in `MouseEvent`.

        This method will call all functions connected to the
        'button_press_event' with a `MouseEvent` instance.
        

## FigureCanvasBase.button_release_event {doc}

        Callback processing for mouse button release events.

        Backend derived classes should call this function on any mouse
        button release.

        This method will call all functions connected to the
        'button_release_event' with a `MouseEvent` instance.

        Parameters
        ----------
        x : float
            The canvas coordinates where 0=left.
        y : float
            The canvas coordinates where 0=bottom.
        guiEvent
            The native UI event that generated the Matplotlib event.
        

## FigureCanvasBase.motion_notify_event#decorator:_api.deprecated {lead}
Also remove _lastx, _lasty when this goes away.

## FigureCanvasBase.motion_notify_event {doc}

        Callback processing for mouse movement events.

        Backend derived classes should call this function on any
        motion-notify-event.

        This method will call all functions connected to the
        'motion_notify_event' with a `MouseEvent` instance.

        Parameters
        ----------
        x : float
            The canvas coordinates where 0=left.
        y : float
            The canvas coordinates where 0=bottom.
        guiEvent
            The native UI event that generated the Matplotlib event.
        

## FigureCanvasBase.leave_notify_event {doc}

        Callback processing for the mouse cursor leaving the canvas.

        Backend derived classes should call this function when leaving
        canvas.

        Parameters
        ----------
        guiEvent
            The native UI event that generated the Matplotlib event.
        

## FigureCanvasBase.enter_notify_event {doc}

        Callback processing for the mouse cursor entering the canvas.

        Backend derived classes should call this function when entering
        canvas.

        Parameters
        ----------
        guiEvent
            The native UI event that generated the Matplotlib event.
        xy : (float, float)
            The coordinate location of the pointer when the canvas is entered.
        

## FigureCanvasBase.inaxes {doc}

        Return the topmost visible `~.axes.Axes` containing the point *xy*.

        Parameters
        ----------
        xy : (float, float)
            (x, y) pixel positions from left/bottom of the canvas.

        Returns
        -------
        `~matplotlib.axes.Axes` or None
            The topmost visible Axes containing the point, or None if there
            is no Axes at the point.
        

## FigureCanvasBase.grab_mouse {doc}

        Set the child `~.axes.Axes` which is grabbing the mouse events.

        Usually called by the widgets themselves. It is an error to call this
        if the mouse is already grabbed by another Axes.
        

## FigureCanvasBase.release_mouse {doc}

        Release the mouse grab held by the `~.axes.Axes` *ax*.

        Usually called by the widgets. It is ok to call this even if *ax*
        doesn't have the mouse grab currently.
        

## FigureCanvasBase.set_cursor {doc}

        Set the current cursor.

        This may have no effect if the backend does not display anything.

        If required by the backend, this method should trigger an update in
        the backend event loop after the cursor is set, as this method may be
        called e.g. before a long-running task during which the GUI is not
        updated.

        Parameters
        ----------
        cursor : `.Cursors`
            The cursor to display over the canvas. Note: some backends may
            change the cursor for the entire window.
        

## FigureCanvasBase.draw {doc}

        Render the `.Figure`.

        This method must walk the artist tree, even if no output is produced,
        because it triggers deferred work that users may want to access
        before saving output to disk. For example computing limits,
        auto-limits, and tick values.
        

## FigureCanvasBase.draw_idle {doc}

        Request a widget redraw once control returns to the GUI event loop.

        Even if multiple calls to `draw_idle` occur before control returns
        to the GUI event loop, the figure will only be rendered once.

        Notes
        -----
        Backends may choose to override the method and implement their own
        strategy to prevent multiple renderings.

        

## FigureCanvasBase.device_pixel_ratio {doc}

        The ratio of physical to logical pixels used for the canvas on screen.

        By default, this is 1, meaning physical and logical pixels are the same
        size. Subclasses that support High DPI screens may set this property to
        indicate that said ratio is different. All Matplotlib interaction,
        unless working directly with the canvas, remains in logical pixels.

        

## FigureCanvasBase._set_device_pixel_ratio {doc}

        Set the ratio of physical to logical pixels used for the canvas.

        Subclasses that support High DPI screens can set this property to
        indicate that said ratio is different. The canvas itself will be
        created at the physical size, while the client side will use the
        logical size. Thus the DPI of the Figure will change to be scaled by
        this ratio. Implementations that support High DPI screens should use
        physical pixels for events so that transforms back to Axes space are
        correct.

        By default, this is 1, meaning physical and logical pixels are the same
        size.

        Parameters
        ----------
        ratio : float
            The ratio of logical to physical pixels used for the canvas.

        Returns
        -------
        bool
            Whether the ratio has changed. Backends may interpret this as a
            signal to resize the window, repaint the canvas, or change any
            other relevant properties.
        

## FigureCanvasBase._set_device_pixel_ratio#assign:dpi {lead}
In cases with mixed resolution displays, we need to be careful if the
device pixel ratio changes - in this case we need to resize the
canvas accordingly. Some backends provide events that indicate a
change in DPI, but those that don't will update this before drawing.

## FigureCanvasBase.get_width_height {doc}

        Return the figure width and height in integral points or pixels.

        When the figure is used on High DPI screens (and the backend supports
        it), the truncation to integers occurs after scaling by the device
        pixel ratio.

        Parameters
        ----------
        physical : bool, default: False
            Whether to return true physical pixels or logical pixels. Physical
            pixels may be used by backends that support HiDPI, but still
            configure the canvas using its actual size.

        Returns
        -------
        width, height : int
            The size of the figure, in points or pixels, depending on the
            backend.
        

## FigureCanvasBase.get_supported_filetypes {doc}
Return dict of savefig file formats supported by this backend.

## FigureCanvasBase.get_supported_filetypes_grouped {doc}

        Return a dict of savefig file formats supported by this backend,
        where the keys are a file type name, such as 'Joint Photographic
        Experts Group', and the values are a list of filename extensions used
        for that filetype, such as ['jpg', 'jpeg'].
        

## FigureCanvasBase._switch_canvas_and_return_print_method {doc}

        Context manager temporarily setting the canvas for saving the figure::

            with canvas._switch_canvas_and_return_print_method(fmt, backend) \\
                    as print_method:
                # ``print_method`` is a suitable ``print_{fmt}`` method, and
                # the figure's canvas is temporarily switched to the method's
                # canvas within the with... block.  ``print_method`` is also
                # wrapped to suppress extra kwargs passed by ``print_figure``.

        Parameters
        ----------
        fmt : str
            If *backend* is None, then determine a suitable canvas class for
            saving to format *fmt* -- either the current canvas class, if it
            supports *fmt*, or whatever `get_registered_canvas_class` returns;
            switch the figure canvas to that canvas class.
        backend : str or None, default: None
            If not None, switch the figure canvas to the ``FigureCanvas`` class
            of the given backend.
        

## FigureCanvasBase._switch_canvas_and_return_print_method#if:backend is not None/assign:canvas_class {lead}
Return a specific canvas class, if requested.

## FigureCanvasBase._switch_canvas_and_return_print_method#if:backend is not None/elif:hasattr(self, f"print_{fmt}")/assign:canvas {lead}
Return the current canvas if it supports the requested format.

## FigureCanvasBase._switch_canvas_and_return_print_method#if:backend is not None/elif:hasattr(self, f"print_{fmt}")/assign:canvas_class {trail}
Skip call to switch_backends.

## FigureCanvasBase._switch_canvas_and_return_print_method#if:backend is not None/else/assign:canvas_class {lead}
Return a default canvas for the requested format, if it exists.

## FigureCanvasBase._switch_canvas_and_return_print_method#assign:mod {lead}
partialmethod, e.g. backend_wx.

## FigureCanvasBase._switch_canvas_and_return_print_method#if:mod.startswith(("matplotlib.", "mpl_toolkits."))/assign:optional_kws {lead}
Passed by print_figure for other renderers.

## FigureCanvasBase._switch_canvas_and_return_print_method#if:mod.startswith(("matplotlib.", "mpl_toolkits."))/else {trail}
Let third-parties do as they see fit.

## FigureCanvasBase.print_figure {doc}

        Render the figure to hardcopy. Set the figure patch face and edge
        colors.  This is useful because some of the GUIs have a gray figure
        face color background and you'll probably want to override this on
        hardcopy.

        Parameters
        ----------
        filename : str or path-like or file-like
            The file where the figure is saved.

        dpi : float, default: :rc:`savefig.dpi`
            The dots per inch to save the figure in.

        facecolor : color or 'auto', default: :rc:`savefig.facecolor`
            The facecolor of the figure.  If 'auto', use the current figure
            facecolor.

        edgecolor : color or 'auto', default: :rc:`savefig.edgecolor`
            The edgecolor of the figure.  If 'auto', use the current figure
            edgecolor.

        orientation : {'landscape', 'portrait'}, default: 'portrait'
            Only currently applies to PostScript printing.

        format : str, optional
            Force a specific file format. If not given, the format is inferred
            from the *filename* extension, and if that fails from
            :rc:`savefig.format`.

        bbox_inches : 'tight' or `.Bbox`, default: :rc:`savefig.bbox`
            Bounding box in inches: only the given portion of the figure is
            saved.  If 'tight', try to figure out the tight bbox of the figure.

        pad_inches : float or 'layout', default: :rc:`savefig.pad_inches`
            Amount of padding in inches around the figure when bbox_inches is
            'tight'. If 'layout' use the padding from the constrained or
            compressed layout engine; ignored if one of those engines is not in
            use.

        bbox_extra_artists : list of `~matplotlib.artist.Artist`, optional
            A list of extra artists that will be considered when the
            tight bbox is calculated.

        backend : str, optional
            Use a non-default backend to render the file, e.g. to render a
            png file with the "cairo" backend rather than the default "agg",
            or a pdf file with the "pgf" backend rather than the default
            "pdf".  Note that the default backend is normally sufficient.  See
            :ref:`the-builtin-backends` for a list of valid backends for each
            file format.  Custom backends can be referenced as "module://...".
        

## FigureCanvasBase.print_figure#if:format is None/if:isinstance(filename, os.PathLike) {lead}
get format from filename, or from backend's default filetype

## FigureCanvasBase.print_figure#with:cbook._setattr_cm(self, manager=None), self._switch_canvas_and_return_print_method(format, backend) as print_method, cbook._setattr_cm(self.figure, dpi=dpi), cbook._setattr_cm(self.figure.canvas, _device_pixel_ratio=1), cbook._setattr_cm(self.figure.canvas, _is_saving=True), ExitStack() {lead}
Remove the figure manager, if any, to avoid resizing the GUI widget.

## FigureCanvasBase.print_figure#with:cbook._setattr_cm(self, manager=None), self._switch_canvas_and_return_print_method(format, backend) as print_method, cbook._setattr_cm(self.figure, dpi=dpi), cbook._setattr_cm(self.figure.canvas, _device_pixel_ratio=1), cbook._setattr_cm(self.figure.canvas, _is_saving=True), ExitStack()/if:layout_engine is not None or bbox_inches == "tight"/assign:renderer {lead}
we need to trigger a draw before printing to make sure
CL works.  "tight" also needs a draw to get the right
locations:

## FigureCanvasBase.print_figure#with:cbook._setattr_cm(self, manager=None), self._switch_canvas_and_return_print_method(format, backend) as print_method, cbook._setattr_cm(self.figure, dpi=dpi), cbook._setattr_cm(self.figure.canvas, _device_pixel_ratio=1), cbook._setattr_cm(self.figure.canvas, _is_saving=True), ExitStack()/if:bbox_inches/assign:restore_bbox {lead}
call adjust_bbox to save only the given area

## FigureCanvasBase.print_figure#with:cbook._setattr_cm(self, manager=None), self._switch_canvas_and_return_print_method(format, backend) as print_method, cbook._setattr_cm(self.figure, dpi=dpi), cbook._setattr_cm(self.figure.canvas, _device_pixel_ratio=1), cbook._setattr_cm(self.figure.canvas, _is_saving=True), ExitStack()/call:stack.enter_context {lead}
we have already done layout above, so turn it off:

## FigureCanvasBase.print_figure#with:cbook._setattr_cm(self, manager=None), self._switch_canvas_and_return_print_method(format, backend) as print_method, cbook._setattr_cm(self.figure, dpi=dpi), cbook._setattr_cm(self.figure.canvas, _device_pixel_ratio=1), cbook._setattr_cm(self.figure.canvas, _is_saving=True), ExitStack()/try/with:cbook._setattr_cm(self.figure, dpi=dpi) {lead}
_get_renderer may change the figure dpi (as vector formats
force the figure dpi to 72), so we need to set it again here.

## FigureCanvasBase.get_default_filetype {doc}

        Return the default savefig file format as specified in
        :rc:`savefig.format`.

        The returned string does not include a period. This method is
        overridden in backends that only support a single file type.
        

## FigureCanvasBase.get_default_filename {doc}

        Return a string, which includes extension, suitable for use as
        a default filename.
        

## FigureCanvasBase.switch_backends {doc}

        Instantiate an instance of FigureCanvasClass

        This is used for backend switching, e.g., to instantiate a
        FigureCanvasPS from a FigureCanvasGTK.  Note, deep copying is
        not done, so any changes to one of the instances (e.g., setting
        figure size or line props), will be reflected in the other
        

## FigureCanvasBase.mpl_connect {doc}

        Bind function *func* to event *s*.

        Parameters
        ----------
        s : str
            One of the following events ids:

            - 'button_press_event'
            - 'button_release_event'
            - 'draw_event'
            - 'key_press_event'
            - 'key_release_event'
            - 'motion_notify_event'
            - 'pick_event'
            - 'resize_event'
            - 'scroll_event'
            - 'figure_enter_event',
            - 'figure_leave_event',
            - 'axes_enter_event',
            - 'axes_leave_event'
            - 'close_event'.

        func : callable
            The callback function to be executed, which must have the
            signature::

                def func(event: Event) -> Any

            For the location events (button and key press/release), if the
            mouse is over the Axes, the ``inaxes`` attribute of the event will
            be set to the `~matplotlib.axes.Axes` the event occurs is over, and
            additionally, the variables ``xdata`` and ``ydata`` attributes will
            be set to the mouse location in data coordinates.  See `.KeyEvent`
            and `.MouseEvent` for more info.

            .. note::

                If func is a method, this only stores a weak reference to the
                method. Thus, the figure does not influence the lifetime of
                the associated object. Usually, you want to make sure that the
                object is kept alive throughout the lifetime of the figure by
                holding a reference to it.

        Returns
        -------
        cid
            A connection id that can be used with
            `.FigureCanvasBase.mpl_disconnect`.

        Examples
        --------
        ::

            def on_press(event):
                print('you pressed', event.button, event.xdata, event.ydata)

            cid = canvas.mpl_connect('button_press_event', on_press)
        

## FigureCanvasBase.mpl_disconnect {doc}

        Disconnect the callback with id *cid*.

        Examples
        --------
        ::

            cid = canvas.mpl_connect('button_press_event', on_press)
            # ... later
            canvas.mpl_disconnect(cid)
        

## FigureCanvasBase._timer_cls {lead}
Internal subclasses can override _timer_cls instead of new_timer, though
this is not a public API for third-party subclasses.

## FigureCanvasBase.flush_events {doc}

        Flush the GUI events for the figure.

        Interactive backends need to reimplement this method.
        

## FigureCanvasBase.start_event_loop {doc}

        Start a blocking event loop.

        Such an event loop is used by interactive functions, such as
        `~.Figure.ginput` and `~.Figure.waitforbuttonpress`, to wait for
        events.

        The event loop blocks until a callback function triggers
        `stop_event_loop`, or *timeout* is reached.

        If *timeout* is 0 or negative, never timeout.

        Only interactive backends need to reimplement this method and it relies
        on `flush_events` being properly implemented.

        Interactive backends should implement this in a more native way.
        

## FigureCanvasBase.stop_event_loop {doc}

        Stop the current blocking event loop.

        Interactive backends need to reimplement this to match
        `start_event_loop`
        

## key_press_handler {doc}

    Implement the default Matplotlib key bindings for the canvas and toolbar
    described at :ref:`key-event-handling`.

    Parameters
    ----------
    event : `KeyEvent`
        A key press/release event.
    canvas : `FigureCanvasBase`, default: ``event.canvas``
        The backend-specific canvas instance.  This parameter is kept for
        back-compatibility, but, if set, should always be equal to
        ``event.canvas``.
    toolbar : `NavigationToolbar2`, default: ``event.canvas.toolbar``
        The navigation cursor toolbar.  This parameter is kept for
        back-compatibility, but, if set, should always be equal to
        ``event.canvas.toolbar``.
    

## key_press_handler#param:event {post}
these bindings happen whether you are over an Axes or not

## key_press_handler#assign:fullscreen_keys {lead}
Load key-mappings from rcParams.

## key_press_handler#if:event.key in fullscreen_keys {lead}
toggle fullscreen mode ('f', 'ctrl + f')

## key_press_handler#if:event.key in quit_keys {lead}
quit the figure (default key 'ctrl+w')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys {lead}
home or reset mnemonic  (default key 'h', 'home' and 'r')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys/elif:event.key in back_keys {lead}
forward / backward keys to enable left handed quick navigation
(default key for backward: 'left', 'backspace' and 'c')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys/elif:event.key in forward_keys {lead}
(default key for forward: 'right' and 'v')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys/elif:event.key in pan_keys {lead}
pan mnemonic (default key 'p')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys/elif:event.key in zoom_keys {lead}
zoom mnemonic (default key 'o')

## key_press_handler#if:toolbar is not None/if:event.key in home_keys/elif:event.key in save_keys {lead}
saving current figure (default key 's')

## key_press_handler._get_uniform_gridstate {lead}
these bindings require the mouse to be over an Axes to trigger

## key_press_handler._get_uniform_gridstate#if:all(tick.gridline.get_visible() for tick in ticks) {lead}
Return True/False if all grid lines are on or off, None if they are
not all in the same state.

## key_press_handler#if:event.key in grid_keys and None not in [_get_uniform_gridstate(ax.xaxis.minorTicks), _get_uniform_gridstate(ax.yaxis.minorTicks)] {lead}
toggle major grids in current Axes (default key 'g')
Both here and below (for 'G'), we do nothing if *any* grid (major or
minor, x or y) is not in a uniform state, to avoid messing up user
customization.

## key_press_handler#assign:ax {post}
Exclude minor grids not in a uniform state.

## key_press_handler#if:event.key in grid_keys and None not in [_get_uniform_gridstate(ax.xaxis.minorTicks), _get_uniform_gridstate(ax.yaxis.minorTicks)]/try/except:ValueError/pass {lead}
Exclude major grids not in a uniform state.

## key_press_handler#if:event.key in grid_keys and None not in [_get_uniform_gridstate(ax.xaxis.minorTicks), _get_uniform_gridstate(ax.yaxis.minorTicks)]/try/else/call:ax.grid~1 {lead}
If turning major grids off, also turn minor grids off.

## key_press_handler#if:event.key in grid_minor_keys and None not in [_get_uniform_gridstate(ax.xaxis.majorTicks), _get_uniform_gridstate(ax.yaxis.majorTicks)] {lead}
toggle major and minor grids in current Axes (default key 'G')

## key_press_handler#if:event.key in grid_keys and None not in [_get_uniform_gridstate(ax.xaxis.minorTicks), _get_uniform_gridstate(ax.yaxis.minorTicks)]/try/else/call:canvas.draw_idle {post}
Exclude major grids not in a uniform state.

## key_press_handler#if:event.key in grid_minor_keys and None not in [_get_uniform_gridstate(ax.xaxis.majorTicks), _get_uniform_gridstate(ax.yaxis.majorTicks)]/try/except:ValueError/pass {lead}
Exclude minor grids not in a uniform state.

## key_press_handler#if:event.key in grid_minor_keys and None not in [_get_uniform_gridstate(ax.xaxis.majorTicks), _get_uniform_gridstate(ax.yaxis.majorTicks)]/elif:event.key in toggle_yscale_keys {lead}
toggle scaling of y-axes between 'log and 'linear' (default key 'l')

## key_press_handler#if:event.key in grid_minor_keys and None not in [_get_uniform_gridstate(ax.xaxis.majorTicks), _get_uniform_gridstate(ax.yaxis.majorTicks)]/elif:event.key in toggle_xscale_keys {lead}
toggle scaling of x-axes between 'log and 'linear' (default key 'k')

## button_press_handler {doc}

    The default Matplotlib button actions for extra mouse buttons.

    Parameters are as for `key_press_handler`, except that *event* is a
    `MouseEvent`.
    

## NonGuiException {doc}
Raised when trying show a figure in a non-GUI backend.

## FigureManagerBase {doc}

    A backend-independent abstraction of a figure container and controller.

    The figure manager is used by pyplot to interact with the window in a
    backend-independent way. It's an adapter for the real (GUI) framework that
    represents the visual figure on screen.

    GUI backends define from this class to translate common operations such
    as *show* or *resize* to the GUI-specific code. Non-GUI backends do not
    support these operations an can just use the base class.

    This following basic operations are accessible:

    **Window operations**

    - `~.FigureManagerBase.show`
    - `~.FigureManagerBase.destroy`
    - `~.FigureManagerBase.full_screen_toggle`
    - `~.FigureManagerBase.resize`
    - `~.FigureManagerBase.get_window_title`
    - `~.FigureManagerBase.set_window_title`

    **Key and mouse button press handling**

    The figure manager sets up default key and mouse button press handling by
    hooking up the `.key_press_handler` to the matplotlib event system. This
    ensures the same shortcuts and mouse actions across backends.

    **Other operations**

    Subclasses will have additional attributes and functions to access
    additional functionality. This is of course backend-specific. For example,
    most GUI backends have ``window`` and ``toolbar`` attributes that give
    access to the native GUI widgets of the respective framework.

    Attributes
    ----------
    canvas : `FigureCanvasBase`
        The backend-specific canvas instance.

    num : int or str
        The figure number.

    key_press_handler_id : int
        The default key handler cid, when using the toolmanager.
        To disable the default key press handling use::

            figure.canvas.mpl_disconnect(
                figure.canvas.manager.key_press_handler_id)

    button_press_handler_id : int
        The default mouse button handler cid, when using the toolmanager.
        To disable the default button press handling use::

            figure.canvas.mpl_disconnect(
                figure.canvas.manager.button_press_handler_id)
    

## FigureManagerBase.__init__#assign:canvas.manager {trail}
store a pointer to parent

## FigureManagerBase.__init__.notify_axes_change#if:self.toolmanager is None and self.toolbar is not None {lead}
Called whenever the current Axes is changed.

## FigureManagerBase.create_with_canvas {doc}

        Create a manager for a given *figure* using a specific *canvas_class*.

        Backends should override this method if they have specific needs for
        setting up the canvas or the manager.
        

## FigureManagerBase.start_main_loop {doc}

        Start the main event loop.

        This method is called by `.FigureManagerBase.pyplot_show`, which is the
        implementation of `.pyplot.show`.  To customize the behavior of
        `.pyplot.show`, interactive backends should usually override
        `~.FigureManagerBase.start_main_loop`; if more customized logic is
        necessary, `~.FigureManagerBase.pyplot_show` can also be overridden.
        

## FigureManagerBase.pyplot_show {doc}

        Show all figures.  This method is the implementation of `.pyplot.show`.

        To customize the behavior of `.pyplot.show`, interactive backends
        should usually override `~.FigureManagerBase.start_main_loop`; if more
        customized logic is necessary, `~.FigureManagerBase.pyplot_show` can
        also be overridden.

        Parameters
        ----------
        block : bool, optional
            Whether to block by calling ``start_main_loop``.  The default,
            None, means to block if we are neither in IPython's ``%pylab`` mode
            nor in ``interactive`` mode.
        

## FigureManagerBase.pyplot_show#for:manager in managers/try/call:manager.show {trail}
Emits a warning for non-interactive backend.

## FigureManagerBase.pyplot_show#if:block is None/assign:ipython_pylab {lead}
Hack: Are we in IPython's %pylab mode?  In pylab mode, IPython
(>= 0.10) tacks a _needmain attribute onto pyplot.show (always
set to False).

## FigureManagerBase.show {doc}

        For GUI backends, show the figure window and redraw.
        For non-GUI backends, raise an exception, unless running headless (i.e.
        on Linux with an unset DISPLAY); this exception is converted to a
        warning in `.Figure.show`.
        

## FigureManagerBase.show#if:sys.platform == "linux" and not os.environ.get("DISPLAY") {lead}
This should be overridden in GUI backends.

## FigureManagerBase.show#if:sys.platform == "linux" and not os.environ.get("DISPLAY")/return {lead}
We cannot check _get_running_interactive_framework() ==
"headless" because that would also suppress the warning when
$DISPLAY exists but is invalid, which is more likely an error and
thus warrants a warning.

## FigureManagerBase.resize {doc}
For GUI backends, resize the window (in physical pixels).

## FigureManagerBase.get_window_title {doc}

        Return the title text of the window containing the figure, or None
        if there is no window (e.g., a PS backend).
        

## FigureManagerBase.set_window_title {doc}

        Set the title text of the window containing the figure.

        This has no effect for non-GUI (e.g., PS) backends.
        

## NavigationToolbar2 {doc}

    Base class for the navigation cursor, version 2.

    Backends must implement a canvas that handles connections for
    'button_press_event' and 'button_release_event'.  See
    :meth:`FigureCanvasBase.mpl_connect` for more information.

    They must also define

      :meth:`save_figure`
         save the current figure

      :meth:`draw_rubberband` (optional)
         draw the zoom to rect "rubberband" rectangle

      :meth:`set_message` (optional)
         display message

      :meth:`set_history_buttons` (optional)
         you can change the history back / forward buttons to
         indicate disabled / enabled state.

    and override ``__init__`` to set up the toolbar -- without forgetting to
    call the base-class init.  Typically, ``__init__`` needs to set up toolbar
    buttons connected to the `home`, `back`, `forward`, `pan`, `zoom`, and
    `save_figure` methods and using standard icons in the "images" subdirectory
    of the data path.

    That's it, we'll do the rest!
    

## NavigationToolbar2.toolitems {lead}
list of toolitems to add to the toolbar, format is:
(
  text, # the text of the button (often not visible to users)
  tooltip_text, # the tooltip shown on hover (where possible)
  image_file, # name of the image for the button (without the extension)
  name_of_method, # name of the method in NavigationToolbar2 to call
)

## NavigationToolbar2._last_cursor {lead}
This cursor will be set after the initial draw.

## NavigationToolbar2.mode {trail}
a mode string for the status bar

## NavigationToolbar2.set_message {doc}
Display a message on toolbar or in status bar.

## NavigationToolbar2.draw_rubberband {doc}

        Draw a rectangle rubberband to indicate zoom limits.

        Note that it is not guaranteed that ``x0 <= x1`` and ``y0 <= y1``.
        

## NavigationToolbar2.remove_rubberband {doc}
Remove the rubberband.

## NavigationToolbar2.home {doc}

        Restore the original view.

        For convenience of being directly connected as a GUI callback, which
        often get passed additional parameters, this method accepts arbitrary
        parameters, but does not use them.
        

## NavigationToolbar2.back {doc}

        Move back up the view lim stack.

        For convenience of being directly connected as a GUI callback, which
        often get passed additional parameters, this method accepts arbitrary
        parameters, but does not use them.
        

## NavigationToolbar2.forward {doc}

        Move forward in the view lim stack.

        For convenience of being directly connected as a GUI callback, which
        often get passed additional parameters, this method accepts arbitrary
        parameters, but does not use them.
        

## NavigationToolbar2._update_cursor {doc}

        Update the cursor after a mouse move event or a tool (de)activation.
        

## NavigationToolbar2._wait_cursor_for_draw_cm {doc}

        Set the cursor to a wait cursor when drawing the canvas.

        In order to avoid constantly changing the cursor when the canvas
        changes frequently, do nothing if this context was triggered during the
        last second.  (Optimally we'd prefer only setting the wait cursor if
        the *current* draw takes too long, but the current draw blocks the GUI
        thread).
        

## NavigationToolbar2.pan {doc}

        Toggle the pan/zoom tool.

        Pan with left button, zoom with right.
        

## NavigationToolbar2.press_pan {doc}
Callback for mouse button press in pan/zoom mode.

## NavigationToolbar2.press_pan#if:self._nav_stack() is None/call:self.push_current {trail}
set the home button to this view

## NavigationToolbar2.drag_pan {doc}
Callback for dragging in pan/zoom mode.

## NavigationToolbar2.drag_pan#for:ax in self._pan_info.axes/call:ax.drag_pan {lead}
Using the recorded button at the press is safer than the current
button, as multiple buttons can get pressed during motion.

## NavigationToolbar2.release_pan {doc}
Callback for mouse button release in pan/zoom mode.

## NavigationToolbar2.press_zoom {doc}
Callback for mouse button press in zoom to rect mode.

## NavigationToolbar2.press_zoom#if:self._nav_stack() is None/call:self.push_current {trail}
set the home button to this view

## NavigationToolbar2.press_zoom#if:hasattr(axes[0], "_colorbar") {lead}
A colorbar is one-dimensional, so we extend the zoom rectangle out
to the edge of the Axes bbox in the other dimension. To do that we
store the orientation of the colorbar for later.

## NavigationToolbar2.drag_zoom {doc}
Callback for dragging in zoom mode.

## NavigationToolbar2.drag_zoom#if:self._zoom_info.cbar == "horizontal" {lead}
Force the key on colorbars to extend the short-axis bbox

## NavigationToolbar2.release_zoom {doc}
Callback for mouse button release in zoom to rect mode.

## NavigationToolbar2.release_zoom#call:self.canvas.mpl_disconnect {lead}
We don't check the event button here, so that zooms can be cancelled
by (pressing and) releasing another mouse button.

## NavigationToolbar2.release_zoom#if:self._zoom_info.cbar == "horizontal" {lead}
Force the key on colorbars to ignore the zoom-cancel on the
short-axis side

## NavigationToolbar2.release_zoom#if:(abs(event.x - start_x) < 5 and key != "y") or (abs(event.y - start_y) < 5 and key != "x") {lead}
Ignore single clicks: 5 pixels is a threshold that allows the user to
"cancel" a zoom action by zooming by less than 5 pixels.

## NavigationToolbar2.release_zoom#for:i, ax in enumerate(self._zoom_info.axes)/assign:twinx {lead}
Detect whether this Axes is twinned with an earlier Axes in the
list of zoomed Axes, to avoid double zooming.

## NavigationToolbar2.push_current {doc}
Push the current view limits and position onto the stack.

## NavigationToolbar2.push_current#call:self._nav_stack.push/arg:WeakKeyDictionary( {ax: (ax._get_view(), (ax.get_position(True).frozen(), ax.get_position().frozen())) for ax in self.canvas.figure.axes})/arg:{ax: (ax._get_view(), (ax.get_position(True).frozen(), ax.get_position().frozen())) for ax in self.canvas.figure.axes} {lead}
Store both the original and modified positions.

## NavigationToolbar2._update_view {doc}

        Update the viewlim and position from the view and position stack for
        each Axes.
        

## NavigationToolbar2._update_view#assign:items {lead}
Retrieve all items at once to avoid any risk of GC deleting an Axes
while in the middle of the loop below.

## NavigationToolbar2._update_view#for:ax, (view, (pos_orig, pos_active)) in items/call:ax._set_position~1 {lead}
Restore both the original and modified positions

## NavigationToolbar2.configure_subplots#import:matplotlib.figure {lead}
This import needs to happen here due to circular imports.

## NavigationToolbar2.configure_subplots#with:mpl.rc_context({"toolbar": "none"}) {trail}
No navbar for the toolfig.

## NavigationToolbar2.save_figure {doc}
Save the current figure.

## NavigationToolbar2.update {doc}
Reset the Axes stack.

## NavigationToolbar2.set_history_buttons {doc}
Enable or disable the back/forward button.

## ToolContainerBase {doc}

    Base class for all tool containers, e.g. toolbars.

    Attributes
    ----------
    toolmanager : `.ToolManager`
        The tools with which this `ToolContainer` wants to communicate.
    

## ToolContainerBase._tool_toggled_cbk {doc}

        Capture the 'tool_trigger_[name]'

        This only gets used for toggled tools.
        

## ToolContainerBase.add_tool {doc}

        Add a tool to this container.

        Parameters
        ----------
        tool : tool_like
            The tool to add, see `.ToolManager.get_tool`.
        group : str
            The name of the group to add this tool to.
        position : int, default: -1
            The position within the group to place this tool.
        

## ToolContainerBase.add_tool#if:toggle/if:tool.toggled {lead}
If initially toggled

## ToolContainerBase._get_image_filename {doc}
Find the image based on its name.

## ToolContainerBase.trigger_tool {doc}

        Trigger the tool.

        Parameters
        ----------
        name : str
            Name (id) of the tool triggered from within the container.
        

## ToolContainerBase.add_toolitem {doc}

        Add a toolitem to the container.

        This method must be implemented per backend.

        The callback associated with the button click event,
        must be *exactly* ``self.trigger_tool(name)``.

        Parameters
        ----------
        name : str
            Name of the tool to add, this gets used as the tool's ID and as the
            default label of the buttons.
        group : str
            Name of the group that this tool belongs to.
        position : int
            Position of the tool within its group, if -1 it goes at the end.
        image : str
            Filename of the image for the button or `None`.
        description : str
            Description of the tool, used for the tooltips.
        toggle : bool
            * `True` : The button is a toggle (change the pressed/unpressed
              state between consecutive clicks).
            * `False` : The button is a normal button (returns to unpressed
              state after release).
        

## ToolContainerBase.toggle_toolitem {doc}

        Toggle the toolitem without firing event.

        Parameters
        ----------
        name : str
            Id of the tool to toggle.
        toggled : bool
            Whether to set this tool as toggled or not.
        

## ToolContainerBase.remove_toolitem {doc}

        Remove a toolitem from the `ToolContainer`.

        This method must get implemented per backend.

        Called when `.ToolManager` emits a `tool_removed_event`.

        Parameters
        ----------
        name : str
            Name of the tool to remove.
        

## ToolContainerBase.set_message {doc}

        Display a message on the toolbar.

        Parameters
        ----------
        s : str
            Message text.
        

## _Backend.backend_version {lead~1}
A backend can be defined by using the following pattern:

@_Backend.export
class FooBackend(_Backend):
    # override the attributes and methods documented below.

## _Backend.backend_version {lead~2}
`backend_version` may be overridden by the subclass.

## _Backend.FigureCanvas {lead}
The `FigureCanvas` class must be defined.

## _Backend.FigureManager {lead}
For interactive backends, the `FigureManager` class must be overridden.

## _Backend.mainloop {lead}
For interactive backends, `mainloop` should be a function taking no
argument and starting the backend main loop.  It should be left as None
for non-interactive backends.

## _Backend.new_figure_manager#decorator:classmethod {lead}
The following methods will be automatically defined and exported, but
can be overridden.

## _Backend.new_figure_manager {doc}
Create a new figure manager instance.

## _Backend.new_figure_manager#import:matplotlib.figure {lead}
This import needs to happen here due to circular imports.

## _Backend.new_figure_manager_given_figure {doc}
Create a new figure manager instance for the given figure.

## _Backend.draw_if_interactive#assign:backend_is_interactive {lead}
Interactive backends reimplement start_main_loop or pyplot_show.

## _Backend.show {doc}

        Show all figures.

        `show` blocks by calling `mainloop` if *block* is ``True``, or if it
        is ``None`` and we are neither in IPython's ``%pylab`` mode, nor in
        `interactive` mode.
        

## _Backend.show#for:manager in managers/try/call:manager.show {trail}
Emits a warning for non-interactive backend.

## _Backend.show#if:block is None/assign:ipython_pylab {lead}
Hack: Are we in IPython's %pylab mode?  In pylab mode, IPython
(>= 0.10) tacks a _needmain attribute onto pyplot.show (always
set to False).

## _Backend.export#decorator:staticmethod {lead}
This method is the one actually exporting the required methods.

## _Backend.export.Show {lead}
For back-compatibility, generate a shim `Show` class.

## ShowBase {doc}

    Simple base class to generate a ``show()`` function in backends.

    Subclass must override ``mainloop()`` method.
    
