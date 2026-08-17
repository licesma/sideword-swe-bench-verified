---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _WCSAxesArtist {doc}
This is a dummy artist to enforce the correct z-order of axis ticks,
    tick labels, and gridlines.

    FIXME: This is a bit of a hack. ``Axes.draw`` sorts the artists by zorder
    and then renders them in sequence. For normal Matplotlib axes, the ticks,
    tick labels, and gridlines are included in this list of artists and hence
    are automatically drawn in the correct order. However, ``WCSAxes`` disables
    the native ticks, labels, and gridlines. Instead, ``WCSAxes.draw`` renders
    ersatz ticks, labels, and gridlines by explicitly calling the functions
    ``CoordinateHelper._draw_ticks``, ``CoordinateHelper._draw_grid``, etc.
    This hack would not be necessary if ``WCSAxes`` drew ticks, tick labels,
    and gridlines in the standary way.
    

## WCSAxes {doc}

    The main axes class that can be used to show world coordinates from a WCS.

    Parameters
    ----------
    fig : `~matplotlib.figure.Figure`
        The figure to add the axes to
    *args
        ``*args`` can be a single ``(left, bottom, width, height)``
        rectangle or a single `matplotlib.transforms.Bbox`.  This specifies
        the rectangle (in figure coordinates) where the Axes is positioned.
        ``*args`` can also consist of three numbers or a single three-digit
        number; in the latter case, the digits are considered as
        independent numbers.  The numbers are interpreted as ``(nrows,
        ncols, index)``: ``(nrows, ncols)`` specifies the size of an array
        of subplots, and ``index`` is the 1-based index of the subplot
        being created.  Finally, ``*args`` can also directly be a
        `matplotlib.gridspec.SubplotSpec` instance.
    wcs : :class:`~astropy.wcs.WCS`, optional
        The WCS for the data. If this is specified, ``transform`` cannot be
        specified.
    transform : `~matplotlib.transforms.Transform`, optional
        The transform for the data. If this is specified, ``wcs`` cannot be
        specified.
    coord_meta : dict, optional
        A dictionary providing additional metadata when ``transform`` is
        specified. This should include the keys ``type``, ``wrap``, and
        ``unit``. Each of these should be a list with as many items as the
        dimension of the WCS. The ``type`` entries should be one of
        ``longitude``, ``latitude``, or ``scalar``, the ``wrap`` entries should
        give, for the longitude, the angle at which the coordinate wraps (and
        `None` otherwise), and the ``unit`` should give the unit of the
        coordinates as :class:`~astropy.units.Unit` instances. This can
        optionally also include a ``format_unit`` entry giving the units to use
        for the tick labels (if not specified, this defaults to ``unit``).
    transData : `~matplotlib.transforms.Transform`, optional
        Can be used to override the default data -> pixel mapping.
    slices : tuple, optional
        For WCS transformations with more than two dimensions, we need to
        choose which dimensions are being shown in the 2D image. The slice
        should contain one ``x`` entry, one ``y`` entry, and the rest of the
        values should be integers indicating the slice through the data. The
        order of the items in the slice should be the same as the order of the
        dimensions in the :class:`~astropy.wcs.WCS`, and the opposite of the
        order of the dimensions in Numpy. For example, ``(50, 'x', 'y')`` means
        that the first WCS dimension (last Numpy dimension) will be sliced at
        an index of 50, the second WCS and Numpy dimension will be shown on the
        x axis, and the final WCS dimension (first Numpy dimension) will be
        shown on the y-axis (and therefore the data will be plotted using
        ``data[:, :, 50].transpose()``)
    frame_class : type, optional
        The class for the frame, which should be a subclass of
        :class:`~astropy.visualization.wcsaxes.frame.BaseFrame`. The default is to use a
        :class:`~astropy.visualization.wcsaxes.frame.RectangularFrame`

    Attributes
    ----------
    coords : :class:`~astropy.visualization.wcsaxes.CoordinatesMap`
        Container for coordinate information.
    

## WCSAxes.__init__ {doc}
 

## WCSAxes.transData {lead}
User wants to override the transform for the final
data->pixel mapping

## WCSAxes._hide_parent_artists#for:s in self.spines.values() {lead}
Turn off spines and current axes

## WCSAxes.imshow {lead}
We now overload ``imshow`` because we need to make sure that origin is
set to ``lower`` for all images, which means that we need to flip RGB
images.

