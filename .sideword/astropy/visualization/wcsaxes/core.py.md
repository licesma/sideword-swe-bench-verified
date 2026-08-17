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
    rect : list
        The position of the axes in the figure in relative units. Should be
        given as ``[left, bottom, width, height]``.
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
        coordinates as :class:`~astropy.units.Unit` instances.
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
        

## WCSAxes.imshow#try {lead}
To check whether the image is a PIL image we can check if the data
has a 'getpixel' attribute - this is what Matplotlib's AxesImage does

## WCSAxes.imshow#try/except:ImportError/pass {lead}
We don't need to worry since PIL is not installed, so user cannot
have passed RGB image.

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

        matplotlib.axes.Axes.plot : This method is called from this function with all arguments passed to it.

        

## WCSAxes.plot_coord#if:isinstance(args[0], (SkyCoord, BaseCoordinateFrame))/assign:frame0 {lead}
Extract the frame from the first argument.

## WCSAxes.reset_wcs {doc}

        Reset the current Axes, to use a new WCS object.
        

## WCSAxes.reset_wcs#if:wcs is None and transform is None {lead}
Here determine all the coordinate axes that should be shown.

## WCSAxes.reset_wcs#if:wcs is None and transform is None/else/if:wcs is not None {lead}
We now force call 'set', which ensures the WCS object is
consistent, which will only be important if the WCS has been set
by hand. For example if the user sets a celestial WCS by hand and
forgets to set the units, WCS.wcs.set() will do this.

## WCSAxes.reset_wcs#if:hasattr(self, 'coords') {lead}
If we are making a new WCS, we need to preserve the path object since
it may already be used by objects that have been plotted, and we need
to continue updating it. CoordinatesMap will create a new frame
instance, but we can tell that instance to keep using the old path.

## WCSAxes.reset_wcs#if:self.frame_class is RectangularFrame {lead}
Common default settings for Rectangular Frame

## WCSAxes.reset_wcs#if:self.frame_class is RectangularFrame/elif:self.frame_class is EllipticalFrame {lead}
Common default settings for Elliptical Frame

## WCSAxes.draw_wcsaxes#assign:self._bboxes {lead}
Here need to find out range of all coordinates, and update range for
each coordinate axis. For now, just assume it covers the whole sky.

## WCSAxes.draw_wcsaxes#assign:ticklabels_bbox {lead}
This generates a structure like [coords][axis] = [...]

## WCSAxes.draw#assign:locator {lead}
In Axes.draw, the following code can result in the xlim and ylim
values changing, so we need to force call this here to make sure that
the limits are correct before we update the patch.

## WCSAxes.draw#if:self._axisbelow is True/else/call:self._wcsaxesartist.set_zorder {lead}
'line': above patches, below lines

## WCSAxes.draw#call:self.coords.frame._update_patch_path {lead}
We need to make sure that that frame path is up to date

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

        Return a transform from data to the specified frame
        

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
        

## WCSAxesSubplot {lead}
In the following, we put the generated subplot class in a temporary class and
we then inherit it - if we don't do this, the generated class appears to
belong in matplotlib, not in WCSAxes, from the API's point of view.

## WCSAxesSubplot {doc}

    A subclass class for WCSAxes
    
