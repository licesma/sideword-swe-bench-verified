---
style: numpy
---

## <module> {doc}

The image module supports basic image loading, rescaling and display
operations.


## <module>#import:matplotlib~3 {lead}
For clarity, names from _image are given explicitly in this module

## <module>#import:matplotlib._image {lead}
For user convenience, the names from _image are also imported into
the image namespace

## _interpd_ {lead}
map interpolation strings to module constants

## _interpd_#key:antialiased {trail}
this will use nearest or Hanning...

## _interpd_#key:none {trail}
fall back to nearest when not supported

## composite_images {doc}

    Composite a number of RGBA images into one.  The images are
    composited in the order in which they appear in the *images* list.

    Parameters
    ----------
    images : list of Images
        Each must have a `make_image` method.  For each image,
        `can_composite` should return `True`, though this is not
        enforced by this function.  Each image must have a purely
        affine transformation with no shear.

    renderer : `.RendererBase`

    magnification : float, default: 1
        The additional magnification to apply for the renderer in use.

    Returns
    -------
    image : uint8 array (M, N, 4)
        The composited RGBA image.
    offset_x, offset_y : float
        The (left, bottom) offset where the composited image should be placed
        in the output figure.
    

## _draw_list_compositing_images {doc}

    Draw a sorted list of artists, compositing images into a single
    image where possible.

    For internal Matplotlib use only: It is here to reduce duplication
    between `Figure.draw` and `Axes.draw`, but otherwise should not be
    generally useful.
    

## _draw_list_compositing_images#assign:not_composite {lead}
override the renderer default if suppressComposite is not None

## _draw_list_compositing_images#if:not_composite or not has_images/else/assign:image_group {lead}
Composite any adjacent images together

## _resample {doc}

    Convenience wrapper around `._image.resample` to resample *data* to
    *out_shape* (with a third dimension if *data* is RGBA) that takes care of
    allocating the output array and fetching the relevant properties from the
    Image object *image_obj*.
    

## _resample#assign:msg {lead}
AGG can only handle coordinates smaller than 24-bit signed integers,
so raise errors if the input data is larger than _image.resample can
handle.

## _resample#assign:interpolation {lead}
decide if we need to apply anti-aliasing if the data is upsampled:
compare the number of displayed pixels to the number of
the data pixels.

## _resample#if:interpolation == 'antialiased'/assign:pos {lead}
don't antialias if upsampling by an integer number or
if zooming in more than a factor of 3

## _resample#assign:out/arg:out_shape + data.shape[2:] {trail}
2D->2D, 3D->3D.

## _rgb_to_rgba {doc}

    Convert an RGB image to RGBA, as required by the image resample C++
    extension.
    

## _ImageBase {doc}

    Base class for images.

    interpolation and cmap default to their rc settings

    cmap is a colors.Colormap instance
    norm is a colors.Normalize instance to map luminance to 0-1

    extent is data axes (left, right, bottom, top) for making image plots
    registered with data plots.  Default is to label the pixel
    centers with the zero-based row and column indices.

    Additional kwargs are matplotlib.artist properties
    

## _ImageBase.__getstate__#return {lead}
Save some space on the pickle by not saving the cache.

## _ImageBase.get_size {doc}
Return the size of the image as tuple (numrows, numcols).

## _ImageBase.set_alpha {doc}

        Set the alpha value used for blending - not supported on all backends.

        Parameters
        ----------
        alpha : float or 2D array-like or None
        

## _ImageBase._get_scalar_alpha {doc}

        Get a scalar alpha value to be applied to the artist as a whole.

        If the alpha value is a matrix, the method returns 1.0 because pixels
        have individual alpha values (see `~._ImageBase._make_image` for
        details). If the alpha value is a scalar, the method returns said value
        to be applied to the artist as a whole because pixels do not have
        individual alpha values.
        

## _ImageBase.changed {doc}

        Call this whenever the mappable is changed so observers can update.
        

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
So that the image is aligned with the edge of the axes, we want to
round up the output width to the next integer.  This also means
scaling the transform slightly to account for the extra subpixel.

