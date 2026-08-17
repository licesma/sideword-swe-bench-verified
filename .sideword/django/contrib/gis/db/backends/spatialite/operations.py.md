---
style: plain
---

## <module> {doc}

SQL functions reference lists:
https://www.gaia-gis.it/gaia-sins/spatialite-sql-4.3.0.html


## SpatiaLiteOperations.gis_operators#key:equals {lead}
Binary predicates

## SpatiaLiteOperations.gis_operators#key:contained {lead}
Returns true if B's bounding box completely contains A's bounding box.

## SpatiaLiteOperations.gis_operators#key:bbcontains {lead}
Returns true if A's bounding box completely contains B's bounding box.

## SpatiaLiteOperations.gis_operators#key:bboverlaps {lead}
Returns true if A's bounding box overlaps B's bounding box.

## SpatiaLiteOperations.gis_operators#key:same_as {lead}
These are implemented here as synonyms for Equals

## SpatiaLiteOperations.gis_operators#key:dwithin {lead}
Distance predicates

## SpatiaLiteOperations.spatial_version {doc}
Determine the version of the SpatiaLite library.

## SpatiaLiteOperations.convert_extent {doc}

        Convert the polygon data received from SpatiaLite to min/max values.
        

## SpatiaLiteOperations.geo_db_type {doc}

        Return None because geometry columns are added via the
        `AddGeometryColumn` stored procedure on SpatiaLite.
        

## SpatiaLiteOperations.get_distance {doc}

        Return the distance parameters for the given geometry field,
        lookup value, and lookup type.
        

## SpatiaLiteOperations._get_spatialite_func {doc}

        Helper routine for calling SpatiaLite functions and returning
        their result.
        Any error occurring in this method should be handled by the caller.
        

## SpatiaLiteOperations.geos_version {doc}
Return the version of GEOS used by SpatiaLite as a string.

## SpatiaLiteOperations.proj_version {doc}
Return the version of the PROJ library used by SpatiaLite.

## SpatiaLiteOperations.lwgeom_version {doc}
Return the version of LWGEOM library used by SpatiaLite.

## SpatiaLiteOperations.rttopo_version {doc}
Return the version of RTTOPO library used by SpatiaLite.

## SpatiaLiteOperations.geom_lib_version {doc}

        Return the version of the version-dependant geom library used by
        SpatiaLite.
        

## SpatiaLiteOperations.spatialite_version {doc}
Return the SpatiaLite library version as a string.

## SpatiaLiteOperations.spatialite_version_tuple {doc}

        Return the SpatiaLite version as a tuple (version string, major,
        minor, subminor).
        

## SpatiaLiteOperations.spatial_aggregate_name {doc}

        Return the spatial aggregate SQL template and function for the
        given Aggregate instance.
        

## SpatiaLiteOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.
