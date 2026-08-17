---
style: plain
---

## BILATERAL {lead}
Identifier to mark raster lookups as bilateral.

## PostGISOperator.geography {lead}
Only a subset of the operators and functions are available for the
geography type.

## PostGISOperator.raster {lead}
Only a subset of the operators and functions are available for the
raster type. Lookups that don't suport raster will be converted to
polygons. If the raster argument is set to BILATERAL, then the
operator cannot handle mixed geom-raster lookups.

## PostGISOperator.check_raster#if:isinstance(lookup.rhs, (tuple, list)) {lead}
Get rhs value.

## PostGISOperator.check_raster#assign:lhs_is_raster {lead}
Check which input is a raster.

## PostGISOperator.check_raster#if:lookup.band_lhs is not None and lhs_is_raster {lead}
Look for band indices and inject them if provided.

## PostGISOperator.check_raster#if:not self.raster or spheroid {lead}
Convert rasters to polygons if necessary.

## PostGISOperator.check_raster#if:not self.raster or spheroid/if:lhs_is_raster {lead}
Operators without raster support.

## PostGISOperator.check_raster#if:not self.raster or spheroid/elif:self.raster == BILATERAL/if:lhs_is_raster and not rhs_is_raster {lead}
Operators with raster support but don't support mixed (rast-geom)
lookups.

## PostGISDistanceOperator.as_sql#if:not lookup.lhs.output_field.geography and lookup.lhs.output_field.geodetic(connection)/if:len(lookup.rhs) == 3 and lookup.rhs[-1] == 'spheroid'/call:sql_params.insert {lead}
Using distance_spheroid requires the spheroid of the field as
a parameter.

## PostGISOperations.gis_operators#key:exact/arg:op {trail}
alias of same_as

## PostGISOperations.spatial_version {doc}
Determine the version of the PostGIS library.

## PostGISOperations.spatial_version#if:hasattr(settings, 'POSTGIS_VERSION') {lead}
Trying to get the PostGIS version because the function
signatures will depend on the version used.  The cost
here is a database query to determine the version, which
can be mitigated by setting `POSTGIS_VERSION` with a 3-tuple
comprising user-supplied values for the major, minor, and
subminor revision of PostGIS.

## PostGISOperations.spatial_version#if:hasattr(settings, 'POSTGIS_VERSION')/else/call:self._get_postgis_func {lead}
Run a basic query to check the status of the connection so we're
sure we only raise the error below if the problem comes from
PostGIS and not from PostgreSQL itself (see #24862).

## PostGISOperations.convert_extent {doc}

        Returns a 4-tuple extent for the `Extent` aggregate by converting
        the bounding box text returned by PostGIS (`box` argument), for
        example: "BOX(-90.0 30.0, -85.0 40.0)".
        

## PostGISOperations.convert_extent3d {doc}

        Returns a 6-tuple extent for the `Extent3D` aggregate by converting
        the 3d bounding-box text returned by PostGIS (`box3d` argument), for
        example: "BOX3D(-90.0 30.0 1, -85.0 40.0 2)".
        

## PostGISOperations.convert_geom {doc}

        Converts the geometry returned from PostGIS aggregates.
        

## PostGISOperations.geo_db_type {doc}

        Return the database field type for the given spatial field.
        

## PostGISOperations.geo_db_type#if:f.dim == 3 {lead}
Type-based geometries.
TODO: Support 'M' extension.

## PostGISOperations.get_distance {doc}

        Retrieve the distance parameters for the given geometry field,
        distance lookup value, and the distance lookup type.

        This is the most complex implementation of the spatial backends due to
        what is supported on geodetic geometry columns vs. what's available on
        projected geometry columns.  In addition, it has to take into account
        the geography column type.
        

## PostGISOperations.get_distance#assign:value {lead}
Getting the distance parameter

## PostGISOperations.get_distance#assign:geodetic {lead}
Shorthand boolean flags.

## PostGISOperations.get_distance#if:isinstance(value, Distance)/else/assign:dist_param {lead}
Assuming the distance is in the units of the field.

## PostGISOperations.get_distance#if:handle_spheroid and len(dist_val) > 1 {lead}
handle_spheroid *might* be dropped in Django 2.0 as PostGISDistanceOperator
also handles it (#25524).

## PostGISOperations.get_distance#if:handle_spheroid and len(dist_val) > 1/if:not geography and geodetic and lookup_type != 'dwithin' and option == 'spheroid'/call:params.insert {lead}
using distance_spheroid requires the spheroid of the field as
a parameter.

## PostGISOperations.get_geom_placeholder {doc}

        Provide a proper substitution value for Geometries or rasters that are
        not in the SRID of the field. Specifically, this routine will
        substitute in the ST_Transform() function call.
        

## PostGISOperations.get_geom_placeholder#if:value is None {lead}
Get the srid for this object

## PostGISOperations.get_geom_placeholder#if:value_srid is None or value_srid == f.srid {lead}
Adding Transform() to the SQL placeholder if the value srid
is not equal to the field srid.

## PostGISOperations.get_geom_placeholder#if:hasattr(value, 'as_sql')/assign:sql, _ {lead}
If this is an F expression, then we don't really want
a placeholder and instead substitute in the column
of the expression.

## PostGISOperations._get_postgis_func {doc}

        Helper routine for calling PostGIS functions and returning their result.
        

## PostGISOperations._get_postgis_func#with:self.connection.temporary_connection() {lead}
Close out the connection.  See #9437.

## PostGISOperations.postgis_geos_version {doc}
Returns the version of the GEOS library used with PostGIS.

## PostGISOperations.postgis_lib_version {doc}
Returns the version number of the PostGIS library used with PostgreSQL.

## PostGISOperations.postgis_proj_version {doc}
Returns the version of the PROJ.4 library used with PostGIS.

## PostGISOperations.postgis_version {doc}
Returns PostGIS version number and compile-time options.

## PostGISOperations.postgis_full_version {doc}
Returns PostGIS version number and compile-time options.

## PostGISOperations.postgis_version_tuple {doc}

        Returns the PostGIS version as a tuple (version string, major,
        minor, subminor).
        

## PostGISOperations.postgis_version_tuple#assign:version {lead}
Getting the PostGIS version

## PostGISOperations.proj_version_tuple {doc}

        Return the version of PROJ.4 used by PostGIS as a tuple of the
        major, minor, and subminor release numbers.
        

## PostGISOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.

## PostGISOperations.parse_raster {lead}
Methods to convert between PostGIS rasters and dicts that are
readable by GDALRaster.
