---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _rotate_polygon {doc}

    Given a polygon with vertices defined by (lon, lat), rotate the polygon
    such that the North pole of the spherical coordinates is now at (lon0,
    lat0). Therefore, to end up with a polygon centered on (lon0, lat0), the
    polygon should initially be drawn around the North pole.
    

## _rotate_polygon#assign:polygon~1 {lead}
Create a representation object

## _rotate_polygon#assign:m1 {lead}
Determine rotation matrix to make it so that the circle is centered
on the correct longitude/latitude.

## _rotate_polygon#assign:polygon~2 {lead}
Apply 3D rotation

## SphericalCircle {doc}

    Create a patch representing a spherical circle - that is, a circle that is
    formed of all the points that are within a certain angle of the central
    coordinates on a sphere. Here we assume that latitude goes from -90 to +90

    This class is needed in cases where the user wants to add a circular patch
    to a celestial image, since otherwise the circle will be distorted, because
    a fixed interval in longitude corresponds to a different angle on the sky
    depending on the latitude.

    Parameters
    ----------
    center : tuple or `~astropy.units.Quantity`
        This can be either a tuple of two `~astropy.units.Quantity` objects, or
        a single `~astropy.units.Quantity` array with two elements.
    radius : `~astropy.units.Quantity`
        The radius of the circle
    resolution : int, optional
        The number of points that make up the circle - increase this to get a
        smoother circle.
    vertex_unit : `~astropy.units.Unit`
        The units in which the resulting polygon should be defined - this
        should match the unit that the transformation (e.g. the WCS
        transformation) expects as input.

    Notes
    -----
    Additional keyword arguments are passed to `~matplotlib.patches.Polygon`
    

## SphericalCircle.__init__#assign:longitude, latitude {lead}
Extract longitude/latitude, either from a tuple of two quantities, or
a single 2-element Quantity.

## SphericalCircle.__init__#assign:lon~1 {lead}
Start off by generating the circle around the North pole

## SphericalCircle.__init__#assign:lon~2 {lead}
Extract new longitude/latitude in the requested units

## SphericalCircle.__init__#assign:vertices {lead}
Create polygon vertices
