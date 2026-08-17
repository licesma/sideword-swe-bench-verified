---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## add_stokes_axis_to_wcs {doc}

    Add a new Stokes axis that is uncorrelated with any other axes.

    Parameters
    ----------
    wcs : `~astropy.wcs.WCS`
        The WCS to add to
    add_before_ind : int
        Index of the WCS to insert the new Stokes axis in front of.
        To add at the end, do add_before_ind = wcs.wcs.naxis
        The beginning is at position 0.

    Returns
    -------
    `~astropy.wcs.WCS`
        A new `~astropy.wcs.WCS` instance with an additional axis
    

## _wcs_to_celestial_frame_builtin#import:astropy.coordinates {lead}
Import astropy.coordinates here to avoid circular imports

## _wcs_to_celestial_frame_builtin#import:astropy.time {lead}
Import astropy.time here otherwise setup.py fails before extensions are compiled

## _wcs_to_celestial_frame_builtin#if:radesys == '' and xcoord == 'RA--' and ycoord == 'DEC-' {lead}
Apply logic from FITS standard to determine the default radesys

## _wcs_to_celestial_frame_builtin#if:radesys == 'FK4'/else/if:xcoord == 'GLON' and ycoord == 'GLAT'/elif:xcoord == 'TLON' and ycoord == 'TLAT'/assign:frame {lead}
The default representation for ITRS is cartesian, but for WCS
purposes, we need the spherical representation.

## _celestial_frame_to_wcs_builtin#import:astropy.coordinates {lead}
Import astropy.coordinates here to avoid circular imports

## _celestial_frame_to_wcs_builtin#assign:wcs {lead}
Create a 2-dimensional WCS

## custom_frame_mappings {lead}
Backward-compatibility

## proj_plane_pixel_scales {doc}

    For a WCS returns pixel scales along each axis of the image pixel at
    the ``CRPIX`` location once it is projected onto the
    "plane of intermediate world coordinates" as defined in
    `Greisen & Calabretta 2002, A&A, 395, 1061 <https://ui.adsabs.harvard.edu/abs/2002A%26A...395.1061G>`_.

    .. note::
        This function is concerned **only** about the transformation
        "image plane"->"projection plane" and **not** about the
        transformation "celestial sphere"->"projection plane"->"image plane".
        Therefore, this function ignores distortions arising due to
        non-linear nature of most projections.

    .. note::
        In order to compute the scales corresponding to celestial axes only,
        make sure that the input `~astropy.wcs.WCS` object contains
        celestial axes only, e.g., by passing in the
        `~astropy.wcs.WCS.celestial` WCS object.

    Parameters
    ----------
    wcs : `~astropy.wcs.WCS`
        A world coordinate system object.

    Returns
    -------
    scale : ndarray
        A vector (`~numpy.ndarray`) of projection plane increments
        corresponding to each pixel side (axis). The units of the returned
        results are the same as the units of `~astropy.wcs.Wcsprm.cdelt`,
        `~astropy.wcs.Wcsprm.crval`, and `~astropy.wcs.Wcsprm.cd` for
        the celestial WCS and can be obtained by inquiring the value
        of `~astropy.wcs.Wcsprm.cunit` property of the input
        `~astropy.wcs.WCS` WCS object.

    See Also
    --------
    astropy.wcs.utils.proj_plane_pixel_area

    

## proj_plane_pixel_area {doc}

    For a **celestial** WCS (see `astropy.wcs.WCS.celestial`) returns pixel
    area of the image pixel at the ``CRPIX`` location once it is projected
    onto the "plane of intermediate world coordinates" as defined in
    `Greisen & Calabretta 2002, A&A, 395, 1061 <https://ui.adsabs.harvard.edu/abs/2002A%26A...395.1061G>`_.

    .. note::
        This function is concerned **only** about the transformation
        "image plane"->"projection plane" and **not** about the
        transformation "celestial sphere"->"projection plane"->"image plane".
        Therefore, this function ignores distortions arising due to
        non-linear nature of most projections.

    .. note::
        In order to compute the area of pixels corresponding to celestial
        axes only, this function uses the `~astropy.wcs.WCS.celestial` WCS
        object of the input ``wcs``.  This is different from the
        `~astropy.wcs.utils.proj_plane_pixel_scales` function
        that computes the scales for the axes of the input WCS itself.

    Parameters
    ----------
    wcs : `~astropy.wcs.WCS`
        A world coordinate system object.

    Returns
    -------
    area : float
        Area (in the projection plane) of the pixel at ``CRPIX`` location.
        The units of the returned result are the same as the units of
        the `~astropy.wcs.Wcsprm.cdelt`, `~astropy.wcs.Wcsprm.crval`,
        and `~astropy.wcs.Wcsprm.cd` for the celestial WCS and can be
        obtained by inquiring the value of `~astropy.wcs.Wcsprm.cunit`
        property of the `~astropy.wcs.WCS.celestial` WCS object.

    Raises
    ------
    ValueError
        Pixel area is defined only for 2D pixels. Most likely the
        `~astropy.wcs.Wcsprm.cd` matrix of the `~astropy.wcs.WCS.celestial`
        WCS is not a square matrix of second order.

    Notes
    -----

    Depending on the application, square root of the pixel area can be used to
    represent a single pixel scale of an equivalent square pixel
    whose area is equal to the area of a generally non-square pixel.

    See Also
    --------
    astropy.wcs.utils.proj_plane_pixel_scales

    

