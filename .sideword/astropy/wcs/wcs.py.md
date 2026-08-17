---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:builtins {lead~1}
Under the hood, there are 3 separate classes that perform different
parts of the transformation:

   - `~astropy.wcs.Wcsprm`: Is a direct wrapper of the core WCS
     functionality in `wcslib`_.  (This includes TPV and TPD
     polynomial distortion, but not SIP distortion).

   - `~astropy.wcs.Sip`: Handles polynomial distortion as defined in the
     `SIP`_ convention.

   - `~astropy.wcs.DistortionLookupTable`: Handles `distortion paper`_
     lookup tables.

Additionally, the class `WCS` aggregates all of these transformations
together in a pipeline:

   - Detector to image plane correction (by a pair of
     `~astropy.wcs.DistortionLookupTable` objects).

   - `SIP`_ distortion correction (by an underlying `~astropy.wcs.Sip`
     object)

   - `distortion paper`_ table-lookup correction (by a pair of
     `~astropy.wcs.DistortionLookupTable` objects).

   - `wcslib`_ WCS transformation (by a `~astropy.wcs.Wcsprm` object)

## <module>#import:builtins {lead~2}
STDLIB

## <module>#import:numpy {lead}
THIRD-PARTY

## <module>#import:astropy~1 {lead}
LOCAL

## <module>#import:.wcsapi.fitswcs {lead}
Mix-in class that provides the APE 14 API

## <module>#if:_wcs is not None/for:key, val in _wcs.__dict__.items() {lead}
Copy all the constants from the C extension into this module's namespace

## _load_tab_bintable {lead}
Set coordinate extraction callback for WCS -TAB:

## WCSHDO_SIP {lead}
Additional relax bit flags

## SIP_KW {lead}
Regular expression defining SIP keyword It matches keyword that starts with A
or B, optionally followed by P, followed by an underscore then a number in
range of 0-19, followed by an underscore and another number in range of 0-19.
Keyword optionally ends with a capital letter.

## NoConvergence {doc}

    An error class used to report non-convergence and/or divergence
    of numerical methods. It is used to report errors in the
    iterative solution used by
    the :py:meth:`~astropy.wcs.WCS.all_world2pix`.

    Attributes
    ----------
    best_solution : `numpy.ndarray`
        Best solution achieved by the numerical method.

    accuracy : `numpy.ndarray`
        Accuracy of the ``best_solution``.

    niter : `int`
        Number of iterations performed by the numerical method
        to compute ``best_solution``.

    divergent : None, `numpy.ndarray`
        Indices of the points in ``best_solution`` array
        for which the solution appears to be divergent. If the
        solution does not diverge, ``divergent`` will be set to `None`.

    slow_conv : None, `numpy.ndarray`
        Indices of the solutions in ``best_solution`` array
        for which the solution failed to converge within the
        specified maximum number of iterations. If there are no
        non-converging solutions (i.e., if the required accuracy
        has been achieved for all input data points)
        then ``slow_conv`` will be set to `None`.

    

## FITSFixedWarning {doc}

    The warning raised when the contents of the FITS header have been
    modified to be standards compliant.
    

## WCS {doc}
WCS objects perform standard WCS transformations, and correct for
    `SIP`_ and `distortion paper`_ table-lookup transformations, based
    on the WCS keywords and supplementary data read from a FITS file.

    See also: https://docs.astropy.org/en/stable/wcs/

    Parameters
    ----------
    header : `~astropy.io.fits.Header`, `~astropy.io.fits.hdu.image.PrimaryHDU`, `~astropy.io.fits.hdu.image.ImageHDU`, str, dict-like, or None, optional
        If *header* is not provided or None, the object will be
        initialized to default values.

    fobj : `~astropy.io.fits.HDUList`, optional
        It is needed when header keywords point to a `distortion
        paper`_ lookup table stored in a different extension.

    key : str, optional
        The name of a particular WCS transform to use.  This may be
        either ``' '`` or ``'A'``-``'Z'`` and corresponds to the
        ``\"a\"`` part of the ``CTYPEia`` cards.  *key* may only be
        provided if *header* is also provided.

    minerr : float, optional
        The minimum value a distortion correction must have in order
        to be applied. If the value of ``CQERRja`` is smaller than
        *minerr*, the corresponding distortion is not applied.

    relax : bool or int, optional
        Degree of permissiveness:

        - `True` (default): Admit all recognized informal extensions
          of the WCS standard.

        - `False`: Recognize only FITS keywords defined by the
          published WCS standard.

        - `int`: a bit field selecting specific extensions to accept.
          See :ref:`astropy:relaxread` for details.

    naxis : int or sequence, optional
        Extracts specific coordinate axes using
        :meth:`~astropy.wcs.Wcsprm.sub`.  If a header is provided, and
        *naxis* is not ``None``, *naxis* will be passed to
        :meth:`~astropy.wcs.Wcsprm.sub` in order to select specific
        axes from the header.  See :meth:`~astropy.wcs.Wcsprm.sub` for
        more details about this parameter.

    keysel : sequence of str, optional
        A sequence of flags used to select the keyword types
        considered by wcslib.  When ``None``, only the standard image
        header keywords are considered (and the underlying wcspih() C
        function is called).  To use binary table image array or pixel
        list keywords, *keysel* must be set.

        Each element in the list should be one of the following
        strings:

        - 'image': Image header keywords

        - 'binary': Binary table image array keywords

        - 'pixel': Pixel list keywords

        Keywords such as ``EQUIna`` or ``RFRQna`` that are common to
        binary table image arrays and pixel lists (including
        ``WCSNna`` and ``TWCSna``) are selected by both 'binary' and
        'pixel'.

    colsel : sequence of int, optional
        A sequence of table column numbers used to restrict the WCS
        transformations considered to only those pertaining to the
        specified columns.  If `None`, there is no restriction.

    fix : bool, optional
        When `True` (default), call `~astropy.wcs.Wcsprm.fix` on
        the resulting object to fix any non-standard uses in the
        header.  `FITSFixedWarning` Warnings will be emitted if any
        changes were made.

    translate_units : str, optional
        Specify which potentially unsafe translations of non-standard
        unit strings to perform.  By default, performs none.  See
        `WCS.fix` for more information about this parameter.  Only
        effective when ``fix`` is `True`.

    Raises
    ------
    MemoryError
         Memory allocation failed.

    ValueError
         Invalid key.

    KeyError
         Key not found in FITS header.

    ValueError
         Lookup table distortion present in the header but *fobj* was
         not provided.

    Notes
    -----
    1. astropy.wcs supports arbitrary *n* dimensions for the core WCS
       (the transformations handled by WCSLIB).  However, the
       `distortion paper`_ lookup table and `SIP`_ distortions must be
       two dimensional.  Therefore, if you try to create a WCS object
       where the core WCS has a different number of dimensions than 2
       and that object also contains a `distortion paper`_ lookup
       table or `SIP`_ distortion, a `ValueError`
       exception will be raised.  To avoid this, consider using the
       *naxis* kwarg to select two dimensions from the core WCS.

    2. The number of coordinate axes in the transformation is not
       determined directly from the ``NAXIS`` keyword but instead from
       the highest of:

           - ``NAXIS`` keyword

           - ``WCSAXESa`` keyword

           - The highest axis number in any parameterized WCS keyword.
             The keyvalue, as well as the keyword, must be
             syntactically valid otherwise it will not be considered.

       If none of these keyword types is present, i.e. if the header
       only contains auxiliary WCS keywords for a particular
       coordinate representation, then no coordinate description is
       constructed for it.

       The number of axes, which is set as the ``naxis`` member, may
       differ for different coordinate representations of the same
       image.

    3. When the header includes duplicate keywords, in most cases the
       last encountered is used.

    4. `~astropy.wcs.Wcsprm.set` is called immediately after
       construction, so any invalid keywords or transformations will
       be raised by the constructor, not when subsequently calling a
       transformation method.

    

