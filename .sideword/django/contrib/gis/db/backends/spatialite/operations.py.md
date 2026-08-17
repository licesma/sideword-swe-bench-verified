---
style: plain
---

## <module> {doc}

SQL functions reference lists:
https://web.archive.org/web/20130407175746/http://www.gaia-gis.it/gaia-sins/spatialite-sql-4.0.0.html
http://www.gaia-gis.it/gaia-sins/spatialite-sql-4.2.1.html


## SpatiaLiteOperations.length {trail}
OpenGis defines Length, but this conflicts with an SQLite reserved keyword

## SpatiaLiteOperations.union {trail}
OpenGis defines Union, but this conflicts with an SQLite reserved keyword

## SpatiaLiteOperations.gis_operators#key:contained {lead}
Returns true if B's bounding box completely contains A's bounding box.

## SpatiaLiteOperations.gis_operators#key:bbcontains {lead}
Returns true if A's bounding box completely contains B's bounding box.

## SpatiaLiteOperations.gis_operators#key:bboverlaps {lead}
Returns true if A's bounding box overlaps B's bounding box.

## SpatiaLiteOperations.gis_operators#key:same_as {lead}
These are implemented here as synonyms for Equals

## SpatiaLiteOperations.spatial_version {doc}
Determine the version of the SpatiaLite library.

## SpatiaLiteOperations.convert_extent {doc}

        Convert the polygon data received from SpatiaLite to min/max values.
        

## SpatiaLiteOperations.convert_geom {doc}

        Converts geometry WKT returned from a SpatiaLite aggregate.
        

## SpatiaLiteOperations.geo_db_type {doc}

        Returns None because geometry columns are added via the
        `AddGeometryColumn` stored procedure on SpatiaLite.
        

## SpatiaLiteOperations.get_distance {doc}

        Returns the distance parameters for the given geometry field,
        lookup value, and lookup type.  SpatiaLite only supports regular
        cartesian-based queries (no spheroid/sphere calculations for point
        geometries like PostGIS).
        

## SpatiaLiteOperations.get_geom_placeholder {doc}

        Provides a proper substitution value for Geometries that are not in the
        SRID of the field.  Specifically, this routine will substitute in the
        Transform() and GeomFromText() function call(s).
        

## SpatiaLiteOperations.get_geom_placeholder#if:hasattr(value, 'as_sql')/assign:sql, _ {lead}
No geometry value used for F expression, substitute in
the column name instead.

## SpatiaLiteOperations.get_geom_placeholder#if:hasattr(value, 'as_sql')/else/if:transform_value(value, f.srid)/return {lead}
Adding Transform() to the SQL placeholder.

## SpatiaLiteOperations._get_spatialite_func {doc}

        Helper routine for calling SpatiaLite functions and returning
        their result.
        Any error occurring in this method should be handled by the caller.
        

## SpatiaLiteOperations.geos_version {doc}
Returns the version of GEOS used by SpatiaLite as a string.

## SpatiaLiteOperations.proj4_version {doc}
Returns the version of the PROJ.4 library used by SpatiaLite.

## SpatiaLiteOperations.lwgeom_version {doc}
Return the version of LWGEOM library used by SpatiaLite.

## SpatiaLiteOperations.spatialite_version {doc}
Returns the SpatiaLite library version as a string.

## SpatiaLiteOperations.spatialite_version_tuple {doc}

        Returns the SpatiaLite version as a tuple (version string, major,
        minor, subminor).
        

## SpatiaLiteOperations.spatial_aggregate_name {doc}

        Returns the spatial aggregate SQL template and function for the
        given Aggregate instance.
        

## SpatiaLiteOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.