## is_proj_plane_distorted {doc}

    For a WCS returns `False` if square image (detector) pixels stay square
    when projected onto the "plane of intermediate world coordinates"
    as defined in
    `Greisen & Calabretta 2002, A&A, 395, 1061 <https://ui.adsabs.harvard.edu/abs/2002A%26A...395.1061G>`_.
    It will return `True` if transformation from image (detector) coordinates
    to the focal plane coordinates is non-orthogonal or if WCS contains
    non-linear (e.g., SIP) distortions.

    .. note::
        Since this function is concerned **only** about the transformation
        "image plane"->"focal plane" and **not** about the transformation
        "celestial sphere"->"focal plane"->"image plane",
        this function ignores distortions arising due to non-linear nature
        of most projections.

    Let's denote by *C* either the original or the reconstructed
    (from ``PC`` and ``CDELT``) CD matrix. `is_proj_plane_distorted`
    verifies that the transformation from image (detector) coordinates
    to the focal plane coordinates is orthogonal using the following
    check:

    .. math::
        \left \| \frac{C \cdot C^{\mathrm{T}}}
        {| det(C)|} - I \right \|_{\mathrm{max}} < \epsilon .

    Parameters
    ----------
    wcs : `~astropy.wcs.WCS`
        World coordinate system object

    maxerr : float, optional
        Accuracy to which the CD matrix, **normalized** such
        that :math:`|det(CD)|=1`, should be close to being an
        orthogonal matrix as described in the above equation
        (see :math:`\epsilon`).

    Returns
    -------
    distorted : bool
        Returns `True` if focal (projection) plane is distorted and `False`
        otherwise.

    

## _is_cd_orthogonal#assign:I {lead}
NOTE: Technically, below we should use np.dot(cd, np.conjugate(cd.T))
However, I am not aware of complex CD/PC matrices...

## non_celestial_pixel_scales {doc}

    Calculate the pixel scale along each axis of a non-celestial WCS,
    for example one with mixed spectral and spatial axes.

    Parameters
    ----------
    inwcs : `~astropy.wcs.WCS`
        The world coordinate system object.

    Returns
    -------
    scale : `numpy.ndarray`
        The pixel scale along each axis.
    

## _has_distortion {doc}

    `True` if contains any SIP or image distortion components.
    

## skycoord_to_pixel {lead}
TODO: in future, we should think about how the following two functions can be
integrated better into the WCS class.

## skycoord_to_pixel {doc}

    Convert a set of SkyCoord coordinates into pixels.

    Parameters
    ----------
    coords : `~astropy.coordinates.SkyCoord`
        The coordinates to convert.
    wcs : `~astropy.wcs.WCS`
        The WCS transformation to use.
    origin : int
        Whether to return 0 or 1-based pixel coordinates.
    mode : 'all' or 'wcs'
        Whether to do the transformation including distortions (``'all'``) or
        only including only the core WCS transformation (``'wcs'``).

    Returns
    -------
    xp, yp : `numpy.ndarray`
        The pixel coordinates

    See Also
    --------
    astropy.coordinates.SkyCoord.from_pixel
    

## skycoord_to_pixel#assign:wcs {lead}
Keep only the celestial part of the axes, also re-orders lon/lat

## skycoord_to_pixel#assign:frame {lead}
Check which frame the WCS uses

## skycoord_to_pixel#assign:xw_unit {lead}
Check what unit the WCS needs

