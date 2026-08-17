---
style: plain
---

## SpatialRefSysMixin {doc}

    The SpatialRefSysMixin is a class used by the database-dependent
    SpatialRefSys objects to reduce redundant code.
    

## SpatialRefSysMixin.srs {doc}

        Returns a GDAL SpatialReference object.
        

## SpatialRefSysMixin.srs#if:hasattr(self, '_srs') {lead}
TODO: Is caching really necessary here?  Is complexity worth it?

## SpatialRefSysMixin.srs#if:hasattr(self, '_srs')/return {lead}
Returning a clone of the cached SpatialReference object.

## SpatialRefSysMixin.srs#if:hasattr(self, '_srs')/return {post}
Attempting to cache a SpatialReference object.

## SpatialRefSysMixin.srs#if:hasattr(self, '_srs')/else/try~1 {lead}
Trying to get from WKT first.

## SpatialRefSysMixin.ellipsoid {doc}

        Returns a tuple of the ellipsoid parameters:
        (semimajor axis, semiminor axis, and inverse flattening).
        

## SpatialRefSysMixin.name {doc}
Returns the projection name.

## SpatialRefSysMixin.spheroid {doc}
Returns the spheroid name for this spatial reference.

## SpatialRefSysMixin.datum {doc}
Returns the datum for this spatial reference.

## SpatialRefSysMixin.projected {doc}
Is this Spatial Reference projected?

## SpatialRefSysMixin.local {doc}
Is this Spatial Reference local?

## SpatialRefSysMixin.geographic {doc}
Is this Spatial Reference geographic?

## SpatialRefSysMixin.linear_name {doc}
Returns the linear units name.

## SpatialRefSysMixin.linear_units {doc}
Returns the linear units.

## SpatialRefSysMixin.angular_name {doc}
Returns the name of the angular units.

## SpatialRefSysMixin.angular_units {doc}
Returns the angular units.

## SpatialRefSysMixin.units {doc}
Returns a tuple of the units and the name.

## SpatialRefSysMixin.get_units {doc}

        Return a tuple of (unit_value, unit_name) for the given WKT without
        using any of the database fields.
        

## SpatialRefSysMixin.get_spheroid {doc}

        Class method used by GeometryField on initialization to
        retrieve the `SPHEROID[..]` parameters from the given WKT.
        

## SpatialRefSysMixin.get_spheroid#if:not string/else/if:len(sphere_params) == 3 {lead}
`string` parameter used to place in format acceptable by PostGIS

## SpatialRefSysMixin.__str__ {doc}

        Returns the string representation, a 'pretty' OGC WKT.
        