## WCS._init_kwargs {lead}
these parameters are stored to be used when unpickling a WCS object:

## WCS.__init__#if:header is None/assign:det2im {lead}
Set some reasonable defaults.

## WCS.__init__#if:header is None/else/if:isinstance(header, (str, bytes))/elif:not isinstance(header, fits.Header)/try/assign:orig_header {lead}
Accept any dict-like object

## WCS.__init__#if:header is None/else/if:isinstance(header_string, str)~1 {lead}
Importantly, header is a *copy* of the passed-in header
because we will be modifying it

## WCS.__init__#if:header is None/else/try~2/except:_wcs.NoWcsKeywordsFoundError/if:colsel is None {lead}
The header may have SIP or distortions, but no core
WCS.  That isn't an error -- we want a "default"
(identity) core Wcs transformation in that case.

## WCS.copy {doc}

        Return a shallow copy of the object.

        Convenience method so user doesn't have to import the
        :mod:`copy` stdlib module.

        .. warning::
            Use `deepcopy` instead of `copy` unless you know why you need a
            shallow copy.
        

## WCS.deepcopy {doc}

        Return a deep copy of the object.

        Convenience method so user doesn't have to import the
        :mod:`copy` stdlib module.
        

## WCS.sub#assign:cname_uuid {lead}
We need to know which axes have been dropped, but there is no easy
way to do this with the .sub function, so instead we assign UUIDs to
the CNAME parameters in copy.wcs. We can later access the original
CNAME properties from self.wcs.

## WCS.sub#assign:copy.wcs {lead}
Subset the WCS

## WCS.sub#assign:keep {lead}
Construct a list of dimensions from the original WCS in the order
in which they appear in the final WCS.

## WCS.sub#assign:copy.wcs.cname~2 {lead}
Restore the original CNAMEs

## WCS.sub#if:self.pixel_shape {lead}
Subset pixel_shape and pixel_bounds

## WCS._fix_scamp {doc}

        Remove SCAMP's PVi_m distortion parameters if SIP distortion parameters
        are also present. Some projects (e.g., Palomar Transient Factory)
        convert SCAMP's distortion parameters (which abuse the PVi_m cards) to
        SIP. However, wcslib gets confused by the presence of both SCAMP and
        SIP distortion parameters.

        See https://github.com/astropy/astropy/issues/299.

        SCAMP uses TAN projection exclusively. The case of CTYPE ending
        in -TAN should have been handled by ``_fix_pre2012_scamp_tpv()`` before
        calling this function.
        

## WCS._fix_scamp#assign:ctype {lead}
Delete SIP if CTYPE explicitly has '-TPV' code:

## WCS._fix_scamp#assign:pv {lead}
Nothing to be done if no PV parameters attached since SCAMP
encodes distortion coefficients using PV keywords

## WCS._fix_scamp#if:self.sip is None {lead}
Nothing to be done if axes don't use SIP distortion parameters

## WCS._fix_scamp#assign:has_scamp {lead}
Loop over distinct values of `i' index

## WCS._fix_scamp#for:i in {v[0] for v in pv}/assign:js {lead}
Get all values of `j' index for this value of `i' index

## WCS._fix_scamp#for:i in {v[0] for v in pv}/if:"-TAN" in self.wcs.ctype[i - 1].upper() and js and max(js) >= 5/assign:has_scamp {lead}
TAN projection *may* use PVi_j with j up to 4 - see
Sections 2.5, 2.6, and Table 13
in https://doi.org/10.1051/0004-6361:20021327

