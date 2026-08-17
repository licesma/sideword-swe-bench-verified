---
style: numpy
---

## <module> {doc}

The image module supports basic image loading, rescaling and display
operations.


## <module>#import:matplotlib._image~1 {lead}
For clarity, names from _image are given explicitly in this module:

## <module>#import:matplotlib._image~2 {lead}
For user convenience, the names from _image are also imported into
the image namespace:

## _interpd_ {lead}
map interpolation strings to module constants

## _interpd_#key:none {trail}
fall back to nearest when not supported

## composite_images {doc}

    Composite a number of RGBA images into one.  The images are
    composited in the order in which they appear in the `images` list.

    Parameters
    ----------
    images : list of Images
        Each must have a `make_image` method.  For each image,
        `can_composite` should return `True`, though this is not
        enforced by this function.  Each image must have a purely
        affine transformation with no shear.

    renderer : RendererBase instance

    magnification : float
        The additional magnification to apply for the renderer in use.

    Returns
    -------
    tuple : image, offset_x, offset_y
        Returns the tuple:

        - image: A numpy array of the same type as the input images.

        - offset_x, offset_y: The offset of the image (left, bottom)
          in the output figure.
    

## _draw_list_compositing_images {doc}

    Draw a sorted list of artists, compositing images into a single
    image where possible.

    For internal matplotlib use only: It is here to reduce duplication
    between `Figure.draw` and `Axes.draw`, but otherwise should not be
    generally useful.
    

## _draw_list_compositing_images#assign:not_composite {lead}
override the renderer default if suppressComposite is not None

## _draw_list_compositing_images#if:not_composite or not has_images/else/assign:image_group {lead}
Composite any adjacent images together

## _rgb_to_rgba {doc}

    Convert an RGB image to RGBA, as required by the image resample C++
    extension.
    

## _ImageBase.__init__ {doc}

        interpolation and cmap default to their rc settings

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        extent is data axes (left, right, bottom, top) for making image plots
        registered with data plots.  Default is to label the pixel
        centers with the zero-based row and column indices.

        Additional kwargs are matplotlib.artist properties

        

## _ImageBase.__getstate__#assign:state['_imcache'] {lead}
We can't pickle the C Image cached object.

## _ImageBase.get_size {doc}
Get the numrows, numcols of the input image

## _ImageBase.set_alpha {doc}

        Set the alpha value used for blending - not supported on all backends.

        Parameters
        ----------
        alpha : float
        

## _ImageBase.changed {doc}

        Call this whenever the mappable is changed so observers can
        update state
        

## _ImageBase._make_image {doc}

        Normalize, rescale, and colormap the image *A* from the given *in_bbox*
        (in data space), to the given *out_bbox* (in pixel space) clipped to
        the given *clip_bbox* (also in pixel space), and magnified by the
        *magnification* factor.

        *A* may be a greyscale image (M, N) with a dtype of float32, float64,
        float128, uint16 or uint8, or an (M, N, 4) RGBA image with a dtype of
        float32, float64, float128, or uint8.

        If *unsampled* is True, the image will not be scaled, but an
        appropriate affine transformation will be returned instead.

        If *round_to_pixel_border* is True, the output image size will be
        rounded to the nearest pixel boundary.  This makes the images align
        correctly with the axes.  It should not be used if exact scaling is
        needed, such as for `FigureImage`.

        Returns
        -------
        image : (M, N, 4) uint8 array
            The RGBA image, resampled unless *unsampled* is True.
        x, y : float
            The upper left corner where the image should be drawn, in pixel
            space.
        trans : Affine2D
            The affine transformation from image to pixel space.
        

## _ImageBase._make_image#if:self.origin == 'upper'/assign:t0 {lead}
Flip the input image using a transform.  This avoids the
problem with flipping the array, which results in a copy
when it is converted to contiguous in the C wrapper

