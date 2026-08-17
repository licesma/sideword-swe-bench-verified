---
style: plain
---

## PostGISIntrospection.postgis_oid_lookup {trail}
Populated when introspection is performed.

## PostGISIntrospection.get_field_type#if:not self.postgis_oid_lookup/with:self.connection.cursor() {lead}
Query PostgreSQL's pg_type table to determine the OID integers
for the PostGIS data types used in reverse lookup (the integers
may be different across versions). To prevent unnecessary
requests upon connection initialization, the `data_types_reverse`
dictionary isn't updated until introspection is performed here.

## PostGISIntrospection.get_geometry_type {doc}

        The geometry type OID used by PostGIS does not indicate the particular
        type of field that a geometry column is (e.g., whether it's a
        PointField or a PolygonField).  Thus, this routine queries the PostGIS
        metadata tables to determine the geometry type.
        

## PostGISIntrospection.get_geometry_type#with:self.connection.cursor()/assign:field_type {lead}
OGRGeomType does not require GDAL and makes it easy to convert
from OGC geom type name to Django field.

## PostGISIntrospection.get_geometry_type#with:self.connection.cursor()/assign:field_params {lead}
Getting any GeometryField keyword arguments that are not the default.