## skycoord_to_pixel#assign:coords {lead}
Convert positions to frame

## skycoord_to_pixel#try {lead}
Extract longitude and latitude. We first try and use lon/lat directly,
but if the representation is not spherical or unit spherical this will
fail. We should then force the use of the unit spherical
representation. We don't do that directly to make sure that we preserve
custom lon/lat representations if available.

## skycoord_to_pixel#if:mode == 'all' {lead}
Convert to pixel coordinates

## pixel_to_skycoord {doc}

    Convert a set of pixel coordinates into a `~astropy.coordinates.SkyCoord`
    coordinate.

    Parameters
    ----------
    xp, yp : float or ndarray
        The coordinates to convert.
    wcs : `~astropy.wcs.WCS`
        The WCS transformation to use.
    origin : int
        Whether to return 0 or 1-based pixel coordinates.
    mode : 'all' or 'wcs'
        Whether to do the transformation including distortions (``'all'``) or
        only including only the core WCS transformation (``'wcs'``).
    cls : class or None
        The class of object to create.  Should be a
        `~astropy.coordinates.SkyCoord` subclass.  If None, defaults to
        `~astropy.coordinates.SkyCoord`.

    Returns
    -------
    coords : `~astropy.coordinates.SkyCoord` subclass
        The celestial coordinates. Whatever ``cls`` type is.

    See Also
    --------
    astropy.coordinates.SkyCoord.from_pixel
    

## pixel_to_skycoord#import:astropy.coordinates {lead}
Import astropy.coordinates here to avoid circular imports

## pixel_to_skycoord#if:cls is None {lead}
we have to do this instead of actually setting the default to SkyCoord
because importing SkyCoord at the module-level leads to circular
dependencies.

## pixel_to_skycoord#assign:wcs {lead}
Keep only the celestial part of the axes, also re-orders lon/lat

## pixel_to_skycoord#assign:frame {lead}
Check which frame the WCS uses

## pixel_to_skycoord#assign:lon_unit {lead}
Check what unit the WCS gives

## pixel_to_skycoord#if:mode == 'all' {lead}
Convert pixel coordinates to celestial coordinates

## pixel_to_skycoord#assign:lon {lead}
Add units to longitude/latitude

## pixel_to_skycoord#assign:data {lead}
Create a SkyCoord-like object

## _unique_with_order_preserved {doc}

    Return a list of unique items in the list provided, preserving the order
    in which they are found.
    

## _pixel_to_world_correlation_matrix {doc}

    Return a correlation matrix between the pixel coordinates and the
    high level world coordinates, along with the list of high level world
    coordinate classes.

    The shape of the matrix is ``(n_world, n_pix)``, where ``n_world`` is the
    number of high level world coordinates.
    

## _pixel_to_world_correlation_matrix#assign:all_components {lead~1}
We basically want to collapse the world dimensions together that are
combined into the same high-level objects.

## _pixel_to_world_correlation_matrix#assign:all_components {lead~2}
Get the following in advance as getting these properties can be expensive

## _pixel_to_pixel_correlation_matrix {doc}

    Correlation matrix between the input and output pixel coordinates for a
    pixel -> world -> pixel transformation specified by two WCS instances.

    The first WCS specified is the one used for the pixel -> world
    transformation and the second WCS specified is the one used for the world ->
    pixel transformation. The shape of the matrix is
    ``(n_pixel_out, n_pixel_in)``.
    

## _pixel_to_pixel_correlation_matrix#assign:unique_match {lead}
Check if classes match uniquely

## _pixel_to_pixel_correlation_matrix#if:unique_match/assign:matrix2 {lead}
Classes are unique, so we need to re-order matrix2 along the world
axis using the mapping we found above.

## _split_matrix {doc}

    Given an axis correlation matrix from a WCS object, return information about
    the individual WCS that can be split out.

    The output is a list of tuples, where each tuple contains a list of
    pixel dimensions and a list of world dimensions that can be extracted to
    form a new WCS. For example, in the case of a spectral cube with the first
    two world coordinates being the celestial coordinates and the third
    coordinate being an uncorrelated spectral axis, the matrix would look like::

        array([[ True,  True, False],
               [ True,  True, False],
               [False, False,  True]])

    and this function will return ``[([0, 1], [0, 1]), ([2], [2])]``.
    