## _ImageBase._make_image#if:not unsampled/if:not (A.ndim == 2 or A.ndim == 3 and A.shape[-1] in (3, 4))/raise:ValueError {post}
if we are a 2D array, then we are running through the
norm + colormap transformation.  However, in general the
input data is not going to match the size on the screen so we
have to resample to the correct number of pixels

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:a_min~1 {lead}
TODO slice input array first

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:a_min is np.ma.masked {trail}
All masked; values don't matter.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:A.dtype.kind == 'f' {trail}
Float dtype: scale to same dtype.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:A.dtype.kind == 'f'/else {trail}
Int dtype, likely.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:A.dtype.kind == 'f'/else/assign:da {lead}
Scale to appropriately sized float: use float32 if the
dynamic range is small, to limit the memory footprint.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:A_scaled~1 {lead~1}
Scale the input data to [.1, .9].  The Agg interpolators clip
to [0, 1] internally, and we use a smaller input scale to
identify the interpolated points that need to be flagged as
over/under.  This may introduce numeric instabilities in very
broadly scaled data.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:A_scaled~1 {lead~2}
Always copy, and don't allow array subtypes.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/call:self.norm.autoscale_None {lead}
Clip scaled data around norm if necessary.  This is necessary
for big numbers at the edge of float64's ability to represent
changes.  Applying a norm first would be good, but ruins the
interpolation of over numbers.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:offset {lead}
Rescale the raw data to [offset, 1-offset] so that the
resampling code will run cleanly.  Using dyadic numbers here
could reduce the error, but would not fully eliminate it and
breaks a number of tests (due to the slightly different
error bouncing some pixels across a boundary in the (very
quantized) colormapping step).

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:vmin, vmax {lead}
Run vmin/vmax through the same rescaling as the raw data;
otherwise, data values close or equal to the boundaries can
end up on the wrong side due to floating point error.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:a_min~2 {lead}
.item() handles a_min/a_max being ndarray subclasses.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:A_resampled~1 {lead}
resample the input data to the correct resolution and shape

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/del:A_scaled {trail}
Make sure we don't use A_scaled anymore!

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:A_resampled~2 {lead}
Un-scale the resampled data to approximately the original
range. Things that interpolated to outside the original range
will still be outside, but possibly clipped in the case of
higher order interpolation + drastically changing data.

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:isinstance(self.norm, mcolors.NoNorm) {lead}
if using NoNorm, cast back to the original datatype

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:mask {lead}
nontrivial mask

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:out_alpha {lead}
we always have to interpolate the mask to account for
non-affine transformations

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/del:mask {trail}
Make sure we don't use mask anymore!

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:out_mask {lead}
Agg updates out_alpha in place.  If the pixel has no image
data it will not be updated (and still be 0 as we initialized
it), if input data that would go into that output pixel than
it will be `nan`, if all the input data for a pixel is good
it will be 1, and if there is _some_ good data in that output
pixel it will be between [0, 1] (such as a rotated image).

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:alpha {lead}
Apply the pixel-by-pixel alpha values if present

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:resampled_masked {lead}
mask and run through the norm

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/assign:s_vmin, s_vmax {lead}
we have re-set the vmin/vmax to account for small errors
that may have moved input values in/out of range

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/if:isinstance(self.norm, mcolors.LogNorm) and s_vmin <= 0/assign:s_vmin {lead}
Don't give 0 or negative values to LogNorm

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/with:self.norm.callbacks.blocked(), cbook._setattr_cm(self.norm, vmin=s_vmin, vmax=s_vmax) {lead}
Block the norm from sending an update signal during the
temporary vmin/vmax change

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/else/if:A.ndim == 2 {trail}
_interpolation_stage == 'rgba'

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/else/assign:output_alpha {lead}
resample alpha channel

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/else/assign:output {lead}
resample rgb channels

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 and self._interpolation_stage != 'rgba'/else/assign:output[..., 3] {trail}
recombine rgb and alpha

