---
style: plain
---

## _srid_cache {lead}
Local cache of the spatial_ref_sys table, which holds SRID data for each
spatial database alias. This cache exists so that the database isn't queried
for SRID info each time a distance query is constructed.

## get_srid_info {doc}

    Returns the units, unit name, and spheroid WKT associated with the
    given SRID from the `spatial_ref_sys` (or equivalent) spatial database
    table for the given database connection.  These results are cached.
    

## get_srid_info#try/assign:SpatialRefSys {lead}
The SpatialRefSys model for the spatial backend.

## get_srid_info#try/except:NotImplementedError/return {lead}
No `spatial_ref_sys` table in spatial backend (e.g., MySQL).

## get_srid_info#if:connection.alias not in _srid_cache/assign:_srid_cache[connection.alias] {lead}
Initialize SRID dictionary for database if it doesn't exist.

## get_srid_info#if:srid not in _srid_cache[connection.alias]/assign:sr {lead}
Use `SpatialRefSys` model to query for spatial reference info.

## GeoSelectFormatMixin.select_format {doc}

        Returns the selection format string, depending on the requirements
        of the spatial backend.  For example, Oracle and MySQL require custom
        selection formats in order to retrieve geometries in OGC WKT. For all
        other fields a simple '%s' format string is returned.
        

## GeoSelectFormatMixin.select_format#if:connection.ops.select/assign:sel_fmt {lead}
This allows operations to be done on fields in the SELECT,
overriding their values -- used by the Oracle and MySQL
spatial backends to get database values as WKT, and by the
`transform` method.

## BaseSpatialField {doc}

    The Base GIS Field.

    It's used as a base class for GeometryField and RasterField. Defines
    properties that are common to all GIS fields such as the characteristics
    of the spatial reference system of the field.
    

## BaseSpatialField.geodetic_units {lead}
Geodetic units.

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

## BaseSpatialField._get_srid_info {lead}
The following functions are used to get the units, their name, and
the spheroid corresponding to the SRID of the BaseSpatialField.

## BaseSpatialField._get_srid_info#assign:self._units, self._units_name, self._spheroid {lead}
Get attributes from `get_srid_info`.

## BaseSpatialField.geodetic {doc}

        Returns true if this field's SRID corresponds with a coordinate
        system that uses non-projected units (e.g., latitude/longitude).
        

## BaseSpatialField.geodetic#return {lead}
Some backends like MySQL cannot determine units name. In that case,
test if srid is 4326 (WGS84), even if this is over-simplification.

## BaseSpatialField.get_placeholder {doc}

        Returns the placeholder for the spatial column for the
        given value.
        

## BaseSpatialField.get_srid {doc}

        Return the default SRID for the given geometry or raster, taking into
        account the SRID set for the field. For example, if the input geometry
        or raster doesn't have an SRID, then the SRID of the field will be
        returned.
        

## BaseSpatialField.get_srid#assign:srid {trail}
SRID of given geometry.

## BaseSpatialField.get_db_prep_save {doc}

        Prepare the value for saving in the database.
        

## BaseSpatialField.get_raster_prep_value {doc}

        Return a GDALRaster if conversion is successful, otherwise return None.
        

## BaseSpatialField.get_prep_value {doc}

        Spatial lookup values are either a parameter that is (or may be
        converted to) a geometry or raster, or a sequence of lookup values
        that begins with a geometry or raster. This routine sets up the
        geometry or raster value properly and preserves any other lookup
        parameters.
        

## BaseSpatialField.get_prep_value#if:isinstance(value, (Expression, bool)) {lead}
For IsValid lookups, boolean values are allowed.

## BaseSpatialField.get_prep_value#if:isinstance(obj, Geometry) {lead}
When the input is not a geometry or raster, attempt to construct one
from the given string input.

## BaseSpatialField.get_prep_value#if:isinstance(obj, Geometry)/else/assign:is_candidate {lead}
Check if input is a candidate for conversion to raster or geometry.

## BaseSpatialField.get_prep_value#if:isinstance(obj, Geometry)/else/assign:raster {lead}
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

## GeometryField.get_distance {lead}
\### Routines specific to GeometryField ###

## GeometryField.get_distance {doc}

        Returns a distance number in units of the field.  For example, if
        `D(km=1)` was passed in and the units of the field were in meters,
        then 1000 would be returned.
        

## GeometryField.contribute_to_class {lead}
\### Routines overloaded from Field ###

## GeometryField.contribute_to_class#call:setattr {lead}
Setup for lazy-instantiated Geometry object.

## GeometryField._get_db_prep_lookup {doc}

        Prepare for the database lookup, and return any spatial parameters
        necessary for the query.  This includes wrapping any geometry
        parameters with a backend-specific adapter and formatting any distance
        parameters into the correct units for the coordinate system of the
        field.

        Only used by the deprecated GeoQuerySet and to be
        RemovedInDjango20Warning.
        

## GeometryField._get_db_prep_lookup#if:isinstance(value, (tuple, list)) {lead}
Populating the parameters list, and wrapping the Geometry
with the Adapter of the spatial backend.

## GeometryField._get_db_prep_lookup#if:isinstance(value, (tuple, list))/assign:params~2 {lead}
Getting the distance parameter in the units of the field.

## PointField {lead}
The OpenGIS Geometry Type Fields

## ExtentField {doc}
Used as a return value from an extent aggregate

## RasterField {doc}

    Raster field for GeoDjango -- evaluates into GDALRaster objects.
    

## RasterField._check_connection#if:not connection.features.gis_enabled or not connection.features.supports_raster {lead}
Make sure raster fields are used only on backends with raster support.

## RasterField.get_db_prep_value#if:not prepared {lead}
Prepare raster for writing to database.

## RasterField.contribute_to_class#call:setattr {lead}
Setup for lazy-instantiated Raster object. For large querysets, the
instantiation of all GDALRasters can potentially be expensive. This
delays the instantiation of the objects to the moment of evaluation
of the raster attribute.
