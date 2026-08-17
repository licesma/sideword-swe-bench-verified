---
style: numpy
---

## <module> {doc}

The figure module provides the top-level
:class:`~matplotlib.artist.Artist`, the :class:`Figure`, which
contains all the plot elements.  The following classes are defined

:class:`SubplotParams`
    control the default spacing of the subplots

:class:`Figure`
    Top level container for all plot elements.



## AxesStack {doc}

    Specialization of the `.Stack` to handle all tracking of
    `~matplotlib.axes.Axes` in a `.Figure`.
    This stack stores ``key, (ind, axes)`` pairs, where:

        * **key** should be a hash of the args and kwargs
          used in generating the Axes.
        * **ind** is a serial number for tracking the order
          in which axes were added.

    The AxesStack is a callable, where ``ax_stack()`` returns
    the current axes. Alternatively the :meth:`current_key_axes` will
    return the current key and associated axes.

    

## AxesStack.as_list {doc}

        Return a list of the Axes instances that have been added to the figure.
        

## AxesStack.get {doc}

        Return the Axes instance that was added with *key*.
        If it is not present, return *None*.
        

## AxesStack.remove {doc}
Remove the axes from the stack.

## AxesStack.bubble {doc}

        Move the given axes, which must already exist in the
        stack, to the top.
        

## AxesStack.add {doc}

        Add Axes *a*, with key *key*, to the stack, and return the stack.

        If *key* is unhashable, replace it by a unique, arbitrary object.

        If *a* is already on the stack, don't add it again, but
        return *None*.
        

## AxesStack.add#if:not isinstance(a, Axes) {lead}
All the error checking may be unnecessary; but this method
is called so seldom that the overhead is negligible.

## AxesStack.add#if:a_existing is not None/call:cbook._warn_external {post}
I don't think the above should ever happen.

## AxesStack.current_key_axes {doc}

        Return a tuple of ``(key, axes)`` for the active axes.

        If no axes exists on the stack, then returns ``(None, None)``.
        

## SubplotParams {doc}

    A class to hold the parameters for a subplot.
    

## SubplotParams.__init__ {doc}

        All dimensions are fractions of the figure width or height.
        Defaults are given by :rc:`figure.subplot.[name]`.

        Parameters
        ----------
        left : float
            The left side of the subplots of the figure.

        right : float
            The right side of the subplots of the figure.

        bottom : float
            The bottom of the subplots of the figure.

        top : float
            The top of the subplots of the figure.

        wspace : float
            The amount of width reserved for space between subplots,
            expressed as a fraction of the average axis width.

        hspace : float
            The amount of height reserved for space between subplots,
            expressed as a fraction of the average axis height.
        

## SubplotParams.update {doc}

        Update the dimensions of the passed parameters. *None* means unchanged.
        

## Figure {doc}

    The top level container for all the plot elements.

    The Figure instance supports callbacks through a *callbacks* attribute
    which is a `.CallbackRegistry` instance.  The events you can connect to
    are 'dpi_changed', and the callback will be called with ``func(fig)`` where
    fig is the `Figure` instance.

    Attributes
    ----------
    patch
        The `.Rectangle` instance representing the figure background patch.

    suppressComposite
        For multiple figure images, the figure will make composite images
        depending on the renderer option_image_nocomposite function.  If
        *suppressComposite* is a boolean, this will override the renderer.
    

## Figure.__init__#param:subplotpars {trail}
default to rc

## Figure.__init__#param:tight_layout {trail}
default to rc figure.autolayout

## Figure.__init__#param:constrained_layout {trail}
default to rc

## Figure.__init__#param:constrained_layout {post}
figure.constrained_layout.use

## Figure.__init__ {doc}

        Parameters
        ----------
        figsize : 2-tuple of floats, default: :rc:`figure.figsize`
            Figure dimension ``(width, height)`` in inches.

        dpi : float, default: :rc:`figure.dpi`
            Dots per inch.

        facecolor : default: :rc:`figure.facecolor`
            The figure patch facecolor.

        edgecolor : default: :rc:`figure.edgecolor`
            The figure patch edge color.

        linewidth : float
            The linewidth of the frame (i.e. the edge linewidth of the figure
            patch).

        frameon : bool, default: :rc:`figure.frameon`
            If ``False``, suppress drawing the figure background patch.

        subplotpars : :class:`SubplotParams`
            Subplot parameters. If not given, the default subplot
            parameters :rc:`figure.subplot.*` are used.

        tight_layout : bool or dict, default: :rc:`figure.autolayout`
            If ``False`` use *subplotpars*. If ``True`` adjust subplot
            parameters using `.tight_layout` with default padding.
            When providing a dict containing the keys ``pad``, ``w_pad``,
            ``h_pad``, and ``rect``, the default `.tight_layout` paddings
            will be overridden.

        constrained_layout : bool
            If ``True`` use constrained layout to adjust positioning of plot
            elements.  Like ``tight_layout``, but designed to be more
            flexible.  See
            :doc:`/tutorials/intermediate/constrainedlayout_guide`
            for examples.  (Note: does not work with :meth:`.subplot` or
            :meth:`.subplot2grid`.)
            Defaults to :rc:`figure.constrained_layout.use`.
        

## Figure.__init__#del:self._axes {lead}
remove the non-figure artist _axes property
as it makes no sense for a figure to be _in_ an axes
this is used by the property methods in the artist base class
which are over-ridden in this class

## Figure._dpi {lead}
do not use property as it will trigger

## Figure.__init__#call:FigureCanvasBase/arg:self {trail}
Set self.canvas.

## Figure._layoutbox {lead}
constrained_layout:

## Figure.__init__#call:self.set_constrained_layout {lead}
set in set_constrained_layout_pads()

## Figure._axstack {trail}
track all figure axes and current axes

## Figure._align_xlabel_grp {lead}
groupers to keep track of x and y labels we want to align.
see self.align_xlabels and self.align_ylabels and
axis._get_tick_boxes_siblings

## Figure._gridspecs {lead}
list of child gridspecs for this figure

## Figure._repr_html_ {lead}
TODO: I'd like to dynamically add the _repr_html_ method
to the figure in the right context, but then IPython doesn't
use it, for some reason.

## Figure._repr_html_#if:'WebAgg' in type(self.canvas).__name__ {lead}
We can't use "isinstance" here, because then we'd end up importing
webagg unconditionally.