## _ImageBase._make_image#if:not unsampled/assign:output {lead}
output is now either a 2D array of normed (int or float) data
or an RGBA array of re-sampled input

## _ImageBase._make_image#if:not unsampled/assign:output/arg:output {post}
output is now a correctly sized RGBA array of uint8

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2 {lead}
Apply alpha *after* if the input was greyscale without a mask

## _ImageBase._make_image#if:not unsampled/if:A.ndim == 2/assign:alpha_channel[:] {lead}
Assignment will cast to uint8.

## _ImageBase._make_image#if:not unsampled/else/assign:subset {lead}
Subset the input image to only the part that will be displayed.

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
        

## _ImageBase._check_unsampled_image {doc}

        Return whether the image is better to be drawn unsampled.

        The derived class needs to override it.
        

## _ImageBase.draw#if:not self.get_visible() {lead}
if not visible, declare victory and return

## _ImageBase.draw#if:self.get_array().size == 0 {lead}
for empty images, there is nothing to draw!

## _ImageBase.draw#assign:gc {lead}
actually render the image.

## _ImageBase.draw#if:renderer.option_scale_image() and self._check_unsampled_image() and self.get_transform().is_affine {lead}
Renderer supports transform kwarg.

## _ImageBase.contains {doc}
Test whether the mouse event occurred within the image.

## _ImageBase.contains#if:self.axes is not mouseevent.inaxes {lead}
1) This doesn't work for figimage; but figimage also needs a fix
   below (as the check cannot use x/ydata and extents).
2) As long as the check below uses x/ydata, we need to test axes
   identity instead of `self.axes.contains(event)` because even if
   axes overlap, x/ydata is only valid for event.inaxes anyways.