## WCS._fix_scamp#if:has_scamp and all(ct.endswith("-SIP") for ct in ctype)/call:self.wcs.set_pv {lead}
Prefer SIP - see recommendations in Section 7 in
http://web.ipac.caltech.edu/staff/shupe/reprints/SIP_to_PV_SPIE2012.pdf

## WCS.fix {doc}

        Perform the fix operations from wcslib, and warn about any
        changes it has made.

        Parameters
        ----------
        translate_units : str, optional
            Specify which potentially unsafe translations of
            non-standard unit strings to perform.  By default,
            performs none.

            Although ``"S"`` is commonly used to represent seconds,
            its translation to ``"s"`` is potentially unsafe since the
            standard recognizes ``"S"`` formally as Siemens, however
            rarely that may be used.  The same applies to ``"H"`` for
            hours (Henry), and ``"D"`` for days (Debye).

            This string controls what to do in such cases, and is
            case-insensitive.

            - If the string contains ``"s"``, translate ``"S"`` to
              ``"s"``.

            - If the string contains ``"h"``, translate ``"H"`` to
              ``"h"``.

            - If the string contains ``"d"``, translate ``"D"`` to
              ``"d"``.

            Thus ``''`` doesn't do any unsafe translations, whereas
            ``'shd'`` does all of them.

        naxis : int array, optional
            Image axis lengths.  If this array is set to zero or
            ``None``, then `~astropy.wcs.Wcsprm.cylfix` will not be
            invoked.
        

## WCS.calc_footprint {doc}

        Calculates the footprint of the image on the sky.

        A footprint is defined as the positions of the corners of the
        image on the sky after all available distortions have been
        applied.

        Parameters
        ----------
        header : `~astropy.io.fits.Header` object, optional
            Used to get ``NAXIS1`` and ``NAXIS2``
            header and axes are mutually exclusive, alternative ways
            to provide the same information.

        undistort : bool, optional
            If `True`, take SIP and distortion lookup table into
            account

        axes : (int, int), optional
            If provided, use the given sequence as the shape of the
            image.  Otherwise, use the ``NAXIS1`` and ``NAXIS2``
            keywords from the header that was used to create this
            `WCS` object.

        center : bool, optional
            If `True` use the center of the pixel, otherwise use the corner.

        Returns
        -------
        coord : (4, 2) array of (*x*, *y*) coordinates.
            The order is clockwise starting with the bottom left corner.
        

## WCS.calc_footprint#if:axes is not None/else/if:header is None/try/assign:naxis1, naxis2 {lead}
classes that inherit from WCS and define naxis1/2
do not require a header parameter

## WCS._read_det2im_kw {doc}

        Create a `distortion paper`_ type lookup table for detector to
        image plane correction.
        

## WCS._write_det2im {doc}

        Writes a `distortion paper`_ type lookup table to the given
        `~astropy.io.fits.HDUList`.
        

## WCS._read_distortion_kw {doc}

        Reads `distortion paper`_ table-lookup keywords and data, and
        returns a 2-tuple of `~astropy.wcs.DistortionLookupTable`
        objects.

        If no `distortion paper`_ keywords are found, ``(None, None)``
        is returned.
        

## WCS._write_distortion_kw {doc}

        Write out `distortion paper`_ keywords to the given
        `~astropy.io.fits.HDUList`.
        

## WCS._fix_pre2012_scamp_tpv {doc}

        Replace -TAN with TPV (for pre-2012 SCAMP headers that use -TAN
        in CTYPE). Ignore SIP if present. This follows recommendations in
        Section 7 in
        http://web.ipac.caltech.edu/staff/shupe/reprints/SIP_to_PV_SPIE2012.pdf.

        This is to deal with pre-2012 headers that may contain TPV with a
        CTYPE that ends in '-TAN' (post-2012 they should end in '-TPV' when
        SCAMP has adopted the new TPV convention).
        

## WCS._fix_pre2012_scamp_tpv#if:len(tan_axes) == 2/assign:tan_to_tpv {lead}
check if PVi_j with j >= 5 is present and if so, do not load SIP

## WCS._remove_sip_kw {doc}

        Remove SIP information from a header.
        

## WCS._remove_sip_kw#for:key in { m.group() for m in map(SIP_KW.match, list(header)) if m is not None } {lead}
Never pass SIP coefficients to wcslib
CTYPE must be passed with -SIP to wcslib

## WCS._read_sip_kw {doc}

        Reads `SIP`_ header keywords and returns a `~astropy.wcs.Sip`
        object.

        If no `SIP`_ header keywords are found, ``None`` is returned.
        

## WCS._read_sip_kw#if:isinstance(header, (str, bytes))/return {lead}
TODO: Parse SIP from a string without pyfits around

## WCS._write_sip_kw {doc}

        Write out SIP keywords.  Returns a dictionary of key-value
        pairs.
        

## WCS._denormalize_sky#if:self.wcs.naxis == 2/if:self.wcs.lng == 0 and self.wcs.lat == 1/elif:self.wcs.lng == 1 and self.wcs.lat == 0/return {lead}
Reverse the order of the columns

## WCS._normalize_sky#if:self.wcs.naxis == 2/if:self.wcs.lng == 0 and self.wcs.lat == 1/elif:self.wcs.lng == 1 and self.wcs.lat == 0/return {lead}
Reverse the order of the columns

## WCS._array_converter {doc}

        A helper function to support reading either a pair of arrays
        or a single Nx2 array.
        

