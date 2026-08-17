---
style: plain
---

## BaseSpatialOperations {doc}

    This module holds the base `BaseSpatialBackend` object, which is
    instantiated by each spatial database backend with the features
    it has.
    

## BaseSpatialOperations.postgis {lead}
Quick booleans for the type of this spatial backend, and
an attribute for the spatial database version tuple (if applicable)

## BaseSpatialOperations.select {lead}
How the geometry column should be selected.

## BaseSpatialOperations.geography {lead}
Does the spatial database have a geometry or geography type?

## BaseSpatialOperations.disallowed_aggregates {lead}
Aggregates

## BaseSpatialOperations.function_names {lead}
Mapping between Django function names and backend names, when names do not
match; used in spatial_function_name().

## BaseSpatialOperations.unsupported_functions {lead}
Blacklist/set of known unsupported functions of the backend

## BaseSpatialOperations.geohash {lead}
Serialization

## BaseSpatialOperations.from_text {lead}
Constructors

## BaseSpatialOperations.convert_extent {lead}
Default conversion functions for aggregates; will be overridden if implemented
for the spatial backend.

## BaseSpatialOperations.geo_quote_name {lead}
For quoting column values, rather than columns.

## BaseSpatialOperations.geo_db_type {lead}
GeometryField operations

## BaseSpatialOperations.geo_db_type {doc}

        Returns the database column type for the geometry field on
        the spatial backend.
        

## BaseSpatialOperations.get_distance {doc}

        Returns the distance parameters for the given geometry field,
        lookup value, and lookup type.
        

## BaseSpatialOperations.get_geom_placeholder {doc}

        Returns the placeholder for the given geometry field with the given
        value.  Depending on the spatial backend, the placeholder may contain a
        stored procedure call to the transformation function of the spatial
        backend.
        

## BaseSpatialOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.