## _ImageBase._make_image#if:t.is_affine and round_to_pixel_border and (out_width_base % 1.0 != 0.0 or out_height_base % 1.0 != 0.0) {lead}
So that the image is aligned with the edge of the axes, we want
to round up the output width to the next integer.  This also
means scaling the transform just slightly to account for the
extra subpixel.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:inp_dtype {lead~1}
if we are a 2D array, then we are running through the
norm + colormap transformation.  However, in general the
input data is not going to match the size on the screen so we
have to resample to the correct number of pixels
need to

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:inp_dtype {lead~2}
TODO slice input array first

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:a_min is np.ma.masked {lead}
figure out the type we should scale to.  For floats,
leave as is.  For integers cast to an appropriate-sized
float.  Small integers get smaller floats in an attempt
to keep the memory footprint reasonable.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:a_min is np.ma.masked/assign:a_min, a_max {lead}
all masked, so values don't matter

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:inp_dtype.kind == 'f'/if:A.dtype not in (np.float32, np.float16) {lead}
Cast to float64

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:inp_dtype.kind == 'f'/else/assign:da {lead}
probably an integer of some type.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:inp_dtype.kind == 'f'/else/if:da > 1e8/assign:scaled_dtype {lead}
give more breathing room if a big dynamic range

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:A_scaled~1 {lead}
scale the input data to [.1, .9].  The Agg
interpolators clip to [0, 1] internally, use a
smaller input scale to identify which of the
interpolated points need to be should be flagged as
over / under.
This may introduce numeric instabilities in very broadly
scaled data

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/call:self.norm.autoscale_None {lead}
clip scaled data around norm if necessary.
This is necessary for big numbers at the edge of
float64's ability to represent changes.  Applying
a norm first would be good, but ruins the interpolation
of over numbers.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:a_min~2 {lead}
a_min and a_max might be ndarray subclasses so use
item to avoid errors

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/call:_image.resample~1 {lead}
resample the input data to the correct resolution and shape

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/del:A_scaled {lead}
we are done with A_scaled now, remove from namespace
to be sure!

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:A_resampled~2 {lead}
un-scale the resampled data to approximately the
original range things that interpolated to above /
below the original min/max will still be above /
below, but possibly clipped in the case of higher order
interpolation + drastically changing data.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:isinstance(self.norm, mcolors.NoNorm) {lead}
if using NoNorm, cast back to the original datatype

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/if:A.mask.shape == A.shape/assign:mask[:] {lead}
this is the case of a nontrivial mask

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:out_mask~1 {lead}
we always have to interpolate the mask to account for
non-affine transformations

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/del:mask {lead}
we are done with the mask, delete from namespace to be sure!

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/del:mask {post}
Agg updates the out_mask in place.  If the pixel has
no image data it will not be updated (and still be 0
as we initialized it), if input data that would go
into that output pixel than it will be `nan`, if all
the input data for a pixel is good it will be 1, and
if there is _some_ good data in that output pixel it
will be between [0, 1] (such as a rotated image).

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/assign:output {lead}
mask and run through the norm

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/else/if:A.shape[2] == 3 {lead}
Always convert to RGBA, even if only RGB input

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/else/assign:alpha_channel {lead}
resample alpha channel

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/else/assign:A {lead}
resample rgb channels

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~1/else/assign:output[..., 3] {lead}
recombine rgb and alpha channels

## _ImageBase._make_image#if:not unsampled/assign:output {lead}
at this point output is either a 2D array of normed data
(of int or float)
or an RGBA array of re-sampled input

## _ImageBase._make_image#if:not unsampled/assign:output/arg:output {post}
output is now a correctly sized RGBA array of uint8

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2~2 {lead}
Apply alpha *after* if the input was greyscale without a mask

## _ImageBase._make_image#if:not unsampled/else/assign:subset {lead}
Subset the input image to only the part that will be
displayed

## _ImageBase.make_image {doc}

        Normalize, rescale, and colormap this image's data for rendering using
        *renderer*, with the given *magnification*.

        If *unsampled* is True, the image will not be scaled, but an
        appropriate affine transformation will be returned instead.

        Returns
        -------
        image : (M, N, 4) uint8 array
            The RGBA image, resampled unless *unsampled* is True.
        x, y : float
            The upper left corner where the image should be drawn, in pixel
            space.
        trans : Affine2D
            The affine transformation from image to pixel space.
        

## _ImageBase._draw_unsampled_image {doc}

        draw unsampled image. The renderer should support a draw_image method
        with scale parameter.
        

## _ImageBase._check_unsampled_image {doc}

        return True if the image is better to be drawn unsampled.
        The derived class needs to override it.
        

## _ImageBase.draw#if:not self.get_visible() {lead}
if not visible, declare victory and return

## _ImageBase.draw#if:self.get_array().size == 0 {lead}
for empty images, there is nothing to draw!

## _ImageBase.draw#assign:gc {lead}
actually render the image.

## _ImageBase.contains {doc}

        Test whether the mouse event occurred within the image.
        

## _ImageBase.contains#if:self.axes is not mouseevent.inaxes {lead}
1) This doesn't work for figimage; but figimage also needs a fix
   below (as the check cannot use x/ydata and extents).