## Figure.show {doc}

        If using a GUI backend with pyplot, display the figure window.

        If the figure was not created using
        :func:`~matplotlib.pyplot.figure`, it will lack a
        :class:`~matplotlib.backend_bases.FigureManagerBase`, and
        will raise an AttributeError.

        .. warning::
            This does not manage an GUI event loop. Consequently, the figure
            may only be shown briefly or not shown at all if you or your
            environment are not managing an event loop.

            Proper use cases for `.Figure.show` include running this from a
            GUI application or an IPython shell.

            If you're running a pure python shell or executing a non-GUI
            python script, you should use `matplotlib.pyplot.show` instead,
            which takes care of managing the event loop for you.

        Parameters
        ----------
        warn : bool
            If ``True`` and we are not running headless (i.e. on Linux with an
            unset DISPLAY), issue warning when called on a non-GUI backend.
        

## Figure._set_dpi {doc}

        Parameters
        ----------
        dpi : float

        forward : bool
            Passed on to `~.Figure.set_size_inches`
        

## Figure.get_tight_layout {doc}
Return whether `.tight_layout` is called when drawing.

## Figure.set_tight_layout {doc}

        Set whether and how `.tight_layout` is called when drawing.

        Parameters
        ----------
        tight : bool or dict with keys "pad", "w_pad", "h_pad", "rect" or None
            If a bool, sets whether to call `.tight_layout` upon drawing.
            If ``None``, use the ``figure.autolayout`` rcparam instead.
            If a dict, pass it as kwargs to `.tight_layout`, overriding the
            default paddings.
        

## Figure.get_constrained_layout {doc}

        Return a boolean: True means constrained layout is being used.

        See :doc:`/tutorials/intermediate/constrainedlayout_guide`.
        

## Figure.set_constrained_layout {doc}

        Set whether ``constrained_layout`` is used upon drawing. If None,
        the rcParams['figure.constrained_layout.use'] value will be used.

        When providing a dict containing the keys `w_pad`, `h_pad`
        the default ``constrained_layout`` paddings will be
        overridden.  These pads are in inches and default to 3.0/72.0.
        ``w_pad`` is the width padding and ``h_pad`` is the height padding.

        See :doc:`/tutorials/intermediate/constrainedlayout_guide`.

        Parameters
        ----------
        constrained : bool or dict or None
        

## Figure.set_constrained_layout_pads {doc}

        Set padding for ``constrained_layout``.  Note the kwargs can be passed
        as a dictionary ``fig.set_constrained_layout(**paddict)``.

        See :doc:`/tutorials/intermediate/constrainedlayout_guide`.

        Parameters
        ----------

        w_pad : scalar
            Width padding in inches.  This is the pad around axes
            and is meant to make sure there is enough room for fonts to
            look good.  Defaults to 3 pts = 0.04167 inches

        h_pad : scalar
            Height padding in inches. Defaults to 3 pts.

        wspace : scalar
            Width padding between subplots, expressed as a fraction of the
            subplot width.  The total padding ends up being w_pad + wspace.

        hspace : scalar
            Height padding between subplots, expressed as a fraction of the
            subplot width. The total padding ends up being h_pad + hspace.

        

## Figure.get_constrained_layout_pads {doc}

        Get padding for ``constrained_layout``.

        Returns a list of `w_pad, h_pad` in inches and
        `wspace` and `hspace` as fractions of the subplot.

        See :doc:`/tutorials/intermediate/constrainedlayout_guide`.

        Parameters
        ----------

        relative : boolean
            If `True`, then convert from inches to figure relative.
        

## Figure.autofmt_xdate {doc}

        Date ticklabels often overlap, so it is useful to rotate them
        and right align them.  Also, a common use case is a number of
        subplots with shared xaxes where the x-axis is date data.  The
        ticklabels are often long, and it helps to rotate them on the
        bottom subplot and turn them off on other subplots, as well as
        turn off xlabels.

        Parameters
        ----------
        bottom : scalar
            The bottom of the subplots for :meth:`subplots_adjust`.

        rotation : angle in degrees
            The rotation of the xtick labels.

        ha : string
            The horizontal alignment of the xticklabels.

        which : {None, 'major', 'minor', 'both'}
            Selects which ticklabels to rotate. Default is None which works
            the same as major.
        

## Figure.get_children {doc}
Get a list of artists contained in the figure.

## Figure.contains {doc}

        Test whether the mouse event occurred on the figure.

        Returns
        -------
            bool, {}
        

## Figure.get_window_extent {doc}

        Return the figure bounding box in display space. Arguments are ignored.
        

## Figure.suptitle#if:self._suptitle is not None/else/if:self._layoutbox is not None and not manual_position/for:child in figlb.children {lead}
stack the suptitle on top of all the children.
Some day this should be on top of all the children in the
gridspec only.

## Figure.set_canvas {doc}

        Set the canvas that contains the figure

        Parameters
        ----------
        canvas : FigureCanvas
        