## pixel_to_pixel {doc}

    Transform pixel coordinates in a dataset with a WCS to pixel coordinates
    in another dataset with a different WCS.

    This function is designed to efficiently deal with input pixel arrays that
    are broadcasted views of smaller arrays, and is compatible with any
    APE14-compliant WCS.

    Parameters
    ----------
    wcs_in : `~astropy.wcs.wcsapi.BaseHighLevelWCS`
        A WCS object for the original dataset which complies with the
        high-level shared APE 14 WCS API.
    wcs_out : `~astropy.wcs.wcsapi.BaseHighLevelWCS`
        A WCS object for the target dataset which complies with the
        high-level shared APE 14 WCS API.
    *inputs :
        Scalars or arrays giving the pixel coordinates to transform.
    

## pixel_to_pixel#if:np.isscalar(inputs[0]) {lead}
Shortcut for scalars

## pixel_to_pixel#assign:original_shape {lead}
Remember original shape

## local_partial_pixel_derivatives {doc}

    Return a matrix of shape ``(world_n_dim, pixel_n_dim)`` where each entry
    ``[i, j]`` is the partial derivative d(world_i)/d(pixel_j) at the requested
    pixel position.

    Parameters
    ----------
    wcs : `~astropy.wcs.WCS`
        The WCS transformation to evaluate the derivatives for.
    *pixel : float
        The scalar pixel coordinates at which to evaluate the derivatives.
    normalize_by_world : bool
        If `True`, the matrix is normalized so that for each world entry
        the derivatives add up to 1.
    

## local_partial_pixel_derivatives#assign:pixel_ref {lead}
Find the world coordinates at the requested pixel

## local_partial_pixel_derivatives#assign:derivatives {lead}
Set up the derivative matrix

## _linear_wcs_fit {doc}

    Objective function for fitting linear terms.

    Parameters
    ----------
    params : array
        6 element array. First 4 elements are PC matrix, last 2 are CRPIX.
    lon, lat: array
        Sky coordinates.
    x, y: array
        Pixel coordinates
    w_obj: `~astropy.wcs.WCS`
        WCS object
        

## _linear_wcs_fit#assign:lon_resids~2 {lead}
In case the longitude has wrapped around

## _sip_fit {doc}
 Objective function for fitting SIP.

    Parameters
    ----------
    params : array
        Fittable parameters. First 4 elements are PC matrix, last 2 are CRPIX.
    lon, lat: array
        Sky coordinates.
    u, v: array
        Pixel coordinates
    w_obj: `~astropy.wcs.WCS`
        WCS object
    

## _sip_fit#import:..modeling.models/item:SIP {trail}
here to avoid circular import

## _sip_fit#assign:crpix {lead}
unpack params

## _sip_fit#assign:w_obj.wcs.cd {lead}
assign to wcs, used for transfomations in this function

## _sip_fit#assign:x, y~1 {lead}
use all pix2world in case `projection` contains distortion table