## WCS._all_world2pix#param:self {post}
\############################################################
\#          DESCRIPTION OF THE NUMERICAL METHOD            ##
\############################################################
In this section I will outline the method of solving
the inverse problem of converting world coordinates to
pixel coordinates (*inverse* of the direct transformation
`all_pix2world`) and I will summarize some of the aspects
of the method proposed here and some of the issues of the
original `all_world2pix` (in relation to this method)
discussed in https://github.com/astropy/astropy/issues/1977
A more detailed discussion can be found here:
https://github.com/astropy/astropy/pull/2373


                 ### Background ###


I will refer here to the [SIP Paper]
(http://fits.gsfc.nasa.gov/registry/sip/SIP_distortion_v1_0.pdf).
According to this paper, the effect of distortions as
described in *their* equation (1) is:

(1)   x = CD*(u+f(u)),

where `x` is a *vector* of "intermediate spherical
coordinates" (equivalent to (x,y) in the paper) and `u`
is a *vector* of "pixel coordinates", and `f` is a vector
function describing geometrical distortions
(see equations 2 and 3 in SIP Paper.
However, I prefer to use `w` for "intermediate world
coordinates", `x` for pixel coordinates, and assume that
transformation `W` performs the **linear**
(CD matrix + projection onto celestial sphere) part of the
conversion from pixel coordinates to world coordinates.
Then we can re-write (1) as:

(2)   w = W*(x+f(x)) = T(x)

In `astropy.wcs.WCS` transformation `W` is represented by
the `wcs_pix2world` member, while the combined ("total")
transformation (linear part + distortions) is performed by
`all_pix2world`. Below I summarize the notations and their
equivalents in `astropy.wcs.WCS`:

| Equation term | astropy.WCS/meaning          |
| ------------- | ---------------------------- |
| `x`           | pixel coordinates            |
| `w`           | world coordinates            |
| `W`           | `wcs_pix2world()`            |
| `W^{-1}`      | `wcs_world2pix()`            |
| `T`           | `all_pix2world()`            |
| `x+f(x)`      | `pix2foc()`                  |


     ### Direct Solving of Equation (2)  ###


In order to find the pixel coordinates that correspond to
given world coordinates `w`, it is necessary to invert
equation (2): `x=T^{-1}(w)`, or solve equation `w==T(x)`
for `x`. However, this approach has the following
disadvantages:
   1. It requires unnecessary transformations (see next
      section).
   2. It is prone to "RA wrapping" issues as described in
https://github.com/astropy/astropy/issues/1977
(essentially because `all_pix2world` may return points with
a different phase than user's input `w`).


     ### Description of the Method Used here ###


By applying inverse linear WCS transformation (`W^{-1}`)
to both sides of equation (2) and introducing notation `x'`
(prime) for the pixels coordinates obtained from the world
coordinates by applying inverse *linear* WCS transformation
("focal plane coordinates"):

(3)   x' = W^{-1}(w)

we obtain the following equation:

(4)   x' = x+f(x),

or,

(5)   x = x'-f(x)

This equation is well suited for solving using the method
of fixed-point iterations
(http://en.wikipedia.org/wiki/Fixed-point_iteration):

(6)   x_{i+1} = x'-f(x_i)

As an initial value of the pixel coordinate `x_0` we take
"focal plane coordinate" `x'=W^{-1}(w)=wcs_world2pix(w)`.
We stop iterations when `|x_{i+1}-x_i|<tolerance`. We also
consider the process to be diverging if
`|x_{i+1}-x_i|>|x_i-x_{i-1}|`
**when** `|x_{i+1}-x_i|>=tolerance` (when current
approximation is close to the true solution,
`|x_{i+1}-x_i|>|x_i-x_{i-1}|` may be due to rounding errors
and we ignore such "divergences" when
`|x_{i+1}-x_i|<tolerance`). It may appear that checking for
`|x_{i+1}-x_i|<tolerance` in order to ignore divergence is
unnecessary since the iterative process should stop anyway,
however, the proposed implementation of this iterative
process is completely vectorized and, therefore, we may
continue iterating over *some* points even though they have
converged to within a specified tolerance (while iterating
over other points that have not yet converged to
a solution).

In order to efficiently implement iterative process (6)
using available methods in `astropy.wcs.WCS`, we add and
subtract `x_i` from the right side of equation (6):

(7)   x_{i+1} = x'-(x_i+f(x_i))+x_i = x'-pix2foc(x_i)+x_i,

where `x'=wcs_world2pix(w)` and it is computed only *once*
before the beginning of the iterative process (and we also
set `x_0=x'`). By using `pix2foc` at each iteration instead
of `all_pix2world` we get about 25% increase in performance
(by not performing the linear `W` transformation at each
step) and we also avoid the "RA wrapping" issue described
above (by working in focal plane coordinates and avoiding
pix->world transformations).

As an added benefit, the process converges to the correct
solution in just one iteration when distortions are not
present (compare to
https://github.com/astropy/astropy/issues/1977 and
https://github.com/astropy/astropy/pull/2294): in this case
`pix2foc` is the identical transformation
`x_i=pix2foc(x_i)` and from equation (7) we get:

x' = x_0 = wcs_world2pix(w)
x_1 = x' - pix2foc(x_0) + x_0 = x' - pix2foc(x') + x' = x'
    = wcs_world2pix(w) = x_0
=>
|x_1-x_0| = 0 < tolerance (with tolerance > 0)

However, for performance reasons, it is still better to
avoid iterations altogether and return the exact linear
solution (`wcs_world2pix`) right-away when non-linear
distortions are not present by checking that attributes
`sip`, `cpdis1`, `cpdis2`, `det2im1`, and `det2im2` are
*all* `None`.


        ### Outline of the Algorithm ###


While the proposed code is relatively long (considering
the simplicity of the algorithm), this is due to: 1)
checking if iterative solution is necessary at all; 2)
checking for divergence; 3) re-implementation of the
completely vectorized algorithm as an "adaptive" vectorized
algorithm (for cases when some points diverge for which we
want to stop iterations). In my tests, the adaptive version
of the algorithm is about 50% slower than non-adaptive
version for all HST images.

The essential part of the vectorized non-adaptive algorithm
(without divergence and other checks) can be described
as follows:

    pix0 = self.wcs_world2pix(world, origin)
    pix  = pix0.copy() # 0-order solution

    for k in range(maxiter):
        # find correction to the previous solution:
        dpix = self.pix2foc(pix, origin) - pix0

        # compute norm (L2) of the correction:
        dn = np.linalg.norm(dpix, axis=1)

        # apply correction:
        pix -= dpix

        # check convergence:
        if np.max(dn) < tolerance:
            break

   return pix

Here, the input parameter `world` can be a `MxN` array
where `M` is the number of coordinate axes in WCS and `N`
is the number of points to be converted simultaneously to
image coordinates.


               ###  IMPORTANT NOTE:  ###

If, in the future releases of the `~astropy.wcs`,
`pix2foc` will not apply all the required distortion
corrections then in the code below, calls to `pix2foc` will
have to be replaced with
wcs_world2pix(all_pix2world(pix_list, origin), origin)


## WCS._all_world2pix#assign:pix0 {lead~1}
\############################################################
\#            INITIALIZE ITERATIVE PROCESS:                ##
\############################################################

## WCS._all_world2pix#assign:pix0 {lead~2}
initial approximation (linear WCS based only)

## WCS._all_world2pix#if:not self.has_distortion {lead}
Check that an iterative solution is required at all
(when any of the non-CD-matrix-based corrections are
present). If not required return the initial
approximation (pix0).

## WCS._all_world2pix#if:not self.has_distortion/return {lead}
No non-WCS corrections detected so
simply return initial approximation:

## WCS._all_world2pix#assign:pix~1 {trail}
0-order solution

## WCS._all_world2pix#assign:dpix {lead}
initial correction:

## WCS._all_world2pix#assign:pix~2 {lead}
Update initial solution:

## WCS._all_world2pix#assign:dn {lead}
Norm (L2) squared of the correction:

## WCS._all_world2pix#assign:dnprev {trail}
if adaptive else dn

## WCS._all_world2pix#assign:k {lead}
Prepare for iterative process

## WCS._all_world2pix#assign:old_invalid {lead}
Turn off numpy runtime warnings for 'invalid' and 'over':

## WCS._all_world2pix#if:not adaptive {lead}
\############################################################
\#                NON-ADAPTIVE ITERATIONS:                 ##
\############################################################

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter {lead}
Fixed-point iterations:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/assign:dpix {lead}
Find correction to the previous solution:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/assign:dn {lead}
Compute norm (L2) squared of the correction:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence {lead}
Check for divergence (we do this in two stages
to optimize performance for the most common
scenario when successive approximations converge):

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/if:np.any(divergent)/assign:slowconv {lead}
Find solutions that have not yet converged:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/if:np.any(divergent)/if:inddiv.shape[0] > 0/assign:conv {lead}
Update indices of elements that
still need correction:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/if:np.any(divergent)/if:inddiv.shape[0] > 0/assign:dpixgood {lead}
Apply correction:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/if:np.any(divergent)/if:inddiv.shape[0] > 0/assign:(ind,) {lead}
For the next iteration choose
non-divergent points that have not yet
converged to the requested accuracy:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/if:np.any(divergent)/if:inddiv.shape[0] > 0/assign:adaptive {lead}
Switch to adaptive iterations:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/if:detect_divergence/assign:dnprev {lead}
Save current correction magnitudes for later:

## WCS._all_world2pix#if:not adaptive/while:np.nanmax(dn) >= tol2 and k < maxiter/assign:pix {lead}
Apply correction:

## WCS._all_world2pix#if:adaptive {lead}
\############################################################
\#                  ADAPTIVE ITERATIONS:                   ##
\############################################################

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter {lead}
"Adaptive" fixed-point iterations:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/assign:dpixnew {lead}
Find correction to the previous solution:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/assign:dnnew {lead}
Compute norm (L2) of the correction:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/assign:dnprev[ind] {lead}
Bookkeeping of corrections:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/if:detect_divergence/assign:conv {lead}
Find indices of pixels that are converging:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/if:detect_divergence/assign:dpixgood {lead}
Apply correction:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/if:detect_divergence/assign:(subind,) {lead}
Find indices of solutions that have not yet
converged to the requested accuracy
AND that do not diverge:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/if:detect_divergence/else/assign:pix[ind] {lead}
Apply correction:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/if:detect_divergence/else/assign:(subind,) {lead}
Find indices of solutions that have not yet
converged to the requested accuracy:

## WCS._all_world2pix#if:adaptive/while:ind.shape[0] > 0 and k < maxiter/assign:ind {lead}
Choose solutions that need more iterations:

## WCS._all_world2pix#assign:invalid {lead}
\############################################################
\#         FINAL DETECTION OF INVALID, DIVERGING,          ##
\#         AND FAILED-TO-CONVERGE POINTS                   ##
\############################################################
Identify diverging and/or invalid points:

## WCS._all_world2pix#assign:(inddiv,)~2 {lead}
When detect_divergence==False, dnprev is outdated
(it is the norm of the very first correction).
Still better than nothing...

## WCS._all_world2pix#if:k >= maxiter {lead}
Identify points that did not converge within 'maxiter'
iterations:

## WCS._all_world2pix#call:np.seterr~2 {lead}
Restore previous numpy error settings:

## WCS._all_world2pix#if:(ind is not None or inddiv is not None) and not quiet {lead}
\############################################################
\#  RAISE EXCEPTION IF DIVERGING OR TOO SLOWLY CONVERGING  ##
\#  DATA POINTS HAVE BEEN DETECTED:                        ##
\############################################################

## WCS.proj_plane_pixel_scales {doc}

        Calculate pixel scales along each axis of the image pixel at
        the ``CRPIX`` location once it is projected onto the
        "plane of intermediate world coordinates" as defined in
        `Greisen & Calabretta 2002, A&A, 395, 1061 <https://ui.adsabs.harvard.edu/abs/2002A%26A...395.1061G>`_.

        .. note::
            This method is concerned **only** about the transformation
            "image plane"->"projection plane" and **not** about the
            transformation "celestial sphere"->"projection plane"->"image plane".
            Therefore, this function ignores distortions arising due to
            non-linear nature of most projections.

        .. note::
            This method only returns sensible answers if the WCS contains
            celestial axes, i.e., the `~astropy.wcs.WCS.celestial` WCS object.

        Returns
        -------
        scale : list of `~astropy.units.Quantity`
            A vector of projection plane increments corresponding to each
            pixel side (axis).

        See Also
        --------
        astropy.wcs.utils.proj_plane_pixel_scales

        

## WCS.proj_plane_pixel_scales#import:astropy.wcs.utils/item:proj_plane_pixel_scales {trail}
Avoid circular import

## WCS.proj_plane_pixel_scales#return {trail}
Can have different units

## WCS.proj_plane_pixel_area {doc}

        For a **celestial** WCS (see `astropy.wcs.WCS.celestial`), returns pixel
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
            This method only returns sensible answers if the WCS contains
            celestial axes, i.e., the `~astropy.wcs.WCS.celestial` WCS object.

        Returns
        -------
        area : `~astropy.units.Quantity`
            Area (in the projection plane) of the pixel at ``CRPIX`` location.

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
        astropy.wcs.utils.proj_plane_pixel_area

        

## WCS.proj_plane_pixel_area#import:astropy.wcs.utils/item:proj_plane_pixel_area {trail}
Avoid circular import

## WCS.proj_plane_pixel_area#assign:unit {trail}
2D only

## WCS.to_fits {doc}

        Generate an `~astropy.io.fits.HDUList` object with all of the
        information stored in this object.  This should be logically identical
        to the input FITS file, but it will be normalized in a number of ways.

        See `to_header` for some warnings about the output produced.

        Parameters
        ----------
        relax : bool or int, optional
            Degree of permissiveness:

            - `False` (default): Write all extensions that are
              considered to be safe and recommended.

            - `True`: Write all recognized informal extensions of the
              WCS standard.

            - `int`: a bit field selecting specific extensions to
              write.  See :ref:`astropy:relaxwrite` for details.

        key : str
            The name of a particular WCS transform to use.  This may be
            either ``' '`` or ``'A'``-``'Z'`` and corresponds to the ``"a"``
            part of the ``CTYPEia`` cards.

        Returns
        -------
        hdulist : `~astropy.io.fits.HDUList`
        

## WCS.to_header {doc}
Generate an `astropy.io.fits.Header` object with the basic WCS
        and SIP information stored in this object.  This should be
        logically identical to the input FITS file, but it will be
        normalized in a number of ways.

        .. warning::

          This function does not write out FITS WCS `distortion
          paper`_ information, since that requires multiple FITS
          header data units.  To get a full representation of
          everything in this object, use `to_fits`.

        Parameters
        ----------
        relax : bool or int, optional
            Degree of permissiveness:

            - `False` (default): Write all extensions that are
              considered to be safe and recommended.

            - `True`: Write all recognized informal extensions of the
              WCS standard.

            - `int`: a bit field selecting specific extensions to
              write.  See :ref:`astropy:relaxwrite` for details.

            If the ``relax`` keyword argument is not given and any
            keywords were omitted from the output, an
            `~astropy.utils.exceptions.AstropyWarning` is displayed.
            To override this, explicitly pass a value to ``relax``.

        key : str
            The name of a particular WCS transform to use.  This may be
            either ``' '`` or ``'A'``-``'Z'`` and corresponds to the ``"a"``
            part of the ``CTYPEia`` cards.

        Returns
        -------
        header : `astropy.io.fits.Header`

        Notes
        -----
        The output header will almost certainly differ from the input in a
        number of respects:

          1. The output header only contains WCS-related keywords.  In
             particular, it does not contain syntactically-required
             keywords such as ``SIMPLE``, ``NAXIS``, ``BITPIX``, or
             ``END``.

          2. Deprecated (e.g. ``CROTAn``) or non-standard usage will
             be translated to standard (this is partially dependent on
             whether ``fix`` was applied).

          3. Quantities will be converted to the units used internally,
             basically SI with the addition of degrees.

          4. Floating-point quantities may be given to a different decimal
             precision.

          5. Elements of the ``PCi_j`` matrix will be written if and
             only if they differ from the unit matrix.  Thus, if the
             matrix is unity then no elements will be written.

          6. Additional keywords such as ``WCSAXES``, ``CUNITia``,
             ``LONPOLEa`` and ``LATPOLEa`` may appear.

          7. The original keycomments will be lost, although
             `to_header` tries hard to write meaningful comments.

          8. Keyword order may be changed.

        

## WCS.to_header#assign:precision {lead}
default precision for numerical WCS keywords

## WCS.to_header#assign:precision {trail}
Defined by C-ext

## WCS.to_header#if:relax not in (True, False)/else/assign:relax {trail}
Defined by C-ext

## WCS.to_header#if:self.wcs is not None/if:_WCS_TPD_WARN_LT71 {lead}
Check if we can handle TPD distortion correctly

## WCS.to_header#if:not do_sip and self.wcs is not None and any(self.wcs.ctype) and self.sip is not None/assign:header {lead}
This is called when relax is not False or WCSHDO_SIP
The default case of ``relax=None`` is handled further in the code.

## WCS.to_header#if:display_warning/if:any(self.wcs.ctype) and self.sip is not None {lead}
called when ``relax=None``
This is different from the case of ``relax=False``.

## WCS.to_header#if:key is not None {lead}
Finally reset the key. This must be called after ``_fix_ctype``.

## WCS._fix_ctype {doc}

        Parameters
        ----------
        header : `~astropy.io.fits.Header`
            FITS header.
        add_sip : bool
            Flag indicating whether "-SIP" should be added or removed from CTYPE keywords.

            Remove "-SIP" from CTYPE when writing out a header with relax=False.
            This needs to be done outside ``to_header`` because ``to_header`` runs
            twice when ``relax=False`` and the second time ``relax`` is set to ``True``
            to display the missing keywords.

            If the user requested SIP distortion to be written out add "-SIP" to
            CTYPE if it is missing.
        

## WCS._fix_ctype#for:i in range(1, self.naxis + 1)/assign:kw {lead}
strip() must be called here to cover the case of alt key= " "

## WCS.to_header_string {doc}

        Identical to `to_header`, but returns a string containing the
        header cards.
        

## WCS.footprint_to_file {doc}

        Writes out a `ds9`_ style regions file. It can be loaded
        directly by `ds9`_.

        Parameters
        ----------
        filename : str, optional
            Output file name - default is ``'footprint.reg'``

        color : str, optional
            Color to use when plotting the line.

        width : int, optional
            Width of the region line.

        coordsys : str, optional
            Coordinate system. If not specified (default), the ``radesys``
            value is used. For all possible values, see
            http://ds9.si.edu/doc/ref/region.html#RegionFileFormat

        

## WCS.__repr__ {doc}

        Return a short description. Simply porting the behavior from
        the `printwcs()` method.
        

## WCS.get_axis_types {doc}

        Similar to `self.wcsprm.axis_types <astropy.wcs.Wcsprm.axis_types>`
        but provides the information in a more Python-friendly format.

        Returns
        -------
        result : list of dict

            Returns a list of dictionaries, one for each axis, each
            containing attributes about the type of that axis.

            Each dictionary has the following keys:

            - 'coordinate_type':

              - None: Non-specific coordinate type.

              - 'stokes': Stokes coordinate.

              - 'celestial': Celestial coordinate (including ``CUBEFACE``).

              - 'spectral': Spectral coordinate.

            - 'scale':

              - 'linear': Linear axis.

              - 'quantized': Quantized axis (``STOKES``, ``CUBEFACE``).

              - 'non-linear celestial': Non-linear celestial axis.

              - 'non-linear spectral': Non-linear spectral axis.

              - 'logarithmic': Logarithmic axis.

              - 'tabular': Tabular axis.

            - 'group'

              - Group number, e.g. lookup table number

            - 'number'

              - For celestial axes:

                - 0: Longitude coordinate.

                - 1: Latitude coordinate.

                - 2: ``CUBEFACE`` number.

              - For lookup tables:

                - the axis number in a multidimensional table.

            ``CTYPEia`` in ``"4-3"`` form with unrecognized algorithm code will
            generate an error.
        

## WCS.__reduce__ {doc}

        Support pickling of WCS objects.  This is done by serializing
        to an in-memory FITS file and dumping that as a string.
        

## WCS.dropaxis {doc}

        Remove an axis from the WCS.

        Parameters
        ----------
        wcs : `~astropy.wcs.WCS`
            The WCS with naxis to be chopped to naxis-1
        dropax : int
            The index of the WCS to drop, counting from 0 (i.e., python convention,
            not FITS convention)

        Returns
        -------
        `~astropy.wcs.WCS`
            A new `~astropy.wcs.WCS` instance with one axis fewer
        

## WCS.dropaxis#return {lead}
axis 0 has special meaning to sub
if wcs.wcs.ctype == ['RA','DEC','VLSR'], you want
wcs.sub([1,2]) to get 'RA','DEC' back

## WCS.swapaxes {doc}

        Swap axes in a WCS.

        Parameters
        ----------
        wcs : `~astropy.wcs.WCS`
            The WCS to have its axes swapped
        ax0 : int
        ax1 : int
            The indices of the WCS to be swapped, counting from 0 (i.e., python
            convention, not FITS convention)

        Returns
        -------
        `~astropy.wcs.WCS`
            A new `~astropy.wcs.WCS` instance with the same number of axes,
            but two swapped
        

## WCS.reorient_celestial_first {doc}

        Reorient the WCS such that the celestial axes are first, followed by
        the spectral axis, followed by any others.
        Assumes at least celestial axes are present.
        

## WCS.reorient_celestial_first#return {trail}
Defined by C-ext

## WCS.slice {doc}

        Slice a WCS instance using a Numpy slice. The order of the slice should
        be reversed (as for the data) compared to the natural WCS order.

        Parameters
        ----------
        view : tuple
            A tuple containing the same number of slices as the WCS system.
            The ``step`` method, the third argument to a slice, is not
            presently supported.
        numpy_order : bool
            Use numpy order, i.e. slice the WCS so that an identical slice
            applied to a numpy array will slice the array and WCS in the same
            way. If set to `False`, the WCS will be sliced in FITS order,
            meaning the first slice will be applied to the *last* numpy index
            but the *first* WCS axis.

        Returns
        -------
        wcs_new : `~astropy.wcs.WCS`
            A new resampled WCS axis
        

## WCS.slice#if:hasattr(view, "__len__") and len(view) > self.wcs.naxis/elif:not hasattr(view, "__len__") {trail}
view MUST be an iterable

## WCS.slice#if:not all(isinstance(x, slice) for x in view)/return {lead}
We need to drop some dimensions, but this may not always be
possible with .sub due to correlated axes, so instead we use the
generalized slicing infrastructure from astropy.wcs.wcsapi.

## WCS.slice#assign:wcs_new {lead}
NOTE: we could in principle use SlicedFITSWCS as above for all slicing,
but in the simple case where there are no axes dropped, we can just
create a full WCS object with updated WCS parameters which is faster
for this specific case and also backward-compatible.

## WCS.slice#for:i, iview in enumerate(view)/if:iview.step is not None and iview.start is None/assign:iview {lead}
Slice from "None" is equivalent to slice from 0 (but one
might want to downsample, so allow slices with
None,None,step or None,stop,step)

## WCS.slice#for:i, iview in enumerate(view)/if:iview.start is not None/if:iview.step not in (None, 1)/assign:crp {lead}
equivalently (keep this comment so you can compare eqns):
wcs_new.wcs.crpix[wcs_index] =
(crpix - iview.start)*iview.step + 0.5 - iview.step/2.

## WCS.slice#for:i, iview in enumerate(view)/try/assign:nitems {lead}
range requires integers but the other attributes can also
handle arbitrary values, so this needs to be in a try/except.

## WCS.__getitem__#return {lead}
"getitem" is a shortcut for self.slice; it is very limited
there is no obvious and unambiguous interpretation of wcs[1,2,3]
We COULD allow wcs[1] to link to wcs.sub([2])
(wcs[i] -> wcs.sub([i+1])

## WCS.__iter__#raise:TypeError {lead}
Having __getitem__ makes Python think WCS is iterable. However,
Python first checks whether __iter__ is present, so we can raise an
exception here.

## WCS.axis_type_names {doc}

        World names for each coordinate axis.

        Returns
        -------
        list of str
            A list of names along each axis.
        

## WCS.celestial {doc}

        A copy of the current WCS with only the celestial axes included.
        

## WCS.celestial#return/arg:[WCSSUB_CELESTIAL]/item:WCSSUB_CELESTIAL {trail}
Defined by C-ext

## WCS.spectral {doc}

        A copy of the current WCS with only the spectral axes included.
        

## WCS.spectral#return/arg:[WCSSUB_SPECTRAL]/item:WCSSUB_SPECTRAL {trail}
Defined by C-ext

## WCS.temporal {doc}

        A copy of the current WCS with only the time axes included.
        

## WCS.temporal#return/arg:[WCSSUB_TIME]/item:WCSSUB_TIME {trail}
Defined by C-ext

## WCS.has_distortion {doc}

        Returns `True` if any distortion terms are present.
        

## WCS.pixel_scale_matrix#try/except:InconsistentAxisTypesError/try~1/with:warnings.catch_warnings() {lead}
for non-celestial axes, get_cdelt doesn't work

## WCS.footprint_contains {doc}

        Determines if a given SkyCoord is contained in the wcs footprint.

        Parameters
        ----------
        coord : `~astropy.coordinates.SkyCoord`
            The coordinate to check if it is within the wcs coordinate.
        **kwargs :
           Additional arguments to pass to `~astropy.coordinates.SkyCoord.to_pixel`

        Returns
        -------
        response : bool
           True means the WCS footprint contains the coordinate, False means it does not.
        

## __WCS_unpickle__ {doc}

    Unpickles a WCS object from a serialized FITS string.
    

## find_all_wcs {doc}

    Find all the WCS transformations in the given header.

    Parameters
    ----------
    header : str or `~astropy.io.fits.Header` object.

    relax : bool or int, optional
        Degree of permissiveness:

        - `True` (default): Admit all recognized informal extensions of the
          WCS standard.

        - `False`: Recognize only FITS keywords defined by the
          published WCS standard.

        - `int`: a bit field selecting specific extensions to accept.
          See :ref:`astropy:relaxread` for details.

    keysel : sequence of str, optional
        A list of flags used to select the keyword types considered by
        wcslib.  When ``None``, only the standard image header
        keywords are considered (and the underlying wcspih() C
        function is called).  To use binary table image array or pixel
        list keywords, *keysel* must be set.

        Each element in the list should be one of the following strings:

            - 'image': Image header keywords

            - 'binary': Binary table image array keywords

            - 'pixel': Pixel list keywords

        Keywords such as ``EQUIna`` or ``RFRQna`` that are common to
        binary table image arrays and pixel lists (including
        ``WCSNna`` and ``TWCSna``) are selected by both 'binary' and
        'pixel'.

    fix : bool, optional
        When `True` (default), call `~astropy.wcs.Wcsprm.fix` on
        the resulting objects to fix any non-standard uses in the
        header.  `FITSFixedWarning` warnings will be emitted if any
        changes were made.

    translate_units : str, optional
        Specify which potentially unsafe translations of non-standard
        unit strings to perform.  By default, performs none.  See
        `WCS.fix` for more information about this parameter.  Only
        effective when ``fix`` is `True`.

    Returns
    -------
    wcses : list of `WCS`
    

## validate {doc}

    Prints a WCS validation report for the given FITS file.

    Parameters
    ----------
    source : str or file-like or `~astropy.io.fits.HDUList`
        The FITS file to validate.

    Returns
    -------
    results : list subclass instance
        The result is returned as nested lists.  The first level
        corresponds to the HDUs in the given file.  The next level has
        an entry for each WCS found in that header.  The special
        subclass of list will pretty-print the results as a table when
        printed.

    
