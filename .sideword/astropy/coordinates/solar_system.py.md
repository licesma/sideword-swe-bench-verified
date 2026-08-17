---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains convenience functions for retrieving solar system
ephemerides from jplephem.


## solar_system_ephemeris {doc}
Default ephemerides for calculating positions of Solar-System bodies.

    This can be one of the following:

    - 'builtin': polynomial approximations to the orbital elements.
    - 'dexxx[s]', for a JPL dynamical model, where xxx is the three digit
      version number (e.g. de430), and the 's' is optional to specify the
      'small' version of a kernel. The version number must correspond to an
      ephemeris file available at:
      https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/
    - 'jpl': Alias for the default JPL ephemeris (currently, 'de430').
    - URL: (str) The url to a SPK ephemeris in SPICE binary (.bsp) format.
    - PATH: (str) File path to a SPK ephemeris in SPICE binary (.bsp) format.
    - `None`: Ensure an Exception is raised without an explicit ephemeris.

    The default is 'builtin', which uses the ``epv00`` and ``plan94``
    routines from the ``erfa`` implementation of the Standards Of Fundamental
    Astronomy library.

    Notes
    -----
    Any file required will be downloaded (and cached) when the state is set.
    The default Satellite Planet Kernel (SPK) file from NASA JPL (de430) is
    ~120MB, and covers years ~1550-2650 CE [1]_.  The smaller de432s file is
    ~10MB, and covers years 1950-2050 [2]_ (and similarly for the newer de440
    and de440s).  Older versions of the JPL ephemerides (such as the widely
    used de200) can be used via their URL [3]_.

    .. [1] https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aareadme_de430-de431.txt
    .. [2] https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aareadme_de432s.txt
    .. [3] https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/a_old_versions/
    

## solar_system_ephemeris.validate#if:value is None {lead}
make no changes if value is None

## solar_system_ephemeris.validate#call:cls.get_kernel {lead}
Set up Kernel; if the file is not in cache, this will download it.

## solar_system_ephemeris.get_kernel#if:cls._kernel is None or cls._kernel.origin != value {lead}
ScienceState only ensures the `_value` attribute is up to date,
so we need to be sure any kernel returned is consistent.

## _get_kernel {doc}

    Try importing jplephem, download/retrieve from cache the Satellite Planet
    Kernel corresponding to the given ephemeris.
    

## _get_kernel#if:value.lower() == "jpl"/assign:value {lead}
Get the default JPL ephemeris URL

## _get_body_barycentric_posvel {doc}
Calculate the barycentric position (and velocity) of a solar system body.

    Parameters
    ----------
    body : str or other
        The solar system body for which to calculate positions.  Can also be a
        kernel specifier (list of 2-tuples) if the ``ephemeris`` is a JPL
        kernel.
    time : `~astropy.time.Time`
        Time of observation.
    ephemeris : str, optional
        Ephemeris to use.  By default, use the one set with
        ``astropy.coordinates.solar_system_ephemeris.set``
    get_velocity : bool, optional
        Whether or not to calculate the velocity as well as the position.

    Returns
    -------
    position : `~astropy.coordinates.CartesianRepresentation` or tuple
        Barycentric (ICRS) position or tuple of position and velocity.

    Notes
    -----
    Whether or not velocities are calculated makes little difference for the
    built-in ephemerides, but for most JPL ephemeris files, the execution time
    roughly doubles.
    

## _get_body_barycentric_posvel#assign:default_kernel {lead}
If the ephemeris is to be taken from solar_system_ephemeris, or the one
it already contains, use the kernel there.  Otherwise, open the ephemeris,
possibly downloading it, but make sure the file is closed at the end.

## _get_body_barycentric_posvel#try/if:kernel is None/if:body == "earth"/elif:body == "moon"/assign:moon_pv_geo {lead}
The moon98 documentation notes that it takes TT, but that TDB leads
to errors smaller than the uncertainties in the algorithm.
moon98 returns the astrometric position relative to the Earth.

## _get_body_barycentric_posvel#try/if:kernel is None/else/if:isinstance(body, str)/try {lead}
Look up kernel chain for JPL ephemeris, based on name

## _get_body_barycentric_posvel#try/if:kernel is None/else/if:isinstance(body, str)/else/assign:kernel_spec {lead}
otherwise, assume the user knows what their doing and intentionally
passed in a kernel chain

## _get_body_barycentric_posvel#try/if:kernel is None/else/assign:jd1_shape {lead}
jplephem cannot handle multi-D arrays, so convert to 1D here.

## _get_body_barycentric_posvel#try/if:kernel is None/else/if:len(jd1_shape) > 1/assign:jd1, jd2/item:jd1.ravel() {post}
Note that we use the new jd1.shape here to create a 1D result array.
It is reshaped below.

## _get_body_barycentric_posvel#try/if:kernel is None/else/for:pair in kernel_spec/if:spk.data_type == 3/assign:posvel {lead}
Type 3 kernels contain both position and velocity.

## _get_body_barycentric_posvel#try/if:kernel is None/else/for:pair in kernel_spec/if:spk.data_type == 3/else/for:body_p_or_v, p_or_v in zip( body_posvel_bary, spk.generate(jd1, jd2) ) {lead}
spk.generate first yields the position and then the
derivative. If no velocities are desired, body_posvel_bary
has only one element and thus the loop ends after a single
iteration, avoiding the velocity calculation.

