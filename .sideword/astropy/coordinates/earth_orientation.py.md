---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains standard functions for earth orientation, such as
precession and nutation.

This module is (currently) not intended to be part of the public API, but
is instead primarily for internal use in `coordinates`


## eccentricity {doc}

    Eccentricity of the Earth's orbit at the requested Julian Date.

    Parameters
    ----------
    jd : scalar or array-like
        Julian date at which to compute the eccentricity

    Returns
    -------
    eccentricity : scalar or array
        The eccentricity (or array of eccentricities)

    References
    ----------
    * Explanatory Supplement to the Astronomical Almanac: P. Kenneth
      Seidelmann (ed), University Science Books (1992).
    

## mean_lon_of_perigee {doc}

    Computes the mean longitude of perigee of the Earth's orbit at the
    requested Julian Date.

    Parameters
    ----------
    jd : scalar or array-like
        Julian date at which to compute the mean longitude of perigee

    Returns
    -------
    mean_lon_of_perigee : scalar or array
        Mean longitude of perigee in degrees (or array of mean longitudes)

    References
    ----------
    * Explanatory Supplement to the Astronomical Almanac: P. Kenneth
      Seidelmann (ed), University Science Books (1992).
    

## obliquity {doc}

    Computes the obliquity of the Earth at the requested Julian Date.

    Parameters
    ----------
    jd : scalar or array-like
        Julian date at which to compute the obliquity
    algorithm : int
        Year of algorithm based on IAU adoption. Can be 2006, 2000 or 1980. The
        2006 algorithm is mentioned in Circular 179, but the canonical reference
        for the IAU adoption is apparently Hilton et al. 06 is composed of the
        1980 algorithm with a precession-rate correction due to the 2000
        precession models, and a description of the 1980 algorithm can be found
        in the Explanatory Supplement to the Astronomical Almanac.

    Returns
    -------
    obliquity : scalar or array
        Mean obliquity in degrees (or array of obliquities)

    References
    ----------
    * Hilton, J. et al., 2006, Celest.Mech.Dyn.Astron. 94, 351. 2000
    * USNO Circular 179
    * Explanatory Supplement to the Astronomical Almanac: P. Kenneth
      Seidelmann (ed), University Science Books (1992).
    

## precession_matrix_Capitaine {lead}
TODO: replace this with SOFA equivalent

## precession_matrix_Capitaine {doc}

    Computes the precession matrix from one Julian epoch to another.
    The exact method is based on Capitaine et al. 2003, which should
    match the IAU 2006 standard.

    Parameters
    ----------
    fromepoch : `~astropy.time.Time`
        The epoch to precess from.
    toepoch : `~astropy.time.Time`
        The epoch to precess to.

    Returns
    -------
    pmatrix : 3x3 array
        Precession matrix to get from ``fromepoch`` to ``toepoch``

    References
    ----------
    USNO Circular 179
    

## _precess_from_J2000_Capitaine {doc}

    Computes the precession matrix from J2000 to the given Julian Epoch.
    Expression from from Capitaine et al. 2003 as expressed in the USNO
    Circular 179.  This should match the IAU 2006 standard from SOFA.

    Parameters
    ----------
    epoch : scalar
        The epoch as a Julian year number (e.g. J2000 is 2000.0)

    

## _precess_from_J2000_Capitaine#assign:pzeta {lead}
from USNO circular

## _precession_matrix_besselian {doc}

    Computes the precession matrix from one Besselian epoch to another using
    Newcomb's method.

    ``epoch1`` and ``epoch2`` are in Besselian year numbers.
    

## _precession_matrix_besselian#assign:t1 {lead}
tropical years

## _load_nutation_data {doc}

    Loads nutation series from data stored in string form.

    Seriestype can be 'lunisolar' or 'planetary'
    

## nutation_components2000B {lead}
TODO: replace w/SOFA equivalent

## nutation_components2000B {doc}

    Computes nutation components following the IAU 2000B specification

    Parameters
    ----------
    jd : scalar
        epoch at which to compute the nutation components as a JD

    Returns
    -------
    eps : float
        epsilon in radians
    dpsi : float
        dpsi in radians
    deps : float
        depsilon in raidans
    

## nutation_components2000B#assign:el {lead}
Fundamental (Delaunay) arguments from Simon et al. (1994) via SOFA
Mean anomaly of moon

## nutation_components2000B#assign:elp {lead}
Mean anomaly of sun

## nutation_components2000B#assign:F {lead}
Mean argument of the latitude of Moon

## nutation_components2000B#assign:D {lead}
Mean elongation of the Moon from Sun

## nutation_components2000B#assign:Om {lead}
Mean longitude of the ascending node of Moon

## nutation_components2000B#assign:dat {lead}
compute nutation series using array loaded from data directory

## nutation_components2000B#assign:p1u_asecperrad {trail}
0.1 microasrcsecperrad

## nutation_components2000B#assign:m_asecperrad {lead}
fixed offset in place of planetary tersm

## nutation_components2000B#assign:m_asecperrad {trail}
milliarcsec per rad

## nutation_components2000B#return/item:epsa {trail}
all in radians

## nutation_matrix {doc}

    Nutation matrix generated from nutation components.

    Matrix converts from mean coordinate to true coordinate as
    r_true = M * r_mean
    

## nutation_matrix#assign:epsa, dpsi, deps {lead}
TODO: implement higher precision 2006/2000A model if requested/needed

## nutation_matrix#assign:epsa, dpsi, deps/arg:epoch.jd {trail}
all in radians
