---
style: plain
---

## <module> {doc}

 This module contains the spatial lookup types, and the `get_geo_where_clause`
 routine for Oracle Spatial.

 Please note that WKT support is broken on the XE version, and thus
 this backend will not work on such platforms.  Specifically, XE lacks
 support for an internal JVM, and Java libraries are required to use
 the WKT constructors.


## OracleOperations.select {lead}
We want to get SDO Geometries as WKT because it is much easier to
instantiate GEOS proxies from WKT than SDO_GEOMETRY(...) strings.
However, this adversely affects performance (i.e., Java is called
to convert to WKT on every query).  If someone wishes to write a
SDO_GEOMETRY(...) parser in Python, let me know =)

## OracleOperations.gis_operators#key:intersects/arg:func {trail}
TODO: Is this really the same as ST_Intersects()?

## OracleOperations.gis_operators#key:relate {trail}
Oracle uses a different syntax, e.g., 'mask=inside+touch'

## OracleOperations.convert_extent#if:clob/assign:ext_geom {lead}
Generally, Oracle returns a polygon for the extent -- however,
it can return a single point if there's only one Point in the
table.

## OracleOperations.convert_extent#if:clob/if:gtype == 'Polygon'/assign:shell {lead}
Construct the 4-tuple from the coordinates in the polygon.

## OracleOperations.geo_db_type {doc}

        Returns the geometry database type for Oracle.  Unlike other spatial
        backends, no stored procedure is necessary and it's the same for all
        geometry types.
        

## OracleOperations.get_distance {doc}

        Returns the distance parameters given the value and the lookup type.
        On Oracle, geometry columns with a geodetic coordinate system behave
        implicitly like a geography column, and thus meters will be used as
        the distance parameter on them.
        

## OracleOperations.get_distance#if:lookup_type == 'dwithin' {lead}
dwithin lookups on Oracle require a special string parameter
that starts with "distance=".

## OracleOperations.get_geom_placeholder {doc}

        Provides a proper substitution value for Geometries that are not in the
        SRID of the field.  Specifically, this routine will substitute in the
        SDO_CS.TRANSFORM() function call.
        

## OracleOperations.get_geom_placeholder#if:hasattr(value, 'as_sql')/assign:sql, _ {lead}
No geometry value used for F expression, substitute in
the column name instead.

## OracleOperations.spatial_aggregate_name {doc}

        Returns the spatial aggregate SQL name.
        

## OracleOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.

## OracleOperations.modify_insert_params {doc}
Drop out insert parameters for NULL placeholder. Needed for Oracle Spatial
        backend due to #10888.
        
