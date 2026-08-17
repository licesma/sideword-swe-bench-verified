
__all__ = ['angular_separation', 'position_angle', 'offset_by',
           'golden_spiral_grid', 'uniform_spherical_random_surface',
           'uniform_spherical_random_volume']

import numpy as np

import astropy.units as u
from astropy.coordinates.representation import (
    UnitSphericalRepresentation,
    SphericalRepresentation)


def angular_separation(lon1, lat1, lon2, lat2):

    sdlon = np.sin(lon2 - lon1)
    cdlon = np.cos(lon2 - lon1)
    slat1 = np.sin(lat1)
    slat2 = np.sin(lat2)
    clat1 = np.cos(lat1)
    clat2 = np.cos(lat2)

    num1 = clat2 * sdlon
    num2 = clat1 * slat2 - slat1 * clat2 * cdlon
    denominator = slat1 * slat2 + clat1 * clat2 * cdlon

    return np.arctan2(np.hypot(num1, num2), denominator)


def position_angle(lon1, lat1, lon2, lat2):
    from .angles import Angle

    deltalon = lon2 - lon1
    colat = np.cos(lat2)

    x = np.sin(lat2) * np.cos(lat1) - colat * np.sin(lat1) * np.cos(deltalon)
    y = np.sin(deltalon) * colat

    return Angle(np.arctan2(y, x), u.radian).wrap_at(360*u.deg)


def offset_by(lon, lat, posang, distance):
    from .angles import Angle


    cos_a = np.cos(distance)
    sin_a = np.sin(distance)
    cos_c = np.sin(lat)
    sin_c = np.cos(lat)
    cos_B = np.cos(posang)
    sin_B = np.sin(posang)

    cos_b = cos_c * cos_a + sin_c * sin_a * cos_B
    xsin_A = sin_a * sin_B * sin_c
    xcos_A = cos_a - cos_b * cos_c

    A = Angle(np.arctan2(xsin_A, xcos_A), u.radian)
    small_sin_c = sin_c < 1e-12
    if small_sin_c.any():
        A_pole = (90*u.deg + cos_c*(90*u.deg-Angle(posang, u.radian))).to(u.rad)
        if A.shape:
            small_sin_c = np.broadcast_to(small_sin_c, A.shape)
            A[small_sin_c] = A_pole[small_sin_c]
        else:
            A = A_pole

    outlon = (Angle(lon, u.radian) + A).wrap_at(360.0*u.deg).to(u.deg)
    outlat = Angle(np.arcsin(cos_b), u.radian).to(u.deg)

    return outlon, outlat


def golden_spiral_grid(size):
    golden_r = (1 + 5**0.5) / 2

    grid = np.arange(0, size, dtype=float) + 0.5
    lon = 2*np.pi / golden_r * grid * u.rad
    lat = np.arcsin(1 - 2 * grid / size) * u.rad

    return UnitSphericalRepresentation(lon, lat)


def uniform_spherical_random_surface(size=1):

    rng = np.random

    lon = rng.uniform(0, 2*np.pi, size) * u.rad
    lat = np.arcsin(rng.uniform(-1, 1, size=size)) * u.rad

    return UnitSphericalRepresentation(lon, lat)


def uniform_spherical_random_volume(size=1, max_radius=1):
    rng = np.random

    usph = uniform_spherical_random_surface(size=size)

    r = np.cbrt(rng.uniform(size=size)) * u.Quantity(max_radius, copy=False)
    return SphericalRepresentation(usph.lon, usph.lat, r)


from astropy.utils.decorators import deprecated
from astropy.coordinates import angle_formats
__old_angle_utilities_funcs = ['check_hms_ranges', 'degrees_to_dms',
                               'degrees_to_string', 'dms_to_degrees',
                               'format_exception', 'hms_to_degrees',
                               'hms_to_dms', 'hms_to_hours',
                               'hms_to_radians', 'hours_to_decimal',
                               'hours_to_hms', 'hours_to_radians',
                               'hours_to_string', 'parse_angle',
                               'radians_to_degrees', 'radians_to_dms',
                               'radians_to_hms', 'radians_to_hours',
                               'sexagesimal_to_string']
for funcname in __old_angle_utilities_funcs:
    vars()[funcname] = deprecated(name='astropy.coordinates.angle_utilities.' + funcname,
                                  alternative='astropy.coordinates.angle_formats.' + funcname,
                                  since='v4.3')(getattr(angle_formats, funcname))
