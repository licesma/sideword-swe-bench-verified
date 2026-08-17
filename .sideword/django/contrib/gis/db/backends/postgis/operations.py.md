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
raster type. Lookups that don't support raster will be converted to
polygons. If the raster argument is set to BILATERAL, then the
operator cannot handle mixed geom-raster lookups.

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

        Return a 4-tuple extent for the `Extent` aggregate by converting
        the bounding box text returned by PostGIS (`box` argument), for
        example: "BOX(-90.0 30.0, -85.0 40.0)".
        

## PostGISOperations.convert_extent3d {doc}

        Return a 6-tuple extent for the `Extent3D` aggregate by converting
        the 3d bounding-box text returned by PostGIS (`box3d` argument), for
        example: "BOX3D(-90.0 30.0 1, -85.0 40.0 2)".
        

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

## PostGISOperations.get_geom_placeholder {doc}

        Provide a proper substitution value for Geometries or rasters that are
        not in the SRID of the field. Specifically, this routine will
        substitute in the ST_Transform() function call.
        

## PostGISOperations.get_geom_placeholder#if:value is None {lead}
Get the srid for this object

## PostGISOperations.get_geom_placeholder#if:value_srid is None or value_srid == f.srid {lead}
Adding Transform() to the SQL placeholder if the value srid
is not equal to the field srid.

## PostGISOperations._get_postgis_func {doc}

        Helper routine for calling PostGIS functions and returning their result.
        

## PostGISOperations._get_postgis_func#with:self.connection.temporary_connection() {lead}
Close out the connection.  See #9437.

## PostGISOperations.postgis_geos_version {doc}
Return the version of the GEOS library used with PostGIS.

## PostGISOperations.postgis_lib_version {doc}
Return the version number of the PostGIS library used with PostgreSQL.

## PostGISOperations.postgis_proj_version {doc}
Return the version of the PROJ library used with PostGIS.

## PostGISOperations.postgis_version {doc}
Return PostGIS version number and compile-time options.

## PostGISOperations.postgis_full_version {doc}
Return PostGIS version number and compile-time options.

## PostGISOperations.postgis_version_tuple {doc}

        Return the PostGIS version as a tuple (version string, major,
        minor, subminor).
        

## PostGISOperations.proj_version_tuple {doc}

        Return the version of PROJ used by PostGIS as a tuple of the
        major, minor, and subminor release numbers.
        

## PostGISOperations.geometry_columns {lead}
Routines for getting the OGC-compliant models.

## PostGISOperations.parse_raster {doc}
Convert a PostGIS HEX String into a dict readable by GDALRaster.
