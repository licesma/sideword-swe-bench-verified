---
style: plain
---

## PostGISIntrospection.postgis_types_reverse {lead}
Reverse dictionary for PostGIS geometry types not populated until
introspection is actually performed.

## PostGISIntrospection._get_indexes_query {lead}
Overridden from parent to include raster indices in retrieval.
Raster indices have pg_index.indkey value 0 because they are an
expression over the raster column through the ST_ConvexHull function.
So the default query has to be adapted to include raster indices.

## PostGISIntrospection.get_postgis_types {doc}

        Returns a dictionary with keys that are the PostgreSQL object
        identification integers for the PostGIS geometry and/or
        geography types (if supported).
        

## PostGISIntrospection.get_postgis_types#assign:field_types/item:('geography', ('GeometryField', {'geography': True})) {lead}
The value for the geography type is actually a tuple
to pass in the `geography=True` keyword to the field
definition.

## PostGISIntrospection.get_postgis_types#assign:oid_sql {lead}
The OID integers associated with the geometry type may
be different across versions; hence, this is why we have
to query the PostgreSQL pg_type table corresponding to the
PostGIS custom data types.

## PostGISIntrospection.get_field_type#if:not self.postgis_types_reverse/assign:self.postgis_types_reverse {lead}
If the PostGIS types reverse dictionary is not populated, do so
now.  In order to prevent unnecessary requests upon connection
initialization, the `data_types_reverse` dictionary is not updated
with the PostGIS custom types until introspection is actually
performed -- in other words, when this function is called.

## PostGISIntrospection.get_geometry_type {doc}

        The geometry type OID used by PostGIS does not indicate the particular
        type of field that a geometry column is (e.g., whether it's a
        PointField or a PolygonField).  Thus, this routine queries the PostGIS
        metadata tables to determine the geometry type,
        

## PostGISIntrospection.get_geometry_type#try/try/call:cursor.execute {lead}
First seeing if this geometry column is in the `geometry_columns`

## PostGISIntrospection.get_geometry_type#try/assign:field_type {lead}
OGRGeomType does not require GDAL and makes it easy to convert
from OGC geom type name to Django field.

## PostGISIntrospection.get_geometry_type#try/assign:dim {lead}
Getting any GeometryField keyword arguments that are not the default.