## get_body_barycentric_posvel {doc}
Calculate the barycentric position and velocity of a solar system body.

    Parameters
    ----------
    body : str or list of tuple
        The solar system body for which to calculate positions.  Can also be a
        kernel specifier (list of 2-tuples) if the ``ephemeris`` is a JPL
        kernel.
    time : `~astropy.time.Time`
        Time of observation.
    ephemeris : str, optional
        Ephemeris to use.  By default, use the one set with
        ``astropy.coordinates.solar_system_ephemeris.set``

    Returns
    -------
    position, velocity : tuple of `~astropy.coordinates.CartesianRepresentation`
        Tuple of barycentric (ICRS) position and velocity.

    See Also
    --------
    get_body_barycentric : to calculate position only.
        This is faster by about a factor two for JPL kernels, but has no
        speed advantage for the built-in ephemeris.

    Notes
    -----
    {_EPHEMERIS_NOTE}
    

## get_body_barycentric {doc}
Calculate the barycentric position of a solar system body.

    Parameters
    ----------
    body : str or list of tuple
        The solar system body for which to calculate positions.  Can also be a
        kernel specifier (list of 2-tuples) if the ``ephemeris`` is a JPL
        kernel.
    time : `~astropy.time.Time`
        Time of observation.
    ephemeris : str, optional
        Ephemeris to use.  By default, use the one set with
        ``astropy.coordinates.solar_system_ephemeris.set``

    Returns
    -------
    position : `~astropy.coordinates.CartesianRepresentation`
        Barycentric (ICRS) position of the body in cartesian coordinates

    See Also
    --------
    get_body_barycentric_posvel : to calculate both position and velocity.

    Notes
    -----
    {_EPHEMERIS_NOTE}
    

## _get_apparent_body_position {doc}
Calculate the apparent position of body ``body`` relative to Earth.

    This corrects for the light-travel time to the object.

    Parameters
    ----------
    body : str or other
        The solar system body for which to calculate positions.  Can also be a
        kernel specifier (list of 2-tuples) if the ``ephemeris`` is a JPL
        kernel.
    time : `~astropy.time.Time`
        Time of observation.
    ephemeris : str, optional
        Ephemeris to use.  By default, use the one set with
        ``~astropy.coordinates.solar_system_ephemeris.set``
    obsgeoloc : `~astropy.coordinates.CartesianRepresentation`, optional
        The GCRS position of the observer

    Returns
    -------
    cartesian_position : `~astropy.coordinates.CartesianRepresentation`
        Barycentric (ICRS) apparent position of the body in cartesian coordinates

    Notes
    -----
    {_EPHEMERIS_NOTE}
    

## _get_apparent_body_position#assign:delta_light_travel_time {lead}
Calculate position given approximate light travel time.

## get_body {doc}

    Get a `~astropy.coordinates.SkyCoord` for a solar system body as observed
    from a location on Earth in the `~astropy.coordinates.GCRS` reference
    system.

    Parameters
    ----------
    body : str or list of tuple
        The solar system body for which to calculate positions.  Can also be a
        kernel specifier (list of 2-tuples) if the ``ephemeris`` is a JPL
        kernel.
    time : `~astropy.time.Time`
        Time of observation.
    location : `~astropy.coordinates.EarthLocation`, optional
        Location of observer on the Earth.  If not given, will be taken from
        ``time`` (if not present, a geocentric observer will be assumed).
    ephemeris : str, optional
        Ephemeris to use.  If not given, use the one set with
        ``astropy.coordinates.solar_system_ephemeris.set`` (which is
        set to 'builtin' by default).

    Returns
    -------
    skycoord : `~astropy.coordinates.SkyCoord`
        GCRS Coordinate for the body

    Notes
    -----
    The coordinate returned is the apparent position, which is the position of
    the body at time *t* minus the light travel time from the *body* to the
    observing *location*.

    {_EPHEMERIS_NOTE}
    

## get_moon {doc}

    Get a `~astropy.coordinates.SkyCoord` for the Earth's Moon as observed
    from a location on Earth in the `~astropy.coordinates.GCRS` reference
    system.

    Parameters
    ----------
    time : `~astropy.time.Time`
        Time of observation
    location : `~astropy.coordinates.EarthLocation`
        Location of observer on the Earth. If none is supplied, taken from
        ``time`` (if not present, a geocentric observer will be assumed).
    ephemeris : str, optional
        Ephemeris to use.  If not given, use the one set with
        ``astropy.coordinates.solar_system_ephemeris.set`` (which is
        set to 'builtin' by default).

    Returns
    -------
    skycoord : `~astropy.coordinates.SkyCoord`
        GCRS Coordinate for the Moon

    Notes
    -----
    The coordinate returned is the apparent position, which is the position of
    the moon at time *t* minus the light travel time from the moon to the
    observing *location*.

    {_EPHEMERIS_NOTE}
    

## <module>#for:f in [ f for f in locals().values() if callable(f) and f.__doc__ is not None and "{_EPHEMERIS_NOTE}" in f.__doc__ ] {lead}
Add note about the ephemeris choices to the docstrings of relevant functions.
Note: sadly, one cannot use f-strings for docstrings, so we format explicitly.

## _apparent_position_in_true_coordinates {doc}

    Convert Skycoord in GCRS frame into one in which RA and Dec
    are defined w.r.t to the true equinox and poles of the Earth.
    