## _ImageBase.contains#assign:trans {lead}
TODO: make sure this is consistent with patch and patch
collection on nonlinear transformed coordinates.
TODO: consider returning image coordinates (shouldn't
be too difficult given that the image is rectilinear

## _ImageBase.write_png {doc}
Write the image to png file *fname*.

## _ImageBase.set_data {doc}

        Set the image array.

        Note that this function does *not* update the normalization used.

        Parameters
        ----------
        A : array-like or `PIL.Image.Image`
        

## _ImageBase.set_data#if:isinstance(A, PIL.Image.Image)/assign:A/arg:A {trail}
Needed e.g. to apply png palette.

## _ImageBase.set_data#if:self._A.ndim == 3 and self._A.shape[-1] == 1/assign:self._A {lead}
If just one dimension assume scalar and apply colormap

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

        One of 'antialiased', 'nearest', 'bilinear', 'bicubic', 'spline16',
        'spline36', 'hanning', 'hamming', 'hermite', 'kaiser', 'quadric',
        'catrom', 'gaussian', 'bessel', 'mitchell', 'sinc', 'lanczos',
        or 'none'.
        

## _ImageBase.set_interpolation {doc}

        Set the interpolation method the image uses when resizing.

        If None, use :rc:`image.interpolation`. If 'none', the image is
        shown as is without interpolating. 'none' is only supported in
        agg, ps and pdf backends and will fall back to 'nearest' mode
        for other backends.

        Parameters
        ----------
        s : {'antialiased', 'nearest', 'bilinear', 'bicubic', 'spline16', \
'spline36', 'hanning', 'hamming', 'hermite', 'kaiser', 'quadric', 'catrom', \
'gaussian', 'bessel', 'mitchell', 'sinc', 'lanczos', 'none'} or None
        

## _ImageBase.set_interpolation_stage {doc}

        Set when interpolation happens during the transform to RGBA.

        Parameters
        ----------
        s : {'data', 'rgba'} or None
            Whether to apply up/downsampling interpolation in data or rgba
            space.
        

## _ImageBase.set_interpolation_stage#if:s is None/assign:s {trail}
placeholder for maybe having rcParam

## _ImageBase.can_composite {doc}
Return whether the image can be composited with its neighbors.

## _ImageBase.set_resample {doc}

        Set whether image resampling is used.

        Parameters
        ----------
        v : bool or None
            If None, use :rc:`image.resample`.
        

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

## AxesImage {doc}

    An image attached to an Axes.

    Parameters
    ----------
    ax : `~.axes.Axes`
        The axes the image will belong to.
    cmap : str or `~matplotlib.colors.Colormap`, default: :rc:`image.cmap`
        The Colormap instance or registered colormap name used to map scalar
        data to colors.
    norm : str or `~matplotlib.colors.Normalize`
        Maps luminance to 0-1.
    interpolation : str, default: :rc:`image.interpolation`
        Supported values are 'none', 'antialiased', 'nearest', 'bilinear',
        'bicubic', 'spline16', 'spline36', 'hanning', 'hamming', 'hermite',
        'kaiser', 'quadric', 'catrom', 'gaussian', 'bessel', 'mitchell',
        'sinc', 'lanczos', 'blackman'.
    interpolation_stage : {'data', 'rgba'}, default: 'data'
        If 'data', interpolation
        is carried out on the data provided by the user.  If 'rgba', the
        interpolation is carried out after the colormapping has been
        applied (visual interpolation).
    origin : {'upper', 'lower'}, default: :rc:`image.origin`
        Place the [0, 0] index of the array in the upper left or lower left
        corner of the axes. The convention 'upper' is typically used for
        matrices and images.
    extent : tuple, optional
        The data axes (left, right, bottom, top) for making image plots
        registered with data plots.  Default is to label the pixel
        centers with the zero-based row and column indices.
    filternorm : bool, default: True
        A parameter for the antigrain image resize filter
        (see the antigrain documentation).
        If filternorm is set, the filter normalizes integer values and corrects
        the rounding errors. It doesn't do anything with the source floating
        point values, it corrects only integers according to the rule of 1.0
        which means that any sum of pixel weights must be equal to 1.0. So,
        the filter function must produce a graph of the proper shape.
    filterrad : float > 0, default: 4
        The filter radius for filters that have a radius parameter, i.e. when
        interpolation is one of: 'sinc', 'lanczos' or 'blackman'.
    resample : bool, default: False
        When True, use a full resampling method. When False, only resample when
        the output image is larger than the input image.
    **kwargs : `.Artist` properties
    

## AxesImage.make_image#assign:trans {lead}
docstring inherited

## AxesImage.make_image#assign:x1, x2, y1, y2 {lead}
image is created in the canvas coordinate.

## AxesImage._check_unsampled_image {doc}
Return whether the image would be better drawn unsampled.

## AxesImage.set_extent {doc}

        Set the image extent.

        Parameters
        ----------
        extent : 4-tuple of float
            The position and size of the image as tuple
            ``(left, right, bottom, top)`` in data coordinates.
        **kwargs
            Other parameters from which unit info (i.e., the *xunits*,
            *yunits*, *zunits* (for 3D axes), *runits* and *thetaunits* (for
            polar axes) entries are applied, if present.

        Notes
        -----
        This updates ``ax.dataLim``, and, if autoscaling, sets ``ax.viewLim``
        to tightly fit the image, regardless of ``dataLim``.  Autoscaling
        state is not changed, so following this with ``ax.autoscale_view()``
        will redo the autoscaling in accord with ``dataLim``.
        

## AxesImage.get_extent {doc}
Return the image extent as tuple (left, right, bottom, top).

## AxesImage.get_cursor_data {doc}

        Return the image value at the event position or *None* if the event is
        outside the image.

        See Also
        --------
        matplotlib.artist.Artist.get_cursor_data
        

## AxesImage.get_cursor_data#if:not (0 <= i < arr.shape[0]) or not (0 <= j < arr.shape[1]) {lead}
Clip the coordinates at array bounds

## NonUniformImage.mouseover {trail}
This class still needs its own get_cursor_data impl.

## NonUniformImage.__init__ {doc}

        Parameters
        ----------
        interpolation : {'nearest', 'bilinear'}, default: 'nearest'

        **kwargs
            All other keyword arguments are identical to those of `.AxesImage`.
        

## NonUniformImage._check_unsampled_image {doc}
Return False. Do not use unsampled image.

## NonUniformImage.make_image#if:self._A is None {lead}
docstring inherited

## NonUniformImage.make_image#if:self._interpolation == "nearest"/assign:im {lead}
The following is equal to `A[y_int[:, None], x_int[None, :]]`,
but many times faster.  Both casting to uint32 (to have an
effectively 1D array) and manual index flattening matter.

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else {trail}
self._interpolation == "bilinear"

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else/assign:x_int {lead}
Use np.interp to compute x_int/x_float has similar speed.

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else/assign:x_frac/arg:np.divide(x_pix - self._Ax[x_int], np.diff(self._Ax)[x_int], dtype=np.float32)/arg:dtype {trail}
Downcasting helps with speed.

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else/for:chan in range(4)/assign:ac/item::~1 {trail}
reshape(-1) avoids a copy.

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else/for:chan in range(4)/assign:buf~1 {lead}
Shifting the buffer start (`ac[offset:]`) avoids an array
addition (`ac[idx_int + offset]`).

## NonUniformImage.make_image#if:self._interpolation == "nearest"/else/for:chan in range(4)/assign:im[:, :, chan] {trail}
Implicitly casts to uint8.

## NonUniformImage.set_data {doc}

        Set the grid for the pixel centers, and the pixel values.

        Parameters
        ----------
        x, y : 1D array-like
            Monotonic arrays of shapes (N,) and (M,), respectively, specifying
            pixel centers.
        A : array-like
            (M, N) `~numpy.ndarray` or masked array of values to be
            colormapped, or (M, N, 3) RGB array, or (M, N, 4) RGBA array.
        

## NonUniformImage.set_interpolation {doc}

        Parameters
        ----------
        s : {'nearest', 'bilinear'} or None
            If None, use :rc:`image.interpolation`.
        

## PcolorImage {doc}

    Make a pcolor-style plot with an irregular rectangular grid.

    This uses a variation of the original irregular image code,
    and it is used by pcolorfast for the corresponding grid type.
    

## PcolorImage.__init__ {doc}

        Parameters
        ----------
        ax : `~.axes.Axes`
            The axes the image will belong to.
        x, y : 1D array-like, optional
            Monotonic arrays of length N+1 and M+1, respectively, specifying
            rectangle boundaries.  If not given, will default to
            ``range(N + 1)`` and ``range(M + 1)``, respectively.
        A : array-like
            The data to be color-coded. The interpretation depends on the
            shape:

            - (M, N) `~numpy.ndarray` or masked array: values to be colormapped
            - (M, N, 3): RGB array
            - (M, N, 4): RGBA array

        cmap : str or `~matplotlib.colors.Colormap`, default: :rc:`image.cmap`
            The Colormap instance or registered colormap name used to map
            scalar data to colors.
        norm : str or `~matplotlib.colors.Normalize`
            Maps luminance to 0-1.
        **kwargs : `.Artist` properties
        

## PcolorImage.make_image#if:self._A is None {lead}
docstring inherited

## PcolorImage.make_image#assign:im {lead}
See comment in NonUniformImage.make_image re: performance.

## PcolorImage.set_data {doc}

        Set the grid for the rectangle boundaries, and the data values.

        Parameters
        ----------
        x, y : 1D array-like, optional
            Monotonic arrays of length N+1 and M+1, respectively, specifying
            rectangle boundaries.  If not given, will default to
            ``range(N + 1)`` and ``range(M + 1)``, respectively.
        A : array-like
            The data to be color-coded. The interpretation depends on the
            shape:

            - (M, N) `~numpy.ndarray` or masked array: values to be colormapped
            - (M, N, 3): RGB array
            - (M, N, 4): RGBA array
        

## PcolorImage.set_data#if:x[-1] < x[0] {lead}
For efficient cursor readout, ensure x and y are increasing.

## PcolorImage.get_cursor_data#assign:x, y {lead}
docstring inherited

## FigureImage {doc}
An image attached to a figure.

## FigureImage.__init__ {doc}

        cmap is a colors.Colormap instance
        norm is a colors.Normalize instance to map luminance to 0-1

        kwargs are an optional list of Artist keyword args
        

## FigureImage.get_extent {doc}
Return the image extent as tuple (left, right, bottom, top).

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

    .. note::

        This function exists for historical reasons.  It is recommended to
        use `PIL.Image.open` instead for loading images.

    Parameters
    ----------
    fname : str or file-like
        The image file to read: a filename, a URL or a file-like object opened
        in read-binary mode.

        Passing a URL is deprecated.  Please open the URL
        for reading and pass the result to Pillow, e.g. with
        ``np.array(PIL.Image.open(urllib.request.urlopen(url)))``.
    format : str, optional
        The image file format assumed for reading the data.  The image is
        loaded as a PNG file if *format* is set to "png", if *fname* is a path
        or opened file with a ".png" extension, or if it is a URL.  In all
        other cases, *format* is ignored and the format is auto-detected by
        `PIL.Image.open`.

    Returns
    -------
    `numpy.array`
        The image data. The returned array has shape

        - (M, N) for grayscale images.
        - (M, N, 3) for RGB images.
        - (M, N, 4) for RGBA images.

        PNG images are returned as float arrays (0-1).  All other formats are
        returned as int arrays, with a bit depth determined by the file's
        contents.
    

## imread#import:urllib {lead}
hide imports to speed initial import on systems with slow linkers

## imread#if:format is None/if:isinstance(fname, str)/if:len(parsed.scheme) > 1 {lead}
If the string is a URL (Windows paths appear as if they have a
length-1 scheme), assume png.

## imread#if:format is None/if:isinstance(fname, str)/elif:hasattr(fname, 'geturl') {trail}
Returned by urlopen().

## imread#if:format is None/if:isinstance(fname, str)/elif:hasattr(fname, 'geturl')/assign:ext {lead}
We could try to parse the url's path and use the extension, but
returning png is consistent with the block above.  Note that this
if clause has to come before checking for fname.name as
urlopen("file:///...") also has a name attribute (with the fixed
value "<urllib response>").

## imread#if:isinstance(fname, str) and len(parse.urlparse(fname).scheme) > 1/raise:ValueError {lead}
Pillow doesn't handle URLs directly.

## imsave {doc}

    Colormap and save an array as an image file.

    RGB(A) images are passed through.  Single channel images will be
    colormapped according to *cmap* and *norm*.

    .. note::

       If you want to save a single channel image as gray scale please use an
       image I/O library (such as pillow, tifffile, or imageio) directly.

    Parameters
    ----------
    fname : str or path-like or file-like
        A path or a file-like object to store the image in.
        If *format* is not set, then the output format is inferred from the
        extension of *fname*, if any, and from :rc:`savefig.format` otherwise.
        If *format* is set, it determines the output format.
    arr : array-like
        The image data. The shape can be one of
        MxN (luminance), MxNx3 (RGB) or MxNx4 (RGBA).
    vmin, vmax : float, optional
        *vmin* and *vmax* set the color scaling for the image by fixing the
        values that map to the colormap color limits. If either *vmin*
        or *vmax* is None, that limit is determined from the *arr*
        min/max value.
    cmap : str or `~matplotlib.colors.Colormap`, default: :rc:`image.cmap`
        A Colormap instance or registered colormap name. The colormap
        maps scalar data to colors. It is ignored for RGB(A) data.
    format : str, optional
        The file format, e.g. 'png', 'pdf', 'svg', ...  The behavior when this
        is unset is documented under *fname*.
    origin : {'upper', 'lower'}, default: :rc:`image.origin`
        Indicates whether the ``(0, 0)`` index of the array is in the upper
        left or lower left corner of the axes.
    dpi : float
        The DPI to store in the metadata of the file.  This does not affect the
        resolution of the output image.  Depending on file format, this may be
        rounded to the nearest integer.
    metadata : dict, optional
        Metadata in the image file.  The supported keys depend on the output
        format, see the documentation of the respective backends for more
        information.
    pil_kwargs : dict, optional
        Keyword arguments passed to `PIL.Image.Image.save`.  If the 'pnginfo'
        key is present, it completely overrides *metadata*, including the
        default 'Software' key.
    

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/if:pil_kwargs is not None {lead}
Vector formats that are not handled by PIL.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:origin is None {lead}
Don't bother creating an image; this avoids rounding errors on the
size when dividing and then multiplying by dpi.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:isinstance(arr, memoryview) and arr.format == "B" and arr.ndim == 3 and arr.shape[-1] == 4/assign:rgba {lead}
Such an ``arr`` would also be handled fine by sm.to_rgba below
(after casting with asarray), but it is useful to special-case it
because that's what backend_agg passes, and can be in fact used
as is, saving a few operations.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:pil_kwargs is None/else/assign:pil_kwargs {lead}
we modify this below, so make a copy (don't modify caller's dict)

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:format == "png"/if:"pnginfo" in pil_kwargs {lead}
Only use the metadata kwarg if pnginfo is not set, because the
semantics of duplicate keys in pnginfo is unclear.

## imsave#if:format in ["pdf", "ps", "eps", "svg"]/else/if:format in ["jpg", "jpeg"]/assign:format {trail}
Pillow doesn't recognize "jpg".

## pil_to_array {doc}

    Load a `PIL image`_ and return it as a numpy int array.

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

## _pil_png_to_float_array {doc}
Convert a PIL `PNGImageFile` to a 0-1 float array.

## _pil_png_to_float_array#assign:mode {lead}
Unlike pil_to_array this converts to 0-1 float32s for backcompat with the
old libpng-based loader.
The supported rawmodes are from PIL.PngImagePlugin._MODES.  When
mode == "RGB(A)", the 16-bit raw data has already been coarsened to 8-bit
by Pillow.

## _pil_png_to_float_array#if:rawmode == "1" {trail}
Grayscale.

## _pil_png_to_float_array#if:rawmode == "L;2" {trail}
Grayscale.

## _pil_png_to_float_array#if:rawmode == "L;4" {trail}
Grayscale.

## _pil_png_to_float_array#if:rawmode == "L" {trail}
Grayscale.

## _pil_png_to_float_array#if:rawmode == "I;16B" {trail}
Grayscale.

## _pil_png_to_float_array#if:mode == "RGB" {trail}
RGB.

## _pil_png_to_float_array#if:mode == "P" {trail}
Palette.

## _pil_png_to_float_array#if:mode == "LA" {trail}
Grayscale + alpha.

## _pil_png_to_float_array#if:mode == "RGBA" {trail}
RGBA.

## thumbnail {doc}

    Make a thumbnail of image in *infile* with output filename *thumbfile*.

    See :doc:`/gallery/misc/image_thumbnail_sgskip`.

    Parameters
    ----------
    infile : str or file-like
        The image file. Matplotlib relies on Pillow_ for image reading, and
        thus supports a wide range of file formats, including PNG, JPG, TIFF
        and others.

        .. _Pillow: https://python-pillow.org/

    thumbfile : str or file-like
        The thumbnail filename.

    scale : float, default: 0.1
        The scale factor for the thumbnail.

    interpolation : str, default: 'bilinear'
        The interpolation scheme used in the resampling. See the
        *interpolation* parameter of `~.Axes.imshow` for possible values.

    preview : bool, default: False
        If True, the default backend (presumably a user interface
        backend) will be used which will cause a figure to be raised if
        `~matplotlib.pyplot.show` is called.  If it is False, the figure is
        created using `.FigureCanvasBase` and the drawing backend is selected
        as `.Figure.savefig` would normally do.

    Returns
    -------
    `.Figure`
        The figure instance containing the thumbnail.
    

## thumbnail#assign:dpi {lead}
This doesn't really matter (it cancels in the end) but the API needs it.

## thumbnail#if:preview/import:matplotlib.pyplot {lead}
Let the UI backend do everything.
