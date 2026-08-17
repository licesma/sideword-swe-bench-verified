---
style: plain
---

## _srid_cache {lead}
Local cache of the spatial_ref_sys table, which holds SRID data for each
spatial database alias. This cache exists so that the database isn't queried
for SRID info each time a distance query is constructed.

## get_srid_info {doc}

    Return the units, unit name, and spheroid WKT associated with the
    given SRID from the `spatial_ref_sys` (or equivalent) spatial database
    table for the given database connection.  These results are cached.
    

## get_srid_info#try/assign:SpatialRefSys {lead}
The SpatialRefSys model for the spatial backend.

## BaseSpatialField {doc}

    The Base GIS Field.

    It's used as a base class for GeometryField and RasterField. Defines
    properties that are common to all GIS fields such as the characteristics
    of the spatial reference system of the field.
    

## BaseSpatialField.__init__ {doc}

        The initialization function for base spatial fields. Takes the following
        as keyword arguments:

        srid:
         The spatial reference system identifier, an OGC standard.
         Defaults to 4326 (WGS84).

        spatial_index:
         Indicates whether to create a spatial index.  Defaults to True.
         Set this instead of 'db_index' for geographic fields since index
         creation is different for geometry columns.
        

## BaseSpatialField.spatial_index {lead}
Setting the index flag with the value of the `spatial_index` keyword.

## BaseSpatialField.srid {lead}
Setting the SRID and getting the units.  Unit information must be
easily available in the field instance for distance queries.

## BaseSpatialField.__init__#assign:kwargs['verbose_name'] {lead}
Setting the verbose_name keyword argument with the positional
first parameter, so this works like normal fields.

## BaseSpatialField.deconstruct#assign:kwargs['srid'] {lead}
Always include SRID for less fragility; include spatial index if it's
not the default value.

## BaseSpatialField.geodetic {doc}

        Return true if this field's SRID corresponds with a coordinate
        system that uses non-projected units (e.g., latitude/longitude).
        

## BaseSpatialField.get_placeholder {doc}

        Return the placeholder for the spatial column for the
        given value.
        

## BaseSpatialField.get_srid {doc}

        Return the default SRID for the given geometry or raster, taking into
        account the SRID set for the field. For example, if the input geometry
        or raster doesn't have an SRID, then the SRID of the field will be
        returned.
        

## BaseSpatialField.get_srid#assign:srid {trail}
SRID of given geometry.

## BaseSpatialField.get_raster_prep_value {doc}

        Return a GDALRaster if conversion is successful, otherwise return None.
        

## BaseSpatialField.get_prep_value#if:isinstance(obj, GEOSGeometry) {lead}
When the input is not a geometry or raster, attempt to construct one
from the given string input.

## BaseSpatialField.get_prep_value#if:isinstance(obj, GEOSGeometry)/else/assign:is_candidate {lead}
Check if input is a candidate for conversion to raster or geometry.

## BaseSpatialField.get_prep_value#if:isinstance(obj, GEOSGeometry)/else/assign:raster {lead}
Try to convert the input to raster.

## BaseSpatialField.get_prep_value#assign:obj.srid {lead}
Assigning the SRID value.

## GeometryField {doc}

    The base Geometry field -- maps to the OpenGIS Specification Geometry type.
    

## GeometryField.geom_type {lead}
The OpenGIS Geometry name.

## GeometryField.__init__ {doc}

        The initialization function for geometry fields. In addition to the
        parameters from BaseSpatialField, it takes the following as keyword
        arguments:

        dim:
         The number of dimensions for this geometry.  Defaults to 2.

        extent:
         Customize the extent, in a 4-tuple of WGS 84 coordinates, for the
         geometry field entry in the `USER_SDO_GEOM_METADATA` table.  Defaults
         to (-180.0, -90.0, 180.0, 90.0).

        tolerance:
         Define the tolerance, in meters, to use for the geometry field
         entry in the `USER_SDO_GEOM_METADATA` table.  Defaults to 0.05.
        

## GeometryField.dim {lead}
Setting the dimension of the geometry field.

## GeometryField.geography {lead}
Is this a geography rather than a geometry column?

## GeometryField._extent {lead}
Oracle-specific private attributes for creating the entry in
`USER_SDO_GEOM_METADATA`

## GeometryField.deconstruct#if:self.dim != 2 {lead}
Include kwargs if they're not the default values.

## GeometryField.contribute_to_class#call:setattr {lead}
Setup for lazy-instantiated Geometry object.

## GeometryField.select_format {doc}

        Return the selection format string, depending on the requirements
        of the spatial backend. For example, Oracle and MySQL require custom
        selection formats in order to retrieve geometries in OGC WKB.
        

## PointField {lead}
The OpenGIS Geometry Type Fields

## ExtentField {doc}
Used as a return value from an extent aggregate

## RasterField {doc}

    Raster field for GeoDjango -- evaluates into GDALRaster objects.
    

## RasterField._check_connection#if:not connection.features.gis_enabled or not connection.features.supports_raster {lead}
Make sure raster fields are used only on backends with raster support.

## RasterField.contribute_to_class#call:setattr {lead}
Setup for lazy-instantiated Raster object. For large querysets, the
instantiation of all GDALRasters can potentially be expensive. This
delays the instantiation of the objects to the moment of evaluation
of the raster attribute.
