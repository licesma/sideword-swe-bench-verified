

import warnings

import numpy as np
from matplotlib.patches import Polygon

from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.coordinates.matrix_utilities import rotation_matrix
from astropy.coordinates.representation import (
    SphericalRepresentation,
    UnitSphericalRepresentation,
)
from astropy.utils.exceptions import AstropyUserWarning

__all__ = ["Quadrangle", "SphericalCircle"]

Polygon.__init__.__doc__ = Polygon.__init__.__doc__.replace(
    "`.CapStyle`", "``matplotlib._enums.CapStyle``"
)
Polygon.__init__.__doc__ = Polygon.__init__.__doc__.replace(
    "`.JoinStyle`", "``matplotlib._enums.JoinStyle``"
)
Polygon.set_capstyle.__doc__ = Polygon.set_capstyle.__doc__.replace(
    "`.CapStyle`", "``matplotlib._enums.CapStyle``"
)
Polygon.set_joinstyle.__doc__ = Polygon.set_joinstyle.__doc__.replace(
    "`.JoinStyle`", "``matplotlib._enums.JoinStyle``"
)


def _rotate_polygon(lon, lat, lon0, lat0):
    polygon = UnitSphericalRepresentation(lon=lon, lat=lat)

    transform_matrix = rotation_matrix(-lon0, axis="z") @ rotation_matrix(
        -(0.5 * np.pi * u.radian - lat0), axis="y"
    )

    polygon = polygon.to_cartesian()
    polygon = polygon.transform(transform_matrix)
    polygon = UnitSphericalRepresentation.from_cartesian(polygon)

    return polygon.lon, polygon.lat


class SphericalCircle(Polygon):

    def __init__(self, center, radius, resolution=100, vertex_unit=u.degree, **kwargs):
        if isinstance(center, SkyCoord):
            rep_type = center.representation_type
            if not issubclass(
                rep_type, (SphericalRepresentation, UnitSphericalRepresentation)
            ):
                warnings.warn(
                    f"Received `center` of representation type {rep_type} "
                    "will be converted to SphericalRepresentation ",
                    AstropyUserWarning,
                )
            longitude, latitude = center.spherical.lon, center.spherical.lat
        else:
            longitude, latitude = center

        lon = np.linspace(0.0, 2 * np.pi, resolution + 1)[:-1] * u.radian
        lat = np.repeat(0.5 * np.pi - radius.to_value(u.radian), resolution) * u.radian

        lon, lat = _rotate_polygon(lon, lat, longitude, latitude)

        lon = lon.to_value(vertex_unit)
        lat = lat.to_value(vertex_unit)

        vertices = np.array([lon, lat]).transpose()

        super().__init__(vertices, **kwargs)


class Quadrangle(Polygon):

    def __init__(
        self, anchor, width, height, resolution=100, vertex_unit=u.degree, **kwargs
    ):
        longitude, latitude = u.Quantity(anchor).to_value(vertex_unit)

        width = width.to_value(vertex_unit)
        height = height.to_value(vertex_unit)

        lon_seq = longitude + np.linspace(0, width, resolution + 1)
        lat_seq = latitude + np.linspace(0, height, resolution + 1)

        lon = np.concatenate(
            [
                lon_seq[:-1],
                np.repeat(lon_seq[-1], resolution),
                np.flip(lon_seq[1:]),
                np.repeat(lon_seq[0], resolution),
            ]
        )
        lat = np.concatenate(
            [
                np.repeat(lat_seq[0], resolution),
                lat_seq[:-1],
                np.repeat(lat_seq[-1], resolution),
                np.flip(lat_seq[1:]),
            ]
        )

        vertices = np.array([lon, lat]).transpose()

        super().__init__(vertices, **kwargs)