## Figure.figimage {doc}

        Add a non-resampled image to the figure.

        The image is attached to the lower or upper left corner depending on
        *origin*.

        Parameters
        ----------
        X
            The image data. This is an array of one of the following shapes:

            - MxN: luminance (grayscale) values
            - MxNx3: RGB values
            - MxNx4: RGBA values

        xo, yo : int
            The *x*/*y* image offset in pixels.

        alpha : None or float
            The alpha blending value.

        norm : :class:`matplotlib.colors.Normalize`
            A :class:`.Normalize` instance to map the luminance to the
            interval [0, 1].

        cmap : str or :class:`matplotlib.colors.Colormap`
            The colormap to use. Default: :rc:`image.cmap`.

        vmin, vmax : scalar
            If *norm* is not given, these values set the data limits for the
            colormap.

        origin : {'upper', 'lower'}
            Indicates where the [0, 0] index of the array is in the upper left
            or lower left corner of the axes. Defaults to :rc:`image.origin`.

        resize : bool
            If *True*, resize the figure to match the given image size.

        Returns
        -------
        :class:`matplotlib.image.FigureImage`

        Other Parameters
        ----------------
        **kwargs
            Additional kwargs are `.Artist` kwargs passed on to `.FigureImage`.

        Notes
        -----
        figimage complements the axes image
        (:meth:`~matplotlib.axes.Axes.imshow`) which will be resampled
        to fit the current axes.  If you want a resampled image to
        fill the entire figure, you can define an
        :class:`~matplotlib.axes.Axes` with extent [0,0,1,1].


        Examples::

            f = plt.figure()
            nx = int(f.get_figwidth() * f.dpi)
            ny = int(f.get_figheight() * f.dpi)
            data = np.random.random((ny, nx))
            f.figimage(data)
            plt.show()

        

## Figure.set_size_inches {doc}
Set the figure size in inches.

        Call signatures::

             fig.set_size_inches(w, h)  # OR
             fig.set_size_inches((w, h))

        optional kwarg *forward=True* will cause the canvas size to be
        automatically updated; e.g., you can resize the figure window
        from the shell

        ACCEPTS: a (w, h) tuple with w, h in inches

        See Also
        --------
        matplotlib.Figure.get_size_inches
        

## Figure.set_size_inches#if:h is None {lead}
the width and height have been passed in as a tuple to the first
argument, so unpack them

## Figure.get_size_inches {doc}

        Returns the current size of the figure in inches.

        Returns
        -------
        size : ndarray
           The size (width, height) of the figure in inches.

        See Also
        --------
        matplotlib.Figure.set_size_inches
        

## Figure.get_edgecolor {doc}
Get the edge color of the Figure rectangle.

## Figure.get_facecolor {doc}
Get the face color of the Figure rectangle.

## Figure.get_figwidth {doc}
Return the figure width as a float.

## Figure.get_figheight {doc}
Return the figure height as a float.

## Figure.get_dpi {doc}
Return the resolution in dots per inch as a float.

## Figure.get_frameon {doc}

        Return the figure's background patch visibility, i.e.
        whether the figure background will be drawn. Equivalent to
        ``Figure.patch.get_visible()``.
        

## Figure.set_edgecolor {doc}

        Set the edge color of the Figure rectangle.

        Parameters
        ----------
        color : color
        

## Figure.set_facecolor {doc}

        Set the face color of the Figure rectangle.

        Parameters
        ----------
        color : color
        

## Figure.set_dpi {doc}

        Set the resolution of the figure in dots-per-inch.

        Parameters
        ----------
        val : float
        

## Figure.set_figwidth {doc}

        Set the width of the figure in inches.

        Parameters
        ----------
        val : float
        forward : bool
        

## Figure.set_figheight {doc}

        Set the height of the figure in inches.

        Parameters
        ----------
        val : float
        forward : bool
        

## Figure.set_frameon {doc}

        Set the figure's background patch visibility, i.e.
        whether the figure background will be drawn. Equivalent to
        ``Figure.patch.set_visible()``.

        Parameters
        ----------
        b : bool
        

## Figure.delaxes {doc}

        Remove the `~matplotlib.axes.Axes` *ax* from the figure and update the
        current axes.
        

## Figure.add_artist {doc}

        Add any :class:`~matplotlib.artist.Artist` to the figure.

        Usually artists are added to axes objects using
        :meth:`matplotlib.axes.Axes.add_artist`, but use this method in the
        rare cases that adding directly to the figure is necessary.

        Parameters
        ----------
        artist : `~matplotlib.artist.Artist`
            The artist to add to the figure. If the added artist has no
            transform previously set, its transform will be set to
            ``figure.transFigure``.
        clip : bool, optional, default ``False``
            An optional parameter ``clip`` determines whether the added artist
            should be clipped by the figure patch. Default is *False*,
            i.e. no clipping.

        Returns
        -------
        artist : The added `~matplotlib.artist.Artist`
        

## Figure._make_key {doc}
Make a hashable key out of args and kwargs.

## Figure._make_key.fixitems#assign:ret {lead}
items may have arrays and lists in them, so convert them
to tuples for the key

## Figure._make_key.fixitems#for:k, v in items/try {lead}
some objects can define __getitem__ without being
iterable and in those cases the conversion to tuples
will fail. So instead of using the np.iterable(v) function
we simply try and convert to a tuple, and proceed if not.

## Figure._process_projection_requirements {doc}

        Handle the args/kwargs to add_axes/add_subplot/gca, returning::

            (axes_proj_class, proj_class_kwargs, proj_stack_key)

        which can be used for new axes initialization/identification.
        

## Figure._process_projection_requirements#assign:key {lead}
Make the key without projection kwargs, this is used as a unique
lookup for axes instances

## Figure.add_axes {doc}

        Add an axes to the figure.

        Call signatures::

            add_axes(rect, projection=None, polar=False, **kwargs)
            add_axes(ax)

        Parameters
        ----------

        rect : sequence of float
            The dimensions [left, bottom, width, height] of the new axes. All
            quantities are in fractions of figure width and height.

        projection : {None, 'aitoff', 'hammer', 'lambert', 'mollweide', \
'polar', 'rectilinear', str}, optional
            The projection type of the `~.axes.Axes`. *str* is the name of
            a custom projection, see `~matplotlib.projections`. The default
            None results in a 'rectilinear' projection.

        polar : boolean, optional
            If True, equivalent to projection='polar'.

        sharex, sharey : `~.axes.Axes`, optional
            Share the x or y `~matplotlib.axis` with sharex and/or sharey.
            The axis will have the same limits, ticks, and scale as the axis
            of the shared axes.

        label : str
            A label for the returned axes.

        Other Parameters
        ----------------
        **kwargs
            This method also takes the keyword arguments for
            the returned axes class. The keyword arguments for the
            rectilinear axes class `~.axes.Axes` can be found in
            the following table but there might also be other keyword
            arguments if another projection is used, see the actual axes
            class.
            %(Axes)s

        Returns
        -------
        axes : `~.axes.Axes` (or a subclass of `~.axes.Axes`)
            The returned axes class depends on the projection used. It is
            `~.axes.Axes` if rectilinear projection are used and
            `.projections.polar.PolarAxes` if polar projection
            are used.

        Notes
        -----
        If the figure already has an axes with key (*args*,
        *kwargs*) then it will simply make that axes current and
        return it.  This behavior is deprecated. Meanwhile, if you do
        not want this behavior (i.e., you want to force the creation of a
        new axes), you must use a unique set of args and kwargs.  The axes
        *label* attribute has been exposed for this purpose: if you want
        two axes that are otherwise identical to be added to the figure,
        make sure you give them unique labels.

        In rare circumstances, `.add_axes` may be called with a single
        argument, a axes instance already created in the present figure but
        not in the figure's list of axes.

        See Also
        --------
        .Figure.add_subplot
        .pyplot.subplot
        .pyplot.axes
        .Figure.subplots
        .pyplot.subplots

        Examples
        --------
        Some simple examples::

            rect = l, b, w, h
            fig = plt.figure()
            fig.add_axes(rect,label=label1)
            fig.add_axes(rect,label=label2)
            fig.add_axes(rect, frameon=False, facecolor='g')
            fig.add_axes(rect, polar=True)
            ax=fig.add_axes(rect, projection='polar')
            fig.delaxes(ax)
            fig.add_axes(ax)
        

## Figure.add_axes#assign:key {lead}
shortcut the projection "key" modifications later on, if an axes
with the exact args/kwargs exists, return it immediately.

## Figure.add_axes#if:isinstance(args[0], Axes)/else/assign:ax {lead}
check that an axes of this type doesn't already exist, if it
does, set it as active and return it

## Figure.add_axes#if:isinstance(args[0], Axes)/else/assign:a {lead}
create the new axes using the axes class given

## Figure.add_subplot {doc}

        Add an `~.axes.Axes` to the figure as part of a subplot arrangement.

        Call signatures::

           add_subplot(nrows, ncols, index, **kwargs)
           add_subplot(pos, **kwargs)
           add_subplot(ax)
           add_subplot()

        Parameters
        ----------
        *args
            Either a 3-digit integer or three separate integers
            describing the position of the subplot. If the three
            integers are *nrows*, *ncols*, and *index* in order, the
            subplot will take the *index* position on a grid with *nrows*
            rows and *ncols* columns. *index* starts at 1 in the upper left
            corner and increases to the right.

            *pos* is a three digit integer, where the first digit is the
            number of rows, the second the number of columns, and the third
            the index of the subplot. i.e. fig.add_subplot(235) is the same as
            fig.add_subplot(2, 3, 5). Note that all integers must be less than
            10 for this form to work.

            If no positional arguments are passed, defaults to (1, 1, 1).

            In rare circumstances, `.add_subplot` may be called with a single
            argument, a subplot axes instance already created in the
            present figure but not in the figure's list of axes.

        projection : {None, 'aitoff', 'hammer', 'lambert', 'mollweide', \
'polar', 'rectilinear', str}, optional
            The projection type of the subplot (`~.axes.Axes`). *str* is the
            name of a custom projection, see `~matplotlib.projections`. The
            default None results in a 'rectilinear' projection.

        polar : boolean, optional
            If True, equivalent to projection='polar'.

        sharex, sharey : `~.axes.Axes`, optional
            Share the x or y `~matplotlib.axis` with sharex and/or sharey.
            The axis will have the same limits, ticks, and scale as the axis
            of the shared axes.

        label : str
            A label for the returned axes.

        Other Parameters
        ----------------
        **kwargs
            This method also takes the keyword arguments for
            the returned axes base class. The keyword arguments for the
            rectilinear base class `~.axes.Axes` can be found in
            the following table but there might also be other keyword
            arguments if another projection is used.
            %(Axes)s

        Returns
        -------
        axes : `.axes.SubplotBase`, or another subclass of `~.axes.Axes`

            The axes of the subplot. The returned axes base class depends on
            the projection used. It is `~.axes.Axes` if rectilinear projection
            are used and `.projections.polar.PolarAxes` if polar projection
            are used. The returned axes is then a subplot subclass of the
            base class.

        Notes
        -----
        If the figure already has a subplot with key (*args*,
        *kwargs*) then it will simply make that subplot current and
        return it.  This behavior is deprecated. Meanwhile, if you do
        not want this behavior (i.e., you want to force the creation of a
        new subplot), you must use a unique set of args and kwargs.  The axes
        *label* attribute has been exposed for this purpose: if you want
        two subplots that are otherwise identical to be added to the figure,
        make sure you give them unique labels.

        See Also
        --------
        .Figure.add_axes
        .pyplot.subplot
        .pyplot.axes
        .Figure.subplots
        .pyplot.subplots

        Examples
        --------
        ::

            fig = plt.figure()
            fig.add_subplot(221)

            # equivalent but more general
            ax1 = fig.add_subplot(2, 2, 1)

            # add a subplot with no frame
            ax2 = fig.add_subplot(222, frameon=False)

            # add a polar subplot
            fig.add_subplot(223, projection='polar')

            # add a red subplot that share the x-axis with ax1
            fig.add_subplot(224, sharex=ax1, facecolor='red')

            #delete x2 from the figure
            fig.delaxes(ax2)

            #add x2 to the figure again
            fig.add_subplot(ax2)
        

## Figure.add_subplot#if:isinstance(args[0], SubplotBase)/assign:key {lead}
make a key for the subplot (which includes the axes object id
in the hash)

## Figure.add_subplot#if:isinstance(args[0], SubplotBase)/else/assign:ax {lead}
try to find the axes with this key in the stack

## Figure.add_subplot#if:isinstance(args[0], SubplotBase)/else/if:ax is not None/if:isinstance(ax, projection_class)/call:self.sca {lead}
the axes already existed, so set it as active & return

## Figure.add_subplot#if:isinstance(args[0], SubplotBase)/else/if:ax is not None/if:isinstance(ax, projection_class)/else/call:self._axstack.remove {lead}
Undocumented convenience behavior:
subplot(111); subplot(111, projection='polar')
will replace the first with the second.
Without this, add_subplot would be simpler and
more similar to add_axes.

## Figure._add_axes_internal {doc}
Private helper for `add_axes` and `add_subplot`.

## Figure.subplots {doc}

        Add a set of subplots to this figure.

        This utility wrapper makes it convenient to create common layouts of
        subplots in a single call.

        Parameters
        ----------
        nrows, ncols : int, optional, default: 1
            Number of rows/columns of the subplot grid.

        sharex, sharey : bool or {'none', 'all', 'row', 'col'}, default: False
            Controls sharing of properties among x (`sharex`) or y (`sharey`)
            axes:

                - True or 'all': x- or y-axis will be shared among all
                  subplots.
                - False or 'none': each subplot x- or y-axis will be
                  independent.
                - 'row': each subplot row will share an x- or y-axis.
                - 'col': each subplot column will share an x- or y-axis.

            When subplots have a shared x-axis along a column, only the x tick
            labels of the bottom subplot are created. Similarly, when subplots
            have a shared y-axis along a row, only the y tick labels of the
            first column subplot are created. To later turn other subplots'
            ticklabels on, use `~matplotlib.axes.Axes.tick_params`.

        squeeze : bool, optional, default: True
            - If True, extra dimensions are squeezed out from the returned
              array of Axes:

                - if only one subplot is constructed (nrows=ncols=1), the
                  resulting single Axes object is returned as a scalar.
                - for Nx1 or 1xM subplots, the returned object is a 1D numpy
                  object array of Axes objects.
                - for NxM, subplots with N>1 and M>1 are returned
                  as a 2D array.

            - If False, no squeezing at all is done: the returned Axes object
              is always a 2D array containing Axes instances, even if it ends
              up being 1x1.

        subplot_kw : dict, optional
            Dict with keywords passed to the
            :meth:`~matplotlib.figure.Figure.add_subplot` call used to create
            each subplot.

        gridspec_kw : dict, optional
            Dict with keywords passed to the
            `~matplotlib.gridspec.GridSpec` constructor used to create
            the grid the subplots are placed on.

        Returns
        -------
        ax : `~.axes.Axes` object or array of Axes objects.
            *ax* can be either a single `~matplotlib.axes.Axes` object or
            an array of Axes objects if more than one subplot was created. The
            dimensions of the resulting array can be controlled with the
            squeeze keyword, see above.

        Examples
        --------
        ::

            # First create some toy data:
            x = np.linspace(0, 2*np.pi, 400)
            y = np.sin(x**2)

            # Create a figure
            plt.figure()

            # Creates a subplot
            ax = fig.subplots()
            ax.plot(x, y)
            ax.set_title('Simple plot')

            # Creates two subplots and unpacks the output array immediately
            ax1, ax2 = fig.subplots(1, 2, sharey=True)
            ax1.plot(x, y)
            ax1.set_title('Sharing Y axis')
            ax2.scatter(x, y)

            # Creates four polar axes, and accesses them through the
            # returned array
            axes = fig.subplots(2, 2, subplot_kw=dict(polar=True))
            axes[0, 0].plot(x, y)
            axes[1, 1].scatter(x, y)

            # Share a X axis with each column of subplots
            fig.subplots(2, 2, sharex='col')

            # Share a Y axis with each row of subplots
            fig.subplots(2, 2, sharey='row')

            # Share both X and Y axes with all subplots
            fig.subplots(2, 2, sharex='all', sharey='all')

            # Note that this is the same as
            fig.subplots(2, 2, sharex=True, sharey=True)

            See Also
            --------
            .pyplot.subplots
            .Figure.add_subplot
            .pyplot.subplot
            

## Figure.subplots#if:isinstance(sharex, Integral) {lead}
This check was added because it is very easy to type
`subplots(1, 2, 1)` when `subplot(1, 2, 1)` was intended.
In most cases, no error will ever occur, but mysterious behavior
will result because what was intended to be the subplot index is
instead treated as a bool for sharex.

## Figure.subplots#assign:subplot_kw {lead}
don't mutate kwargs passed by user...

## Figure.subplots#if:self.get_constrained_layout()/else/assign:gs {lead}
this should turn constrained_layout off if we don't want it

## Figure.subplots#assign:axarr {lead}
Create array to hold all axes.

## Figure.subplots#if:sharex in ["col", "all"] {lead}
turn off redundant tick labeling

## Figure.subplots#if:sharex in ["col", "all"]/for:ax in axarr[:-1, :].flat {lead}
turn off all but the bottom row

## Figure.subplots#if:sharey in ["row", "all"]/for:ax in axarr[:, 1:].flat {lead}
turn off all but the first column

## Figure.subplots#if:squeeze/return {lead}
Discarding unneeded dimensions that equal 1.  If we only have one
subplot, just return it instead of a 1-element array.

## Figure.subplots#if:squeeze/else/return {lead}
Returned axis array will be always 2-d, even if nrows=ncols=1.

## Figure.clf {doc}

        Clear the figure.

        Set *keep_observers* to True if, for example,
        a gui widget is tracking the axes in the figure.
        

## Figure.clf#for:ax in tuple(self.axes) {trail}
Iterate over the copy.

## Figure.clf#for:ax in tuple(self.axes)/call:self.delaxes/arg:ax {trail}
removes ax from self._axstack

## Figure.clear {doc}

        Clear the figure -- synonym for :meth:`clf`.
        

## Figure.draw {doc}

        Render the figure using :class:`matplotlib.backend_bases.RendererBase`
        instance *renderer*.
        

## Figure.draw#if:not self.get_visible() {lead}
draw the figure bounding box, perhaps none for white figure

## Figure.draw#try/if:self.get_tight_layout() and self.axes/try/except:ValueError/pass {post}
ValueError can occur when resizing a window.

## Figure.draw_artist {doc}

        Draw :class:`matplotlib.artist.Artist` instance *a* only.
        This is available only after the figure is drawn.
        

## Figure.get_axes {doc}

        Return a list of axes in the Figure. You can access and modify the
        axes in the Figure through this list.

        Do not modify the list itself. Instead, use `~Figure.add_axes`,
        `~.Figure.subplot` or `~.Figure.delaxes` to add or remove an axes.

        Note: This is equivalent to the property `~.Figure.axes`.
        

## Figure.legend#decorator:docstring.dedent_interpd {lead}
Note: in the docstring below, the newlines in the examples after the
calls to legend() allow replacing it with figlegend() to generate the
docstring of pyplot.figlegend.

## Figure.legend {doc}

        Place a legend on the figure.

        To make a legend from existing artists on every axes::

          legend()

        To make a legend for a list of lines and labels::

          legend(
              (line1, line2, line3),
              ('label1', 'label2', 'label3'),
              loc='upper right')

        These can also be specified by keyword::

          legend(
              handles=(line1, line2, line3),
              labels=('label1', 'label2', 'label3'),
              loc='upper right')

        Parameters
        ----------

        handles : sequence of `.Artist`, optional
            A list of Artists (lines, patches) to be added to the legend.
            Use this together with *labels*, if you need full control on what
            is shown in the legend and the automatic mechanism described above
            is not sufficient.

            The length of handles and labels should be the same in this
            case. If they are not, they are truncated to the smaller length.

        labels : sequence of strings, optional
            A list of labels to show next to the artists.
            Use this together with *handles*, if you need full control on what
            is shown in the legend and the automatic mechanism described above
            is not sufficient.

        Other Parameters
        ----------------

        %(_legend_kw_doc)s

        Returns
        -------
        :class:`matplotlib.legend.Legend` instance

        Notes
        -----
        Not all kinds of artist are supported by the legend command. See
        :doc:`/tutorials/intermediate/legend_guide` for details.
        

## Figure.legend#if:len(extra_args) {lead}
check for third arg

## Figure.legend#if:len(extra_args)/pass {lead}
cbook.warn_deprecated(
    "2.1",
    message="Figure.legend will accept no more than two "
    "positional arguments in the future.  Use "
    "'fig.legend(handles, labels, loc=location)' "
    "instead.")
kwargs['loc'] = extra_args[0]
extra_args = extra_args[1:]

## Figure.text {doc}

        Add text to figure.

        Parameters
        ----------
        x, y : float
            The position to place the text. By default, this is in figure
            coordinates, floats in [0, 1]. The coordinate system can be changed
            using the *transform* keyword.

        s : str
            The text string.

        fontdict : dictionary, optional, default: None
            A dictionary to override the default text properties. If fontdict
            is None, the defaults are determined by your rc parameters. A
            property in *kwargs* override the same property in fontdict.

        withdash : boolean, optional, default: False
            Creates a `~matplotlib.text.TextWithDash` instance instead of a
            `~matplotlib.text.Text` instance.

        Other Parameters
        ----------------
        **kwargs : `~matplotlib.text.Text` properties
            Other miscellaneous text parameters.
            %(Text)s

        Returns
        -------
        text : `~.text.Text`

        See Also
        --------
        .Axes.text
        .pyplot.text
        

## Figure.gca {doc}

        Get the current axes, creating one if necessary.

        The following kwargs are supported for ensuring the returned axes
        adheres to the given projection etc., and for axes creation if
        the active axes does not exist:

        %(Axes)s

        

## Figure.gca#if:cax is not None {lead}
if there exists an axes on the stack see if it matches
the desired axes configuration

## Figure.gca#if:cax is not None/if:not kwargs {lead}
if no kwargs are given just return the current axes
this is a convenience for gca() on axes such as polar etc.

## Figure.gca#if:cax is not None/if:not kwargs/else {lead}
if the user has specified particular projection detail
then build up a key which can represent this

## Figure.gca#if:cax is not None/if:not kwargs/else/assign:ckey {lead}
let the returned axes have any gridspec by removing it from
the key

## Figure.gca#if:cax is not None/if:not kwargs/else/if:key == ckey and isinstance(cax, projection_class) {lead}
if the cax matches this key then return the axes, otherwise
continue and a new axes will be created

## Figure.gca#return {lead}
no axes found, so create one which spans the figure

## Figure.sca {doc}
Set the current axes to be a and return a.

## Figure._gci {doc}

        Helper for :func:`~matplotlib.pyplot.gci`. Do not use elsewhere.
        

## Figure._gci#assign:cax {lead}
Look first for an image in the current Axes:

## Figure._gci#for:ax in reversed(self.axes) {lead}
If there is no image in the current Axes, search for
one in a previously created Axes.  Whether this makes
sense is debatable, but it is the documented behavior.

## Figure.__getstate__#for:attr_to_pop in ('_axobservers', 'show', 'canvas', '_cachedRenderer') {lead}
the axobservers cannot currently be pickled.
Additionally, the canvas cannot currently be pickled, but this has
the benefit of meaning that a figure can be detached from one canvas,
and re-attached to another.

## Figure.__getstate__#assign:state['__mpl_version__'] {lead}
add version information to the state

## Figure.__getstate__#import:matplotlib {lead}
check whether the figure manager (if any) is registered with pyplot

## Figure.__getstate__#call:state.pop {lead}
set all the layoutbox information to None.  kiwisolver objects can't
be pickled, so we lose the layout options at this point.

## Figure.__getstate__#if:self._suptitle is not None {lead}
suptitle:

## Figure.__setstate__#assign:self._axobservers {lead}
re-initialise some of the unstored state information

## Figure.__setstate__#if:restore_to_pylab/import:matplotlib.pyplot {lead}
lazy import to avoid circularity

## Figure.__setstate__#if:restore_to_pylab/if:self.get_label() {lead}
XXX The following is a copy and paste from pyplot. Consider
factoring to pylab_helpers

## Figure.__setstate__.make_active {lead}
make this figure current on button press event

## Figure.add_axobserver {doc}
Whenever the axes state change, ``func(self)`` will be called.

## Figure.savefig {doc}

        Save the current figure.

        Call signature::

          savefig(fname, dpi=None, facecolor='w', edgecolor='w',
                  orientation='portrait', papertype=None, format=None,
                  transparent=False, bbox_inches=None, pad_inches=0.1,
                  frameon=None, metadata=None)

        The output formats available depend on the backend being used.

        Parameters
        ----------

        fname : str or PathLike or file-like object
            A path, or a Python file-like object, or
            possibly some backend-dependent object such as
            `matplotlib.backends.backend_pdf.PdfPages`.

            If *format* is not set, then the output format is inferred from
            the extension of *fname*, if any, and from :rc:`savefig.format`
            otherwise.  If *format* is set, it determines the output format.

            Hence, if *fname* is not a path or has no extension, remember to
            specify *format* to ensure that the correct backend is used.

        Other Parameters
        ----------------

        dpi : [ *None* | scalar > 0 | 'figure' ]
            The resolution in dots per inch.  If *None*, defaults to
            :rc:`savefig.dpi`.  If 'figure', uses the figure's dpi value.

        quality : [ *None* | 1 <= scalar <= 100 ]
            The image quality, on a scale from 1 (worst) to 95 (best).
            Applicable only if *format* is jpg or jpeg, ignored otherwise.
            If *None*, defaults to :rc:`savefig.jpeg_quality` (95 by default).
            Values above 95 should be avoided; 100 completely disables the
            JPEG quantization stage.

        optimize : bool
            If *True*, indicates that the JPEG encoder should make an extra
            pass over the image in order to select optimal encoder settings.
            Applicable only if *format* is jpg or jpeg, ignored otherwise.
            Is *False* by default.

        progressive : bool
            If *True*, indicates that this image should be stored as a
            progressive JPEG file. Applicable only if *format* is jpg or
            jpeg, ignored otherwise. Is *False* by default.

        facecolor : color spec or None, optional
            The facecolor of the figure; if *None*, defaults to
            :rc:`savefig.facecolor`.

        edgecolor : color spec or None, optional
            The edgecolor of the figure; if *None*, defaults to
            :rc:`savefig.edgecolor`

        orientation : {'landscape', 'portrait'}
            Currently only supported by the postscript backend.

        papertype : str
            One of 'letter', 'legal', 'executive', 'ledger', 'a0' through
            'a10', 'b0' through 'b10'. Only supported for postscript
            output.

        format : str
            The file format, e.g. 'png', 'pdf', 'svg', ... The behavior when
            this is unset is documented under *fname*.

        transparent : bool
            If *True*, the axes patches will all be transparent; the
            figure patch will also be transparent unless facecolor
            and/or edgecolor are specified via kwargs.
            This is useful, for example, for displaying
            a plot on top of a colored background on a web page.  The
            transparency of these patches will be restored to their
            original values upon exit of this function.

        bbox_inches : str or `~matplotlib.transforms.Bbox`, optional
            Bbox in inches. Only the given portion of the figure is
            saved. If 'tight', try to figure out the tight bbox of
            the figure. If None, use savefig.bbox

        pad_inches : scalar, optional
            Amount of padding around the figure when bbox_inches is
            'tight'. If None, use savefig.pad_inches

        bbox_extra_artists : list of `~matplotlib.artist.Artist`, optional
            A list of extra artists that will be considered when the
            tight bbox is calculated.

        metadata : dict, optional
            Key/value pairs to store in the image metadata. The supported keys
            and defaults depend on the image format and backend:

            - 'png' with Agg backend: See the parameter ``metadata`` of
              `~.FigureCanvasAgg.print_png`.
            - 'pdf' with pdf backend: See the parameter ``metadata`` of
              `~.backend_pdf.PdfPages`.
            - 'eps' and 'ps' with PS backend: Only 'Creator' is supported.

        pil_kwargs : dict, optional
            Additional keyword arguments that are passed to `PIL.Image.save`
            when saving the figure.  Only applicable for formats that are saved
            using Pillow, i.e. JPEG, TIFF, and (if the keyword is set to a
            non-None value) PNG.
        

## Figure.savefig#if:"frameon" in kwargs/else/assign:frameon {trail}
Won't pass "if frameon:" below.

## Figure.colorbar {doc}

        Create a colorbar for a ScalarMappable instance, *mappable*.

        Documentation for the pyplot thin wrapper:
        %(colorbar_doc)s
        

## Figure.colorbar#assign:current_ax {lead}
Store the value of gca so that we can set it back later on.

## Figure.colorbar#assign:NON_COLORBAR_KEYS {lead}
need to remove kws that cannot be passed to Colorbar

## Figure.subplots_adjust {doc}

        Update the :class:`SubplotParams` with *kwargs* (defaulting to rc when
        *None*) and update the subplot locations.

        

## Figure.subplots_adjust#for:ax in self.axes/if:not isinstance(ax, SubplotBase)/if:isinstance(ax._sharex, SubplotBase) {lead}
Check if sharing a subplots axis

## Figure.ginput {doc}

        Blocking call to interact with a figure.

        Wait until the user clicks *n* times on the figure, and return the
        coordinates of each click in a list.

        There are three possible interactions:

        - Add a point.
        - Remove the most recently added point.
        - Stop the interaction and return the points added so far.

        The actions are assigned to mouse buttons via the arguments
        *mouse_add*, *mouse_pop* and *mouse_stop*. Mouse buttons are defined
        by the numbers:

        - 1: left mouse button
        - 2: middle mouse button
        - 3: right mouse button
        - None: no mouse button

        Parameters
        ----------
        n : int, optional, default: 1
            Number of mouse clicks to accumulate. If negative, accumulate
            clicks until the input is terminated manually.
        timeout : scalar, optional, default: 30
            Number of seconds to wait before timing out. If zero or negative
            will never timeout.
        show_clicks : bool, optional, default: True
            If True, show a red cross at the location of each click.
        mouse_add : {1, 2, 3, None}, optional, default: 1 (left click)
            Mouse button used to add points.
        mouse_pop : {1, 2, 3, None}, optional, default: 3 (right click)
            Mouse button used to remove the most recently added point.
        mouse_stop : {1, 2, 3, None}, optional, default: 2 (middle click)
            Mouse button used to stop input.

        Returns
        -------
        points : list of tuples
            A list of the clicked (x, y) coordinates.

        Notes
        -----
        The keyboard can also be used to select points in case your mouse
        does not have one or more of the buttons.  The delete and backspace
        keys act like right clicking (i.e., remove last point), the enter key
        terminates input and any other key (not already used by the window
        manager) selects a point.
        

## Figure.waitforbuttonpress {doc}

        Blocking call to interact with the figure.

        This will return True is a key was pressed, False if a mouse
        button was pressed and None if *timeout* was reached without
        either being pressed.

        If *timeout* is negative, does not timeout.
        

## Figure.get_default_bbox_extra_artists#if:self.patch in bbox_artists {lead}
we don't want the figure's patch to influence the bbox calculation

## Figure.get_tightbbox {doc}

        Return a (tight) bounding box of the figure in inches.

        Artists that have ``artist.set_in_layout(False)`` are not included
        in the bbox.

        Parameters
        ----------
        renderer : `.RendererBase` instance
            renderer that will be used to draw the figures (i.e.
            ``fig.canvas.get_renderer()``)

        bbox_extra_artists : list of `.Artist` or ``None``
            List of artists to include in the tight bounding box.  If
            ``None`` (default), then all artist children of each axes are
            included in the tight bounding box.

        Returns
        -------
        bbox : `.BboxBase`
            containing the bounding box (in figure inches).
        

## Figure.get_tightbbox#for:ax in self.axes/if:ax.get_visible()/try {lead}
some axes don't take the bbox_extra_artists kwarg so we
need this conditional....

## Figure.init_layoutbox {doc}
Initialize the layoutbox for use in constrained_layout.

## Figure.execute_constrained_layout {doc}

        Use ``layoutbox`` to determine pos positions within axes.

        See also `.set_constrained_layout_pads`.
        

## Figure.execute_constrained_layout#assign:fig {lead}
convert to unit-relative lengths

## Figure.tight_layout {doc}

        Automatically adjust subplot parameters to give specified padding.

        To exclude an artist on the axes from the bounding box calculation
        that determines the subplot parameters (i.e. legend, or annotation),
        then set `a.set_in_layout(False)` for that artist.

        Parameters
        ----------
        renderer : subclass of `~.backend_bases.RendererBase`, optional
            Defaults to the renderer for the figure.

        pad : float, optional
            Padding between the figure edge and the edges of subplots,
            as a fraction of the font size.
        h_pad, w_pad : float, optional
            Padding (height/width) between edges of adjacent subplots,
            as a fraction of the font size.  Defaults to *pad*.
        rect : tuple (left, bottom, right, top), optional
            A rectangle (left, bottom, right, top) in the normalized
            figure coordinate that the whole subplots area (including
            labels) will fit into. Default is (0, 0, 1, 1).

        See Also
        --------
        .Figure.set_tight_layout
        .pyplot.tight_layout
        

## Figure.align_xlabels {doc}

        Align the ylabels of subplots in the same subplot column if label
        alignment is being done automatically (i.e. the label position is
        not manually set).

        Alignment persists for draw events after this is called.

        If a label is on the bottom, it is aligned with labels on axes that
        also have their label on the bottom and that have the same
        bottom-most subplot row.  If the label is on the top,
        it is aligned with labels on axes with the same top-most row.

        Parameters
        ----------
        axs : list of `~matplotlib.axes.Axes`
            Optional list of (or ndarray) `~matplotlib.axes.Axes`
            to align the xlabels.
            Default is to align all axes on the figure.

        See Also
        --------
        matplotlib.figure.Figure.align_ylabels

        matplotlib.figure.Figure.align_labels

        Notes
        -----
        This assumes that ``axs`` are from the same `.GridSpec`, so that
        their `.SubplotSpec` positions correspond to figure positions.

        Examples
        --------
        Example with rotated xtick labels::

            fig, axs = plt.subplots(1, 2)
            for tick in axs[0].get_xticklabels():
                tick.set_rotation(55)
            axs[0].set_xlabel('XLabel 0')
            axs[1].set_xlabel('XLabel 1')
            fig.align_xlabels()

        

## Figure.align_xlabels#for:ax in axs/assign:labpo {trail}
top or bottom

## Figure.align_xlabels#for:ax in axs/for:axc in axs {lead}
loop through other axes, and search for label positions
that are same as this one, and that share the appropriate
row number.
 Add to a grouper associated with each axes of sibblings.
This list is inspected in `axis.draw` by
`axis._update_label_position`.

## Figure.align_xlabels#for:ax in axs/for:axc in axs/if:axc.xaxis.get_label_position() == labpo/if:labpo == 'bottom' and rowc1 == row1 or labpo == 'top' and rowc0 == row0/call:self._align_xlabel_grp.join {lead}
grouper for groups of xlabels to align

## Figure.align_ylabels {doc}

        Align the ylabels of subplots in the same subplot column if label
        alignment is being done automatically (i.e. the label position is
        not manually set).

        Alignment persists for draw events after this is called.

        If a label is on the left, it is aligned with labels on axes that
        also have their label on the left and that have the same
        left-most subplot column.  If the label is on the right,
        it is aligned with labels on axes with the same right-most column.

        Parameters
        ----------
        axs : list of `~matplotlib.axes.Axes`
            Optional list (or ndarray) of `~matplotlib.axes.Axes`
            to align the ylabels.
            Default is to align all axes on the figure.

        See Also
        --------
        matplotlib.figure.Figure.align_xlabels

        matplotlib.figure.Figure.align_labels

        Notes
        -----
        This assumes that ``axs`` are from the same `.GridSpec`, so that
        their `.SubplotSpec` positions correspond to figure positions.

        Examples
        --------
        Example with large yticks labels::

            fig, axs = plt.subplots(2, 1)
            axs[0].plot(np.arange(0, 1000, 50))
            axs[0].set_ylabel('YLabel 0')
            axs[1].set_ylabel('YLabel 1')
            fig.align_ylabels()

        

## Figure.align_ylabels#for:ax in axs/assign:labpo {trail}
left or right

## Figure.align_ylabels#for:ax in axs/for:axc in axs {lead}
loop through other axes, and search for label positions
that are same as this one, and that share the appropriate
column number.
Add to a list associated with each axes of sibblings.
This list is inspected in `axis.draw` by
`axis._update_label_position`.

## Figure.align_ylabels#for:ax in axs/for:axc in axs/if:axc != ax/if:axc.yaxis.get_label_position() == labpo/if:labpo == 'left' and colc0 == col0 or labpo == 'right' and colc1 == col1/call:self._align_ylabel_grp.join {lead}
grouper for groups of ylabels to align

## Figure.align_labels {doc}

        Align the xlabels and ylabels of subplots with the same subplots
        row or column (respectively) if label alignment is being
        done automatically (i.e. the label position is not manually set).

        Alignment persists for draw events after this is called.

        Parameters
        ----------
        axs : list of `~matplotlib.axes.Axes`
            Optional list (or ndarray) of `~matplotlib.axes.Axes`
            to align the labels.
            Default is to align all axes on the figure.

        See Also
        --------
        matplotlib.figure.Figure.align_xlabels

        matplotlib.figure.Figure.align_ylabels
        

## Figure.add_gridspec {doc}

        Return a `.GridSpec` that has this figure as a parent.  This allows
        complex layout of axes in the figure.

        Parameters
        ----------
        nrows : int
            Number of rows in grid.

        ncols : int
            Number or columns in grid.

        Returns
        -------
        gridspec : `.GridSpec`

        Other Parameters
        ----------------
        **kwargs
            Keyword arguments are passed to `.GridSpec`.

        See Also
        --------
        matplotlib.pyplot.subplots

        Examples
        --------
        Adding a subplot that spans two rows::

            fig = plt.figure()
            gs = fig.add_gridspec(2, 2)
            ax1 = fig.add_subplot(gs[0, 0])
            ax2 = fig.add_subplot(gs[1, 0])
            # spans two rows:
            ax3 = fig.add_subplot(gs[:, 1])

        

## Figure.add_gridspec#assign:_/arg:'figure' {trail}
pop in case user has added this...

## figaspect {doc}

    Calculate the width and height for a figure with a specified aspect ratio.

    While the height is taken from :rc:`figure.figsize`, the width is
    adjusted to match the desired aspect ratio. Additionally, it is ensured
    that the width is in the range [4., 16.] and the height is in the range
    [2., 16.]. If necessary, the default height is adjusted to ensure this.

    Parameters
    ----------
    arg : scalar or 2d array
        If a scalar, this defines the aspect ratio (i.e. the ratio height /
        width).
        In case of an array the aspect ratio is number of rows / number of
        columns, so that the array could be fitted in the figure undistorted.

    Returns
    -------
    width, height
        The figure size in inches.

    Notes
    -----
    If you want to create an axes within the figure, that still preserves the
    aspect ratio, be sure to create it with equal width and height. See
    examples below.

    Thanks to Fernando Perez for this function.

    Examples
    --------
    Make a figure twice as tall as it is wide::

        w, h = figaspect(2.)
        fig = Figure(figsize=(w, h))
        ax = fig.add_axes([0.1, 0.1, 0.8, 0.8])
        ax.imshow(A, **kwargs)

    Make a figure with the proper aspect for an array::

        A = rand(5,3)
        w, h = figaspect(A)
        fig = Figure(figsize=(w, h))
        ax = fig.add_axes([0.1, 0.1, 0.8, 0.8])
        ax.imshow(A, **kwargs)
    

## figaspect#assign:figsize_min {lead}
min/max sizes to respect when autoscaling.  If John likes the idea, they
could become rc parameters, for now they're hardwired.

## figaspect#assign:figsize_min/arg:(4.0, 2.0)/item:4.0 {trail}
min length for width/height

## figaspect#assign:figsize_max/arg:(16.0, 16.0)/item:16.0~1 {trail}
max length for width/height

## figaspect#if:isarray {lead}
Extract the aspect ratio of the array

## figaspect#assign:fig_height {lead}
Height of user figure defaults

## figaspect#assign:newsize~1 {lead}
New size for the figure, keeping the aspect ratio of the caller

## figaspect#assign:newsize~2 {lead}
Sanity checks, don't drop either dimension below figsize_min

## figaspect#assign:newsize~3 {lead}
Avoid humongous windows as well

## figaspect#assign:newsize~4 {lead}
Finally, if we have a really funky aspect ratio, break it but respect
the min/max dimensions (we don't want figures 10 feet tall!)