## fit_wcs_from_points {doc}

    Given two matching sets of coordinates on detector and sky,
    compute the WCS.

    Fits a WCS object to matched set of input detector and sky coordinates.
    Optionally, a SIP can be fit to account for geometric
    distortion. Returns an `~astropy.wcs.WCS` object with the best fit
    parameters for mapping between input pixel and sky coordinates.

    The projection type (default 'TAN') can passed in as a string, one of
    the valid three-letter projection codes - or as a WCS object with
    projection keywords already set. Note that if an input WCS has any
    non-polynomial distortion, this will be applied and reflected in the
    fit terms and coefficients. Passing in a WCS object in this way essentially
    allows it to be refit based on the matched input coordinates and projection
    point, but take care when using this option as non-projection related
    keywords in the input might cause unexpected behavior.

    Notes
    -----
    - The fiducial point for the spherical projection can be set to 'center'
      to use the mean position of input sky coordinates, or as an
      `~astropy.coordinates.SkyCoord` object.
    - Units in all output WCS objects will always be in degrees.
    - If the coordinate frame differs between `~astropy.coordinates.SkyCoord`
      objects passed in for ``world_coords`` and ``proj_point``, the frame for
      ``world_coords``  will override as the frame for the output WCS.
    - If a WCS object is passed in to ``projection`` the CD/PC matrix will
      be used as an initial guess for the fit. If this is known to be
      significantly off and may throw off the fit, set to the identity matrix
      (for example, by doing wcs.wcs.pc = [(1., 0.,), (0., 1.)])

    Parameters
    ----------
    xy : (`numpy.ndarray`, `numpy.ndarray`) tuple
        x & y pixel coordinates.
    world_coords : `~astropy.coordinates.SkyCoord`
        Skycoord object with world coordinates.
    proj_point : 'center' or ~astropy.coordinates.SkyCoord`
        Defaults to 'center', in which the geometric center of input world
        coordinates will be used as the projection point. To specify an exact
        point for the projection, a Skycoord object with a coordinate pair can
        be passed in. For consistency, the units and frame of these coordinates
        will be transformed to match ``world_coords`` if they don't.
    projection : str or `~astropy.wcs.WCS`
        Three letter projection code, of any of standard projections defined
        in the FITS WCS standard. Optionally, a WCS object with projection
        keywords set may be passed in.
    sip_degree : None or int
        If set to a non-zero integer value, will fit SIP of degree
        ``sip_degree`` to model geometric distortion. Defaults to None, meaning
        no distortion corrections will be fit.

    Returns
    -------
    wcs : `~astropy.wcs.WCS`
        The best-fit WCS to the points given.
    

## fit_wcs_from_points#import:astropy.coordinates/item:SkyCoord {trail}
here to avoid circular import

## fit_wcs_from_points#if:(type(proj_point) != type(world_coords)) and (proj_point != 'center') {lead}
verify input

## fit_wcs_from_points#if:type(projection) == str/assign:wcs {lead}
empty wcs to fill in with fit values

## fit_wcs_from_points#if:type(projection) == str/else {trail}
if projection is not string, should be wcs object. use as template.

## fit_wcs_from_points#if:type(projection) == str/else/assign:wcs.cdelt/item:1.~1 {trail}
make sure cdelt is 1

## fit_wcs_from_points#if:wcs.wcs.has_pc() {lead}
Change PC to CD, since cdelt will be set to 1

## fit_wcs_from_points#assign:xpmin, xpmax, ypmin, ypmax {lead}
compute bounding box for sources in image coordinates:

## fit_wcs_from_points#assign:wcs.pixel_shape {lead}
set pixel_shape to span of input points

## fit_wcs_from_points#assign:close {lead}
determine CRVAL from input

## fit_wcs_from_points#if:use_center_as_proj_point {trail}
use center of input points

## fit_wcs_from_points#if:use_center_as_proj_point/else {trail}
convert units, initial guess for crpix

## fit_wcs_from_points#if:xpmin == xpmax {lead}
fit linear terms, assign to wcs
use (1, 0, 0, 1) as initial guess, in case input wcs was passed in
and cd terms are way off.
Use bounds to require that the fit center pixel is on the input image

## fit_wcs_from_points#if:sip_degree {lead}
fit SIP, if specified. Only fit forward coefficients

## fit_wcs_from_points#if:sip_degree/assign:wcs.wcs.cd {lead}
put fit values in wcs

## obsgeo_to_frame {doc}

    Convert a WCS obsgeo property into an `~.builtin_frames.ITRS` coordinate frame.

    Parameters
    ----------
    obsgeo : array-like
        A shape ``(6, )`` array representing ``OBSGEO-[XYZ], OBSGEO-[BLH]`` as
        returned by ``WCS.wcs.obsgeo``.

    obstime : time-like
        The time associated with the coordinate, will be passed to
        `~.builtin_frames.ITRS` as the obstime keyword.

    Returns
    -------
    `~.builtin_frames.ITRS`
        An `~.builtin_frames.ITRS` coordinate frame
        representing the coordinates.

    Notes
    -----

    The obsgeo array as accessed on a `.WCS` object is a length 6 numpy array
    where the first three elements are the coordinate in a cartesian
    representation and the second 3 are the coordinate in a spherical
    representation.

    This function priorities reading the cartesian coordinates, and will only
    read the spherical coordinates if the cartesian coordinates are either all
    zero or any of the cartesian coordinates are non-finite.

    In the case where both the spherical and cartesian coordinates have some
    non-finite values the spherical coordinates will be returned with the
    non-finite values included.

    

## obsgeo_to_frame#if:np.all(obsgeo[:3] == 0) or np.any(~np.isfinite(obsgeo[:3])) {lead}
If the cartesian coords are zero or have NaNs in them use the spherical ones

## obsgeo_to_frame#if:np.all(obsgeo[:3] == 0) or np.any(~np.isfinite(obsgeo[:3]))/else {lead}
Otherwise we assume the cartesian ones are valid