## WCSAxes.imshow {doc}

        Wrapper to Matplotlib's :meth:`~matplotlib.axes.Axes.imshow`.

        If an RGB image is passed as a PIL object, it will be flipped
        vertically and ``origin`` will be set to ``lower``, since WCS
        transformations - like FITS files - assume that the origin is the lower
        left pixel of the image (whereas RGB images have the origin in the top
        left).

        All arguments are passed to :meth:`~matplotlib.axes.Axes.imshow`.
        

## WCSAxes.imshow#if:origin is None {lead}
plt.imshow passes origin as None, which we should default to lower.

## WCSAxes.contour {doc}

        Plot contours.

        This is a custom implementation of :meth:`~matplotlib.axes.Axes.contour`
        which applies the transform (if specified) to all contours in one go for
        performance rather than to each contour line individually. All
        positional and keyword arguments are the same as for
        :meth:`~matplotlib.axes.Axes.contour`.
        

## WCSAxes.contour#param:self {post}
In Matplotlib, when calling contour() with a transform, each
individual path in the contour map is transformed separately. However,
this is much too slow for us since each call to the transforms results
in an Astropy coordinate transformation, which has a non-negligible
overhead - therefore a better approach is to override contour(), call
the Matplotlib one with no transform, then apply the transform in one
go to all the segments that make up the contour map.

## WCSAxes.contour#if:transform is not None/assign:transform {lead}
The transform passed to self.contour will normally include
a transData component at the end, but we can remove that since
we are already working in data space.

## WCSAxes.contourf {doc}

        Plot filled contours.

        This is a custom implementation of :meth:`~matplotlib.axes.Axes.contourf`
        which applies the transform (if specified) to all contours in one go for
        performance rather than to each contour line individually. All
        positional and keyword arguments are the same as for
        :meth:`~matplotlib.axes.Axes.contourf`.
        

## WCSAxes.contourf#param:self {post}
See notes for contour above.

## WCSAxes.contourf#if:transform is not None/assign:transform {lead}
The transform passed to self.contour will normally include
a transData component at the end, but we can remove that since
we are already working in data space.

## WCSAxes._transform_plot_args {doc}

        Apply transformations to arguments to ``plot_coord`` and
        ``scatter_coord``.
        

## WCSAxes._transform_plot_args#if:isinstance(args[0], (SkyCoord, BaseCoordinateFrame))/assign:frame0~1 {lead}
Extract the frame from the first argument.

## WCSAxes._transform_plot_args#if:isinstance(args[0], (SkyCoord, BaseCoordinateFrame))/assign:frame0~2 {lead}
Transform to the native frame of the plot

## WCSAxes.plot_coord {doc}

        Plot `~astropy.coordinates.SkyCoord` or
        `~astropy.coordinates.BaseCoordinateFrame` objects onto the axes.

        The first argument to
        :meth:`~astropy.visualization.wcsaxes.WCSAxes.plot_coord` should be a
        coordinate, which will then be converted to the first two parameters to
        `matplotlib.axes.Axes.plot`. All other arguments are the same as
        `matplotlib.axes.Axes.plot`. If not specified a ``transform`` keyword
        argument will be created based on the coordinate.

        Parameters
        ----------
        coordinate : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate object to plot on the axes. This is converted to the
            first two arguments to `matplotlib.axes.Axes.plot`.

        See Also
        --------
        matplotlib.axes.Axes.plot :
            This method is called from this function with all arguments passed to it.

        

## WCSAxes.scatter_coord {doc}

        Scatter `~astropy.coordinates.SkyCoord` or
        `~astropy.coordinates.BaseCoordinateFrame` objects onto the axes.

        The first argument to
        :meth:`~astropy.visualization.wcsaxes.WCSAxes.scatter_coord` should be a
        coordinate, which will then be converted to the first two parameters to
        `matplotlib.axes.Axes.scatter`. All other arguments are the same as
        `matplotlib.axes.Axes.scatter`. If not specified a ``transform``
        keyword argument will be created based on the coordinate.

        Parameters
        ----------
        coordinate : `~astropy.coordinates.SkyCoord` or `~astropy.coordinates.BaseCoordinateFrame`
            The coordinate object to scatter on the axes. This is converted to
            the first two arguments to `matplotlib.axes.Axes.scatter`.

        See Also
        --------
        matplotlib.axes.Axes.scatter : This method is called from this function with all arguments passed to it.
        

## WCSAxes.reset_wcs {doc}

        Reset the current Axes, to use a new WCS object.
        