2) As long as the check below uses x/ydata, we need to test axes
   identity instead of `self.axes.contains(event)` because even if
   axes overlap, x/ydata is only valid for event.inaxes anyways.

## _ImageBase.contains#assign:x, y {lead}
TODO: make sure this is consistent with patch and patch
collection on nonlinear transformed coordinates.
TODO: consider returning image coordinates (shouldn't
be too difficult given that the image is rectilinear

## _ImageBase.write_png {doc}
Write the image to png file with fname

## _ImageBase.set_data {doc}

        Set the image array.

        Note that this function does *not* update the normalization used.

        Parameters
        ----------
        A : array-like or `PIL.Image.Image`
        

## _ImageBase.set_data#try/else/if:isinstance(A, Image.Image)/assign:A/arg:A {trail}
Needed e.g. to apply png palette.

## _ImageBase.set_data#if:self._A.ndim == 3/assign:high {lead}
If the input data has values outside the valid range (after
normalisation), we issue a warning and then clip X to the bounds
- otherwise casting wraps extreme values, hiding outliers and
making reliable interpretation impossible.

## _ImageBase.set_data#if:self._A.ndim == 3/if:self._A.dtype != np.uint8 and np.issubdtype(self._A.dtype, np.integer) {lead}
Cast unsupported integer types to uint8

## _ImageBase.set_array {doc}

        Retained for backwards compatibility - use set_data instead.

        Parameters
        ----------
        A : array-like
        

## _ImageBase.set_array#call:self.set_data {lead}
This also needs to be here to override the inherited
cm.ScalarMappable.set_array method so it is not invoked by mistake.

## _ImageBase.get_interpolation {doc}

        Return the interpolation method the image uses when resizing.

        One of 'nearest', 'bilinear', 'bicubic', 'spline16', 'spline36',
        'hanning', 'hamming', 'hermite', 'kaiser', 'quadric', 'catrom',
        'gaussian', 'bessel', 'mitchell', 'sinc', 'lanczos', or 'none'.

        

## _ImageBase.set_interpolation {doc}

        Set the interpolation method the image uses when resizing.

        if None, use a value from rc setting. If 'none', the image is
        shown as is without interpolating. 'none' is only supported in
        agg, ps and pdf backends and will fall back to 'nearest' mode
        for other backends.

        Parameters
        ----------
        s : {'nearest', 'bilinear', 'bicubic', 'spline16', 'spline36', \
'hanning', 'hamming', 'hermite', 'kaiser', 'quadric', 'catrom', 'gaussian', \
'bessel', 'mitchell', 'sinc', 'lanczos', 'none'}

        

## _ImageBase.can_composite {doc}
Return whether the image can be composited with its neighbors.

## _ImageBase.set_resample {doc}

        Set whether image resampling is used.

        Parameters
        ----------
        v : bool or None
            If None, use :rc:`image.resample` = True.
        

## _ImageBase.get_resample {doc}
Return whether image resampling is used.

## _ImageBase.set_filternorm {doc}

        Set whether the resize filter normalizes the weights.

        See help for `~.Axes.imshow`.

        Parameters
        ----------
        filternorm : bool
        

## _ImageBase.get_filternorm {doc}
Return whether the resize filter normalizes the weights.

## _ImageBase.set_filterrad {doc}

        Set the resize filter radius only applicable to some
        interpolation schemes -- see help for imshow

        Parameters
        ----------
        filterrad : positive float
        

## _ImageBase.get_filterrad {doc}
Return the filterrad setting.

## AxesImage.__init__ {doc}

        interpolation and cmap default to their rc settings

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        extent is data axes (left, right, bottom, top) for making image plots
        registered with data plots.  Default is to label the pixel
        centers with the zero-based row and column indices.

        Additional kwargs are matplotlib.artist properties

        

## AxesImage.make_image#assign:trans {lead}
docstring inherited

## AxesImage.make_image#assign:x1, x2, y1, y2 {lead}
image is created in the canvas coordinate.

## AxesImage._check_unsampled_image {doc}

        Return whether the image would be better drawn unsampled.
        

## AxesImage.set_extent {doc}

        extent is data axes (left, right, bottom, top) for making image plots

        This updates ax.dataLim, and, if autoscaling, sets viewLim
        to tightly fit the image, regardless of dataLim.  Autoscaling
        state is not changed, so following this with ax.autoscale_view
        will redo the autoscaling in accord with dataLim.
        

## AxesImage.get_extent {doc}
Get the image extent: left, right, bottom, top

## AxesImage.get_cursor_data {doc}

        Return the image value at the event position or *None* if the event is
        outside the image.

        See Also
        --------
        matplotlib.artist.Artist.get_cursor_data
        

## AxesImage.get_cursor_data#if:not (0 <= i < arr.shape[0]) or not (0 <= j < arr.shape[1]) {lead}
Clip the coordinates at array bounds

## NonUniformImage.__init__ {doc}

        kwargs are identical to those for AxesImage, except
        that 'nearest' and 'bilinear' are the only supported 'interpolation'
        options.
        

## NonUniformImage._check_unsampled_image {doc}

        return False. Do not use unsampled image.
        

## NonUniformImage.make_image#if:self._A is None {lead}
docstring inherited

## NonUniformImage.set_data {doc}

        Set the grid for the pixel centers, and the pixel values.

          *x* and *y* are monotonic 1-D ndarrays of lengths N and M,
             respectively, specifying pixel centers

          *A* is an (M,N) ndarray or masked array of values to be
            colormapped, or a (M,N,3) RGB array, or a (M,N,4) RGBA
            array.
        

## NonUniformImage.set_interpolation {doc}

        Parameters
        ----------
        s : str, None
            Either 'nearest', 'bilinear', or ``None``.
        

## PcolorImage {doc}

    Make a pcolor-style plot with an irregular rectangular grid.

    This uses a variation of the original irregular image code,
    and it is used by pcolorfast for the corresponding grid type.
    

## PcolorImage.__init__ {doc}

        cmap defaults to its rc setting

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        Additional kwargs are matplotlib.artist properties
        

## PcolorImage.make_image#if:self._A is None {lead}
docstring inherited

## PcolorImage.make_image#assign:width~2 {lead}
The extra cast-to-int is only needed for python2

## PcolorImage.set_data {doc}

        Set the grid for the rectangle boundaries, and the data values.

          *x* and *y* are monotonic 1-D ndarrays of lengths N+1 and M+1,
             respectively, specifying rectangle boundaries.  If None,
             they will be created as uniform arrays from 0 through N
             and 0 through M, respectively.

          *A* is an (M,N) ndarray or masked array of values to be
            colormapped, or a (M,N,3) RGB array, or a (M,N,4) RGBA
            array.

        

## PcolorImage.set_data#if:x[-1] < x[0] {lead}
For efficient cursor readout, ensure x and y are increasing.

## PcolorImage.get_cursor_data#assign:x, y {lead}
docstring inherited

## FigureImage.__init__ {doc}

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        kwargs are an optional list of Artist keyword args
        

## FigureImage.get_extent {doc}
Get the image extent: left, right, bottom, top

## FigureImage.make_image#assign:fac {lead}
docstring inherited

## FigureImage.make_image#assign:bbox {lead}
fac here is to account for pdf, eps, svg backends where
figure.dpi is set to 72.  This means we need to scale the
image (using magnification) and offset it appropriately.

## FigureImage.set_data {doc}
Set the image array.

## BboxImage {doc}
The Image class whose size is determined by the given bbox.

## BboxImage.__init__ {doc}

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        kwargs are an optional list of Artist keyword args
        

## BboxImage.contains {doc}
Test whether the mouse event occurred within the image.

## BboxImage.contains#if:not self.get_visible() {trail}
or self.get_figure()._renderer is None:

## BboxImage.make_image#assign:width, height {lead}
docstring inherited

## imread {doc}

    Read an image from a file into an array.

    Parameters
    ----------
    fname : str or file-like
        The image file to read. This can be a filename, a URL or a Python
        file-like object opened in read-binary mode.
    format : str, optional
        The image file format assumed for reading the data. If not
        given, the format is deduced from the filename.  If nothing can
        be deduced, PNG is tried.

    Returns
    -------
    imagedata : :class:`numpy.array`
        The image data. The returned array has shape

        - (M, N) for grayscale images.
        - (M, N, 3) for RGB images.
        - (M, N, 4) for RGBA images.

    Notes
    -----
    Matplotlib can only read PNGs natively. Further image formats are
    supported via the optional dependency on Pillow. Note, URL strings
    are not compatible with Pillow. Check the `Pillow documentation`_
    for more information.

    .. _Pillow documentation: http://pillow.readthedocs.io/en/latest/
    

## imread#if:format is None/if:isinstance(fname, str)/if:len(parsed.scheme) > 1 {lead}
If the string is a URL, assume png

## imread#if:ext not in handlers {trail}
Try to load the image with PIL.

## imread#if:isinstance(fname, str) {lead}
To handle Unicode filenames, we pass a file object to the PNG
reader extension, since Python handles them quite well, but it's
tricky in C.

## imread#if:isinstance(fname, str)/if:len(parsed.scheme) > 1 {lead}
If fname is a URL, download the data

## imsave {doc}

    Save an array as an image file.

    Parameters
    ----------
    fname : str or PathLike file-like
        A path or a Python file-like object to store the image in.
        If *format* is not set, then the output format is inferred from the
        extension of *fname*, if any, and from :rc:`savefig.format` otherwise.
        If *format* is set, it determines the output format.
    arr : array-like
        The image data. The shape can be one of
        MxN (luminance), MxNx3 (RGB) or MxNx4 (RGBA).
    vmin, vmax : scalar, optional
        *vmin* and *vmax* set the color scaling for the image by fixing the
        values that map to the colormap color limits. If either *vmin*
        or *vmax* is None, that limit is determined from the *arr*
        min/max value.
    cmap : str or `~matplotlib.colors.Colormap`, optional
        A Colormap instance or registered colormap name. The colormap
        maps scalar data to colors. It is ignored for RGB(A) data.
        Defaults to :rc:`image.cmap` ('viridis').
    format : str, optional
        The file format, e.g. 'png', 'pdf', 'svg', ...  The behavior when this
        is unset is documented under *fname*.
    origin : {'upper', 'lower'}, optional
        Indicates whether the ``(0, 0)`` index of the array is in the upper
        left or lower left corner of the axes.  Defaults to :rc:`image.origin`
        ('upper').
    dpi : int
        The DPI to store in the metadata of the file.  This does not affect the
        resolution of the output image.
    

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/assign:fig {lead}
Vector formats that are not handled by PIL.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/assign:sm {lead}
Don't bother creating an image; this avoids rounding errors on the
size when dividing and then multiplying by dpi.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:format == "png"/else/if:format in ["jpg", "jpeg"]/assign:format {trail}
Pillow doesn't recognize "jpg".

## pil_to_array {doc}
Load a `PIL image`_ and return it as a numpy array.

    .. _PIL image: https://pillow.readthedocs.io/en/latest/reference/Image.html

    Returns
    -------
    numpy.array

        The array shape depends on the image type:

        - (M, N) for grayscale images.
        - (M, N, 3) for RGB images.
        - (M, N, 4) for RGBA images.

    

## pil_to_array#if:pilImage.mode in ['RGBA', 'RGBX', 'RGB', 'L']/return {lead}
return MxNx4 RGBA, MxNx3 RBA, or MxN luminance array

## pil_to_array#if:pilImage.mode in ['RGBA', 'RGBX', 'RGB', 'L']/elif:pilImage.mode.startswith('I;16')/assign:raw {lead}
return MxN luminance array of uint16

## pil_to_array#if:pilImage.mode in ['RGBA', 'RGBX', 'RGB', 'L']/else {trail}
try to convert to an rgba image

## pil_to_array#if:pilImage.mode in ['RGBA', 'RGBX', 'RGB', 'L']/else/return/arg:pilImage {trail}
return MxNx4 RGBA array

## thumbnail {doc}

    Make a thumbnail of image in *infile* with output filename *thumbfile*.

    See :doc:`/gallery/misc/image_thumbnail_sgskip`.

    Parameters
    ----------
    infile : str or file-like
        The image file -- must be PNG, or Pillow-readable if you have Pillow_
        installed.

        .. _Pillow: http://python-pillow.org/

    thumbfile : str or file-like
        The thumbnail filename.

    scale : float, optional
        The scale factor for the thumbnail.

    interpolation : str, optional
        The interpolation scheme used in the resampling. See the
        *interpolation* parameter of `~.Axes.imshow` for possible values.

    preview : bool, optional
        If True, the default backend (presumably a user interface
        backend) will be used which will cause a figure to be raised if
        `~matplotlib.pyplot.show` is called.  If it is False, the figure is
        created using `FigureCanvasBase` and the drawing backend is selected
        as `~matplotlib.figure.savefig` would normally do.

    Returns
    -------
    figure : `~.figure.Figure`
        The figure instance containing the thumbnail.
    

## thumbnail#assign:dpi {lead}
This doesn't really matter (it cancels in the end) but the API needs it.

## thumbnail#if:preview/import:matplotlib.pyplot {lead}
Let the UI backend do everything.
