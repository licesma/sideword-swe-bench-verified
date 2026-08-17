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

    This can be one of the following::

    - 'builtin': polynomial approximations to the orbital elements.
    - 'de430' or 'de432s': short-cuts for recent JPL dynamical models.
    - 'jpl': Alias for the default JPL ephemeris (currently, 'de430').
    - URL: (str) The url to a SPK ephemeris in SPICE binary (.bsp) format.
    - `None`: Ensure an Exception is raised without an explicit ephemeris.

    The default is 'builtin', which uses the ``epv00`` and ``plan94``
    routines from the ``erfa`` implementation of the Standards Of Fundamental
    Astronomy library.

    Notes
    -----
    Any file required will be downloaded (and cached) when the state is set.
    The default Satellite Planet Kernel (SPK) file from NASA JPL (de430) is
    ~120MB, and covers years ~1550-2650 CE [1]_.  The smaller de432s file is
    ~10MB, and covers years 1950-2050 [2]_.  Older versions of the JPL
    ephemerides (such as the widely used de200) can be used via their URL [3]_.

    .. [1] http://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aareadme_de430-de431.txt
    .. [2] http://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aareadme_de432s.txt
    .. [3] http://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/a_old_versions/
    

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
    No velocity can be calculated with the built-in ephemeris for the Moon.

    Whether or not velocities are calculated makes little difference for the
    built-in ephemerides, but for most JPL ephemeris files, the execution time
    roughly doubles.
    

## _get_body_barycentric_posvel#if:kernel is None/else/if:isinstance(body, str)/try {lead}
Look up kernel chain for JPL ephemeris, based on name

## _get_body_barycentric_posvel#if:kernel is None/else/if:isinstance(body, str)/else/assign:kernel_spec {lead}
otherwise, assume the user knows what their doing and intentionally
passed in a kernel chain

## _get_body_barycentric_posvel#if:kernel is None/else/assign:jd1_shape {lead}
jplephem cannot handle multi-D arrays, so convert to 1D here.

## _get_body_barycentric_posvel#if:kernel is None/else/assign:body_posvel_bary {lead}
Note that we use the new jd1.shape here to create a 1D result array.
It is reshaped below.

## _get_body_barycentric_posvel#if:kernel is None/else/for:pair in kernel_spec/if:spk.data_type == 3/assign:posvel {lead}
Type 3 kernels contain both position and velocity.

## _get_body_barycentric_posvel#if:kernel is None/else/for:pair in kernel_spec/if:spk.data_type == 3/else/for:body_p_or_v, p_or_v in zip(body_posvel_bary, spk.generate(jd1, jd2)) {lead}
spk.generate first yields the position and then the
derivative. If no velocities are desired, body_posvel_bary
has only one element and thus the loop ends after a single
iteration, avoiding the velocity calculation.

## _get_apparent_body_position#if:ephemeris == 'builtin' and body.lower() == 'moon' {lead}
builtin ephemeris and moon is a special case, with no need to account for
light travel time, since this is already included in the Meeus algorithm
used.

## _get_apparent_body_position#assign:delta_light_travel_time {lead}
Calculate position given approximate light travel time.

## _apparent_position_in_true_coordinates {doc}

    Convert Skycoord in GCRS frame into one in which RA and Dec
    are defined w.r.t to the true equinox and poles of the Earth
    