## WCSAxes.reset_wcs#if:wcs is None and transform is None {lead}
Here determine all the coordinate axes that should be shown.

## WCSAxes.reset_wcs#if:wcs is None and transform is None/else/if:wcs is not None {lead}
We now force call 'set', which ensures the WCS object is
consistent, which will only be important if the WCS has been set
by hand. For example if the user sets a celestial WCS by hand and
forgets to set the units, WCS.wcs.set() will do this.

## WCSAxes.reset_wcs#if:wcs is None and transform is None/else/if:wcs is not None/if:isinstance(wcs, WCS) {lead}
Check if the WCS object is an instance of `astropy.wcs.WCS`
This check is necessary as only `astropy.wcs.WCS` supports
wcs.set() method

## WCSAxes.reset_wcs#if:hasattr(self, "coords") {lead}
If we are making a new WCS, we need to preserve the path object since
it may already be used by objects that have been plotted, and we need
to continue updating it. CoordinatesMap will create a new frame
instance, but we can tell that instance to keep using the old path.

## WCSAxes.reset_wcs#for:ind, pos in enumerate( coord_meta.get("default_axislabel_position", ["b", "l"]) ) {lead}
Common default settings for Rectangular Frame

## WCSAxes.draw_wcsaxes#if:not self.axison {post}
Here need to find out range of all coordinates, and update range for
each coordinate axis. For now, just assume it covers the whole sky.

## WCSAxes.draw_wcsaxes#assign:ticklabels_bbox {lead}
This generates a structure like [coords][axis] = [...]

## WCSAxes.draw_wcsaxes#for:coords in self._all_coords~1/call:coords.frame.update {lead}
Draw grids

## WCSAxes.draw_wcsaxes#for:coords in self._all_coords~2/for:coord in coords {lead}
Draw tick labels

## WCSAxes.draw_wcsaxes#for:coords in self._all_coords~3/for:coord in coords {lead}
Draw axis labels

## WCSAxes.draw {doc}
Draw the axes.

## WCSAxes.draw#for:coords in self._all_coords {lead}
Before we do any drawing, we need to remove any existing grid lines
drawn with contours, otherwise if we try and remove the contours
part way through drawing, we end up with the issue mentioned in
https://github.com/astropy/astropy/issues/12446

## WCSAxes.draw#assign:locator {lead}
In Axes.draw, the following code can result in the xlim and ylim
values changing, so we need to force call this here to make sure that
the limits are correct before we update the patch.

## WCSAxes.draw#if:self._axisbelow is True/else/call:self._wcsaxesartist.set_zorder {lead}
'line': above patches, below lines

## WCSAxes.draw#call:self.coords.frame._update_patch_path {lead}
We need to make sure that that frame path is up to date

## WCSAxes.set_xlabel {lead}
Matplotlib internally sometimes calls set_xlabel(label=...).

## WCSAxes.set_xlabel {doc}
Set x-label.

## WCSAxes.set_ylabel {doc}
Set y-label.

## WCSAxes.get_coords_overlay {doc}
Get coordinates overlay on given frame.

        Parameters
        ----------
        frame : str, `~astropy.coordinates.BaseCoordinateFrame`
            Frame to get overlay for. If a string must correspond to
            one of the coordinate frames registered in the astropy
            frame transform graph.

        coord_meta : dict
            Metadata for the coordinates overlay.

        Returns
        -------
        overlay : `~astropy.visualization.wcsaxes.CoordinatesMap`
            Coordinates overlay.
        

## WCSAxes.get_coords_overlay#if:isinstance(frame, WCS) {lead}
Here we can't use get_transform because that deals with
pixel-to-pixel transformations when passing a WCS object.

## WCSAxes.get_coords_overlay#call:coords[0].set_axislabel_position {lead}
Common settings for overlay

## WCSAxes.get_transform {doc}

        Return a transform from the specified frame to display coordinates.

        This does not include the transData transformation

        Parameters
        ----------
        frame : :class:`~astropy.wcs.WCS` or :class:`~matplotlib.transforms.Transform` or str
            The ``frame`` parameter can have several possible types:
                * :class:`~astropy.wcs.WCS` instance: assumed to be a
                  transformation from pixel to world coordinates, where the
                  world coordinates are the same as those in the WCS
                  transformation used for this ``WCSAxes`` instance. This is
                  used for example to show contours, since this involves
                  plotting an array in pixel coordinates that are not the
                  final data coordinate and have to be transformed to the
                  common world coordinate system first.
                * :class:`~matplotlib.transforms.Transform` instance: it is
                  assumed to be a transform to the world coordinates that are
                  part of the WCS used to instantiate this ``WCSAxes``
                  instance.
                * ``'pixel'`` or ``'world'``: return a transformation that
                  allows users to plot in pixel/data coordinates (essentially
                  an identity transform) and ``world`` (the default
                  world-to-pixel transformation used to instantiate the
                  ``WCSAxes`` instance).
                * ``'fk5'`` or ``'galactic'``: return a transformation from
                  the specified frame to the pixel/data coordinates.
                * :class:`~astropy.coordinates.BaseCoordinateFrame` instance.
        

