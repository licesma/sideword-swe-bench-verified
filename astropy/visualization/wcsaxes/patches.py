

import numpy as np
from matplotlib.patches import Polygon

from ... import units as u
from ...coordinates.representation import UnitSphericalRepresentation
from ...coordinates.matrix_utilities import rotation_matrix, matrix_product


__all__ = ['SphericalCircle']


def _rotate_polygon(lon, lat, lon0, lat0):

    polygon = UnitSphericalRepresentation(lon=lon, lat=lat)

    m1 = rotation_matrix(-(0.5 * np.pi * u.radian - lat0), axis='y')
    m2 = rotation_matrix(-lon0, axis='z')
    transform_matrix = matrix_product(m2, m1)

    polygon = polygon.to_cartesian()
    polygon = polygon.transform(transform_matrix)
    polygon = UnitSphericalRepresentation.from_cartesian(polygon)

    return polygon.lon, polygon.lat


class SphericalCircle(Polygon):

    def __init__(self, center, radius, resolution=100, vertex_unit=u.degree, **kwargs):

        longitude, latitude = center

        lon = np.linspace(0., 2 * np.pi, resolution + 1)[:-1] * u.radian
        lat = np.repeat(0.5 * np.pi - radius.to_value(u.radian), resolution) * u.radian

        lon, lat = _rotate_polygon(lon, lat, longitude, latitude)

        lon = lon.to_value(vertex_unit)
        lat = lat.to_value(vertex_unit)

        vertices = np.array([lon, lat]).transpose()

        super().__init__(vertices, **kwargs)
