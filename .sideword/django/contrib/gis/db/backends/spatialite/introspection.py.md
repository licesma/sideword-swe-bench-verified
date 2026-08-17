---
style: plain
---

## GeoFlexibleFieldLookupDict {doc}

    Subclass that includes updates the `base_data_types_reverse` dict
    for geometry field types.
    

## SpatiaLiteIntrospection.get_geometry_type#with:self.connection.cursor()/call:cursor.execute {lead}
Querying the `geometry_columns` table to get additional metadata.

## SpatiaLiteIntrospection.get_geometry_type#with:self.connection.cursor()/assign:ogr_type {lead}
OGRGeomType does not require GDAL and makes it easy to convert
from OGC geom type name to Django field.

## SpatiaLiteIntrospection.get_geometry_type#with:self.connection.cursor()/if:isinstance(ogr_type, int) and ogr_type > 1000/assign:ogr_type {lead}
SpatiaLite uses SFSQL 1.2 offsets 1000 (Z), 2000 (M), and
3000 (ZM) to indicate the presence of higher dimensional
coordinates (M not yet supported by Django).

## SpatiaLiteIntrospection.get_geometry_type#with:self.connection.cursor()/assign:dim {lead}
Getting any GeometryField keyword arguments that are not the default.