## WCSAxes._get_transform_no_transdata {doc}

        Return a transform from data to the specified frame.
        

## WCSAxes.get_tightbbox#param:self {post}
FIXME: we should determine what to do with the extra arguments here.
Note that the expected signature of this method is different in
Matplotlib 3.x compared to 2.x, but we only support 3.x now.

## WCSAxes.get_tightbbox#call:self.draw_wcsaxes {lead}
Do a draw to populate the self._bboxes list

## WCSAxes.grid {doc}

        Plot gridlines for both coordinates.

        Standard matplotlib appearance options (color, alpha, etc.) can be
        passed as keyword arguments. This behaves like `matplotlib.axes.Axes`
        except that if no arguments are specified, the grid is shown rather
        than toggled.

        Parameters
        ----------
        b : bool
            Whether to show the gridlines.
        axis : 'both', 'x', 'y'
            Which axis to turn the gridlines on/off for.
        which : str
            Currently only ``'major'`` is supported.
        

## WCSAxes.tick_params {doc}

        Method to set the tick and tick label parameters in the same way as the
        :meth:`~matplotlib.axes.Axes.tick_params` method in Matplotlib.

        This is provided for convenience, but the recommended API is to use
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticks`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticklabel`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticks_position`,
        :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.set_ticklabel_position`,
        and :meth:`~astropy.visualization.wcsaxes.CoordinateHelper.grid`.

        Parameters
        ----------
        axis : int or str, optional
            Which axis to apply the parameters to. This defaults to 'both'
            but this can also be set to an `int` or `str` that refers to the
            axis to apply it to, following the valid values that can index
            ``ax.coords``. Note that ``'x'`` and ``'y``' are also accepted in
            the case of rectangular axes.
        which : {'both', 'major', 'minor'}, optional
            Which ticks to apply the settings to. By default, setting are
            applied to both major and minor ticks. Note that if ``'minor'`` is
            specified, only the length of the ticks can be set currently.
        direction : {'in', 'out'}, optional
            Puts ticks inside the axes, or outside the axes.
        length : float, optional
            Tick length in points.
        width : float, optional
            Tick width in points.
        color : color, optional
            Tick color (accepts any valid Matplotlib color)
        pad : float, optional
            Distance in points between tick and label.
        labelsize : float or str, optional
            Tick label font size in points or as a string (e.g., 'large').
        labelcolor : color, optional
            Tick label color (accepts any valid Matplotlib color)
        colors : color, optional
            Changes the tick color and the label color to the same value
             (accepts any valid Matplotlib color).
        bottom, top, left, right : bool, optional
            Where to draw the ticks. Note that this can only be given if a
            specific coordinate is specified via the ``axis`` argument, and it
            will not work correctly if the frame is not rectangular.
        labelbottom, labeltop, labelleft, labelright : bool, optional
            Where to draw the tick labels. Note that this can only be given if a
            specific coordinate is specified via the ``axis`` argument, and it
            will not work correctly if the frame is not rectangular.
        grid_color : color, optional
            The color of the grid lines (accepts any valid Matplotlib color).
        grid_alpha : float, optional
            Transparency of grid lines: 0 (transparent) to 1 (opaque).
        grid_linewidth : float, optional
            Width of grid lines in points.
        grid_linestyle : str, optional
            The style of the grid lines (accepts any valid Matplotlib line
            style).
        

## WCSAxes.tick_params#if:not hasattr(self, "coords")/return {lead}
Axes haven't been fully initialized yet, so just ignore, as
Axes.__init__ calls this method

## WCSAxesSubplot {lead}
In the following, we put the generated subplot class in a temporary class and
we then inherit it - if we don't do this, the generated class appears to
belong in matplotlib, not in WCSAxes, from the API's point of view.

## WCSAxesSubplot {doc}

    A subclass class for WCSAxes.
    
