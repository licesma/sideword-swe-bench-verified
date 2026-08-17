
import warnings

import erfa
import numpy as np

from astropy import units as u
from astropy.coordinates.earth import EarthLocation
from astropy.coordinates.representation import CartesianDifferential
from astropy.time import Time
from astropy.utils import iers
from astropy.utils.exceptions import AstropyWarning

EQUINOX_J2000 = Time("J2000", scale="tt")
EQUINOX_B1950 = Time("B1950", scale="tt")

DEFAULT_OBSTIME = Time("J2000", scale="tt")

EARTH_CENTER = EarthLocation(0 * u.km, 0 * u.km, 0 * u.km)

PIOVER2 = np.pi / 2.0

_DEFAULT_PM = (0.035, 0.29) * u.arcsec


def get_polar_motion(time):
    iers_table = iers.earth_orientation_table.get()
    xp, yp, status = iers_table.pm_xy(time, return_status=True)

    wmsg = (
        "Tried to get polar motions for times {} IERS data is "
        "valid. Defaulting to polar motion from the 50-yr mean for those. "
        "This may affect precision at the arcsec level. Please check your "
        "astropy.utils.iers.conf.iers_auto_url and point it to a newer "
        "version if necessary."
    )
    if np.any(status == iers.TIME_BEFORE_IERS_RANGE):
        xp[status == iers.TIME_BEFORE_IERS_RANGE] = _DEFAULT_PM[0]
        yp[status == iers.TIME_BEFORE_IERS_RANGE] = _DEFAULT_PM[1]

        warnings.warn(wmsg.format("before"), AstropyWarning)

    if np.any(status == iers.TIME_BEYOND_IERS_RANGE):
        xp[status == iers.TIME_BEYOND_IERS_RANGE] = _DEFAULT_PM[0]
        yp[status == iers.TIME_BEYOND_IERS_RANGE] = _DEFAULT_PM[1]

        warnings.warn(wmsg.format("after"), AstropyWarning)

    return xp.to_value(u.radian), yp.to_value(u.radian)


def _warn_iers(ierserr):
    msg = "{0} Assuming UT1-UTC=0 for coordinate transformations."
    warnings.warn(msg.format(ierserr.args[0]), AstropyWarning)


def get_dut1utc(time):
    try:
        return time.delta_ut1_utc
    except iers.IERSRangeError as e:
        _warn_iers(e)
        return np.zeros(time.shape)


def get_jd12(time, scale):
    if time.scale == scale:
        newtime = time
    else:
        try:
            newtime = getattr(time, scale)
        except iers.IERSRangeError as e:
            _warn_iers(e)
            newtime = time

    return newtime.jd1, newtime.jd2


def norm(p):
    return p / np.sqrt(np.einsum("...i,...i", p, p))[..., np.newaxis]


def pav2pv(p, v):
    pv = np.empty(np.broadcast(p, v).shape[:-1], erfa.dt_pv)
    pv["p"] = p
    pv["v"] = v
    return pv


def get_cip(jd1, jd2):
    rpnb = erfa.pnm06a(jd1, jd2)
    x, y = erfa.bpn2xy(rpnb)
    s = erfa.s06(jd1, jd2, x, y)
    return x, y, s


def aticq(srepr, astrom):
    srepr_distance = srepr.distance
    ignore_distance = srepr_distance.unit == u.one

    pos = erfa.s2c(srepr.lon.radian, srepr.lat.radian)

    ppr = erfa.trxp(astrom["bpn"], pos)

    d = np.zeros_like(ppr)
    for j in range(2):
        before = norm(ppr - d)
        after = erfa.ab(before, astrom["v"], astrom["em"], astrom["bm1"])
        d = after - before
    pnat = norm(ppr - d)

    d = np.zeros_like(pnat)
    for j in range(5):
        before = norm(pnat - d)
        if ignore_distance:
            q = before
        else:
            eh = astrom["em"][..., np.newaxis] * astrom["eh"]
            q = eh + srepr_distance[..., np.newaxis].to_value(u.au) * before
            sundist, q = erfa.pn(q)
            sundist = sundist[..., np.newaxis]
            q = np.where(sundist > 1.0e-10, q, before)

        after = erfa.ld(1.0, before, q, astrom["eh"], astrom["em"], 1e-6)
        d = after - before
    pco = norm(pnat - d)

    rc, dc = erfa.c2s(pco)
    return erfa.anp(rc), dc


def atciqz(srepr, astrom):
    srepr_distance = srepr.distance
    ignore_distance = srepr_distance.unit == u.one

    pco = erfa.s2c(srepr.lon.radian, srepr.lat.radian)

    if ignore_distance:
        q = pco
    else:
        eh = astrom["em"][..., np.newaxis] * astrom["eh"]
        q = eh + srepr_distance[..., np.newaxis].to_value(u.au) * pco
        sundist, q = erfa.pn(q)
        sundist = sundist[..., np.newaxis]
        q = np.where(sundist > 1.0e-10, q, pco)

    pnat = erfa.ld(1.0, pco, q, astrom["eh"], astrom["em"], 1e-6)

    ppr = erfa.ab(pnat, astrom["v"], astrom["em"], astrom["bm1"])

    pi = erfa.rxp(astrom["bpn"], ppr)

    ri, di = erfa.c2s(pi)
    return erfa.anp(ri), di


def prepare_earth_position_vel(time):
    from astropy.coordinates.solar_system import (
        get_body_barycentric,
        get_body_barycentric_posvel,
        solar_system_ephemeris,
    )


    ephemeris = solar_system_ephemeris.get()

    if ephemeris == "builtin":
        jd1, jd2 = get_jd12(time, "tdb")
        earth_pv_heliocentric, earth_pv = erfa.epv00(jd1, jd2)
        earth_heliocentric = earth_pv_heliocentric["p"]

    else:
        earth_p, earth_v = get_body_barycentric_posvel("earth", time)

        sun = get_body_barycentric("sun", time)
        earth_heliocentric = (earth_p - sun).get_xyz(xyz_axis=-1).to_value(u.au)

        earth_pv = pav2pv(
            earth_p.get_xyz(xyz_axis=-1).to_value(u.au),
            earth_v.get_xyz(xyz_axis=-1).to_value(u.au / u.d),
        )

    return earth_pv, earth_heliocentric


def get_offset_sun_from_barycenter(time, include_velocity=False, reverse=False):
    if include_velocity:
        from astropy.coordinates.solar_system import get_body_barycentric_posvel

        offset_pos, offset_vel = get_body_barycentric_posvel("sun", time)
        if reverse:
            offset_pos, offset_vel = -offset_pos, -offset_vel
        offset_vel = offset_vel.represent_as(CartesianDifferential)
        offset_pos = offset_pos.with_differentials(offset_vel)

    else:
        from astropy.coordinates.solar_system import get_body_barycentric

        offset_pos = get_body_barycentric("sun", time)
        if reverse:
            offset_pos = -offset_pos

    return offset_pos
