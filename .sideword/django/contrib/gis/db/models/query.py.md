---
style: plain
---

## GeoQuerySet {doc}
The Geographic QuerySet.

## GeoQuerySet.area {lead}
\### GeoQuerySet Methods ###

## GeoQuerySet.area {doc}

        Returns the area of the geographic field in an `area` attribute on
        each element of this GeoQuerySet.
        

## GeoQuerySet.area#assign:procedure_args, geo_field {lead}
Performing setup here rather than in `_spatial_attribute` so that
we can get the units for `AreaField`.

## GeoQuerySet.area#if:backend.oracle/assign:s['select_field']/arg:'sq_m' {trail}
Oracle returns area in units of meters.

## GeoQuerySet.area#if:backend.oracle/elif:backend.postgis or backend.spatialite/if:backend.geography/assign:s['select_field'] {lead}
Geography fields support area calculation, returns square meters.

## GeoQuerySet.area#if:backend.oracle/elif:backend.postgis or backend.spatialite/if:backend.geography/elif:not geo_field.geodetic(connection)/assign:s['select_field'] {lead}
Getting the area units of the geographic field.

## GeoQuerySet.area#if:backend.oracle/elif:backend.postgis or backend.spatialite/if:backend.geography/else/raise:Exception {lead}
TODO: Do we want to support raw number areas for geodetic fields?

## GeoQuerySet.centroid {doc}

        Returns the centroid of the geographic field in a `centroid`
        attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.difference {doc}

        Returns the spatial difference of the geographic field in a `difference`
        attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.distance {doc}

        Returns the distance from the given geographic field name to the
        given geometry in a `distance` attribute on each element of the
        GeoQuerySet.

        Keyword Arguments:
         `spheroid`  => If the geometry field is geodetic and PostGIS is
                        the spatial database, then the more accurate
                        spheroid calculation will be used instead of the
                        quicker sphere calculation.

         `tolerance` => Used only for Oracle. The tolerance is
                        in meters -- a default of 5 centimeters (0.05)
                        is used.
        

## GeoQuerySet.envelope {doc}

        Returns a Geometry representing the bounding box of the
        Geometry field in an `envelope` attribute on each element of
        the GeoQuerySet.
        

## GeoQuerySet.force_rhr {doc}

        Returns a modified version of the Polygon/MultiPolygon in which
        all of the vertices follow the Right-Hand-Rule.  By default,
        this is attached as the `force_rhr` attribute on each element
        of the GeoQuerySet.
        

## GeoQuerySet.geojson {doc}

        Returns a GeoJSON representation of the geometry field in a `geojson`
        attribute on each element of the GeoQuerySet.

        The `crs` and `bbox` keywords may be set to True if the user wants
        the coordinate reference system and the bounding box to be included
        in the GeoJSON representation of the geometry.
        

## GeoQuerySet.geohash {doc}

        Returns a GeoHash representation of the given field in a `geohash`
        attribute on each element of the GeoQuerySet.

        The `precision` keyword may be used to custom the number of
        _characters_ used in the output GeoHash, the default is 20.
        

## GeoQuerySet.gml {doc}

        Returns GML representation of the given field in a `gml` attribute
        on each element of the GeoQuerySet.
        

## GeoQuerySet.intersection {doc}

        Returns the spatial intersection of the Geometry field in
        an `intersection` attribute on each element of this
        GeoQuerySet.
        

## GeoQuerySet.kml {doc}

        Returns KML representation of the geometry field in a `kml`
        attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.length {doc}

        Returns the length of the geometry field as a `Distance` object
        stored in a `length` attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.mem_size {doc}

        Returns the memory size (number of bytes) that the geometry field takes
        in a `mem_size` attribute  on each element of this GeoQuerySet.
        

## GeoQuerySet.num_geom {doc}

        Returns the number of geometries if the field is a
        GeometryCollection or Multi* Field in a `num_geom`
        attribute on each element of this GeoQuerySet; otherwise
        the sets with None.
        

## GeoQuerySet.num_points {doc}

        Returns the number of points in the first linestring in the
        Geometry field in a `num_points` attribute on each element of
        this GeoQuerySet; otherwise sets with None.
        

## GeoQuerySet.perimeter {doc}

        Returns the perimeter of the geometry field as a `Distance` object
        stored in a `perimeter` attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.point_on_surface {doc}

        Returns a Point geometry guaranteed to lie on the surface of the
        Geometry field in a `point_on_surface` attribute on each element
        of this GeoQuerySet; otherwise sets with None.
        

## GeoQuerySet.reverse_geom {doc}

        Reverses the coordinate order of the geometry, and attaches as a
        `reverse` attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.scale {doc}

        Scales the geometry to a new size by multiplying the ordinates
        with the given x,y,z scale factors.
        

## GeoQuerySet.snap_to_grid {doc}

        Snap all points of the input geometry to the grid.  How the
        geometry is snapped to the grid depends on how many arguments
        were given:
          - 1 argument : A single size to snap both the X and Y grids to.
          - 2 arguments: X and Y sizes to snap the grid to.
          - 4 arguments: X, Y sizes and the X, Y origins.
        

## GeoQuerySet.svg {doc}

        Returns SVG representation of the geographic field in a `svg`
        attribute on each element of this GeoQuerySet.

        Keyword Arguments:
         `relative`  => If set to True, this will evaluate the path in
                        terms of relative moves (rather than absolute).

         `precision` => May be used to set the maximum number of decimal
                        digits used in output (defaults to 8).
        

## GeoQuerySet.sym_difference {doc}

        Returns the symmetric difference of the geographic field in a
        `sym_difference` attribute on each element of this GeoQuerySet.
        

## GeoQuerySet.translate {doc}

        Translates the geometry to a new location using the given numeric
        parameters as offsets.
        

## GeoQuerySet.transform {doc}

        Transforms the given geometry field to the given SRID.  If no SRID is
        provided, the transformation will default to using 4326 (WGS84).
        

## GeoQuerySet.union {doc}

        Returns the union of the geographic field with the given
        Geometry in a `union` attribute on each element of this GeoQuerySet.
        

## GeoQuerySet._spatial_setup {lead}
\### Private API -- Abstracted DRY routines. ###

## GeoQuerySet._spatial_setup {doc}

        Performs set up for executing the spatial function.
        

## GeoQuerySet._spatial_setup#assign:connection {lead}
Does the spatial backend support this?

## GeoQuerySet._spatial_setup#assign:procedure_args {lead}
Initializing the procedure arguments.

## GeoQuerySet._spatial_setup#assign:geo_field {lead}
Is there a geographic field in the model to perform this
operation on?

## GeoQuerySet._spatial_setup#if:geo_field_type is not None and not isinstance(geo_field, geo_field_type) {lead}
If the `geo_field_type` keyword was used, then enforce that
type limitation.

## GeoQuerySet._spatial_setup#assign:procedure_args['geo_col'] {lead}
Setting the procedure args.

## GeoQuerySet._spatial_attribute {doc}

        DRY routine for calling a spatial stored procedure on a geometry column
        and attaching its output as an attribute of the model.

        Arguments:
         att:
          The name of the spatial attribute that holds the spatial
          SQL function to call.

         settings:
          Dictionary of internal settings to customize for the spatial procedure.

        Public Keyword Arguments:

         field_name:
          The name of the geographic field to call the spatial
          function on.  May also be a lookup to a geometry field
          as part of a foreign key relation.

         model_att:
          The name of the model attribute to attach the output of
          the spatial function to.
        

## GeoQuerySet._spatial_attribute#call:settings.setdefault~1 {lead}
Default settings.

## GeoQuerySet._spatial_attribute#if:settings.get('setup', True) {lead}
Performing setup for the spatial column, unless told not to.

## GeoQuerySet._spatial_attribute#if:not isinstance(model_att, six.string_types) {lead}
The attribute to attach to the model.

## GeoQuerySet._spatial_attribute#for:name in settings['geom_args'] {lead}
Special handling for any argument that is a geometry.

## GeoQuerySet._spatial_attribute#for:name in settings['geom_args']/assign:geom {lead}
Using the field's get_placeholder() routine to get any needed
transformation SQL.

## GeoQuerySet._spatial_attribute#for:name in settings['geom_args']/assign:old_fmt {lead}
Replacing the procedure format with that of any needed
transformation SQL.

## GeoQuerySet._spatial_attribute#assign:fmt {lead}
Getting the format for the stored procedure.

## GeoQuerySet._spatial_attribute#if:settings.get('select_field') {lead}
If the result of this function needs to be converted.

## GeoQuerySet._spatial_attribute#call:self.query.add_annotation {lead}
Finally, setting the extra selection attribute with
the format string expanded with the stored procedure
arguments.

## GeoQuerySet._distance_attribute {doc}

        DRY routine for GeoQuerySet distance attribute routines.
        

## GeoQuerySet._distance_attribute#assign:procedure_args, geo_field {lead}
Setting up the distance procedure arguments.

## GeoQuerySet._distance_attribute#assign:connection {lead}
If geodetic defaulting distance attribute to meters (Oracle and
PostGIS spherical distances return meters).  Otherwise, use the
units of the geometry field.

## GeoQuerySet._distance_attribute#assign:distance {lead}
Shortcut booleans for what distance function we're using and
whether the geometry field is 3D.

## GeoQuerySet._distance_attribute#assign:lookup_params~1 {lead}
The field's _get_db_prep_lookup() is used to get any
extra distance parameters.  Here we set up the
parameters that will be passed in to field's function.

## GeoQuerySet._distance_attribute#assign:backend {lead}
Getting the spatial backend operations.

## GeoQuerySet._distance_attribute#if:spheroid or (backend.postgis and geodetic and (not geography) and length) {lead}
If the spheroid calculation is desired, either by the `spheroid`
keyword or when calculating the length of geodetic field, make
sure the 'spheroid' distance setting string is passed in so we
get the correct spatial stored procedure.

## GeoQuerySet._distance_attribute#assign:geom_args {lead}
The `geom_args` flag is set to true if a geometry parameter was
passed in.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/assign:srid {lead}
Getting whether this field is in units of degrees since the field may have
been transformed via the `transform` GeoQuerySet method.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:srid/assign:geom_args {lead}
Setting the `geom_args` flag to false because we want to handle
transformation SQL here, rather than the way done by default
(which will transform to the original SRID of the field rather
 than to what was transformed to).

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:srid/if:geom.srid is None or geom.srid == srid/if:backend.spatialite {lead}
If the geom parameter srid is None, it is assumed the coordinates
are in the transformed units.  A placeholder is used for the
geometry parameter.  `GeomFromText` constructor is also needed
to wrap geom placeholder for SpatiaLite.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:srid/if:geom.srid is None or geom.srid == srid/else/if:backend.spatialite {lead}
We need to transform the geom to the srid specified in `transform()`,
so wrapping the geometry placeholder in transformation SQL.
SpatiaLite also needs geometry placeholder wrapped in `GeomFromText`
constructor.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:srid/else/assign:procedure_fmt {lead}
`transform()` was not used on this GeoQuerySet.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:not geography and geodetic/if:not backend.geography {lead}
Spherical distance calculation is needed (because the geographic
field is geodetic). However, the PostGIS ST_distance_sphere/spheroid()
procedures may only do queries from point columns to point geometries
some error checking is required.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:not geography and geodetic/if:spheroid {lead}
The `function` procedure argument needs to be set differently for
geodetic distance calculations.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/if:not geography and geodetic/if:spheroid/assign:procedure_fmt {lead}
Call to distance_spheroid() requires spheroid param as well.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/elif:length or perimeter/if:not geography and geodetic and length/assign:procedure_fmt {lead}
There's no `length_sphere`, and `length_spheroid` also
works on 3D geometries.

## GeoQuerySet._distance_attribute#if:backend.oracle/else/if:distance/elif:length or perimeter/if:not geography and geodetic and length/elif:geom_3d and connection.features.supports_3d_functions/if:perimeter {lead}
Use 3D variants of perimeter and length routines on supported backends.

## GeoQuerySet._distance_attribute#assign:s {lead}
Setting up the settings for `_spatial_attribute`.

## GeoQuerySet._distance_attribute#if:geom_args/elif:geom/assign:s['select_params'] {lead}
The geometry is passed in as a parameter because we handled
transformation conditions in this routine.

## GeoQuerySet._geom_attribute {doc}

        DRY routine for setting up a GeoQuerySet method that attaches a
        Geometry attribute (e.g., `centroid`, `point_on_surface`).
        

## GeoQuerySet._geomset_attribute {doc}

        DRY routine for setting up a GeoQuerySet method that attaches a
        Geometry attribute and takes a Geoemtry parameter.  This is used
        for geometry set-like operations (e.g., intersection, difference,
        union, sym_difference).
        

## GeoQuerySet._geocol_select {doc}

        Helper routine for constructing the SQL to select the geographic
        column.  Takes into account if the geographic field is in a
        ForeignKey relation to the current model.
        

## GeoQuerySet._geocol_select#if:geo_field not in opts.fields/call:self.query.add_select_related {lead}
Is this operation going to be on a related geographic field?
If so, it'll have to be added to the select related information
(e.g., if 'location__point' was given as the field name, then
chop the non-relational field and add select_related('location')).
Note: the operation really is defined as "must add select related!"

## GeoQuerySet._geocol_select#if:geo_field not in opts.fields/call:compiler.pre_sql_setup {lead}
Call pre_sql_setup() so that compiler.select gets populated.

## GeoQuerySet._geocol_select#if:geo_field not in opts.fields/elif:geo_field not in opts.local_fields/assign:parent_model {lead}
This geographic field is inherited from another model, so we have to
use the db table for the _parent_ model instead.

## GeoQuerySet._geo_field {lead}
Private API utilities, subject to change.

## GeoQuerySet._geo_field {doc}

        Returns the first Geometry field encountered or the one specified via
        the `field_name` keyword. The `field_name` may be a string specifying
        the geometry field on this GeoQuerySet's model, or a lookup string
        to a geometry field via a ForeignKey relation.
        

## GeoQuerySet._geo_field#if:field_name is None/for:field in self.model._meta.fields {lead}
Incrementing until the first geographic field is found.

## GeoQuerySet._geo_field#if:field_name is None/else/return {lead}
Otherwise, check by the given field name -- which may be
a lookup to a _related_ geographic field.

## GeoQuerySet._field_column {doc}

        Helper function that returns the database column for the given field.
        The table and column are returned (quoted) in the proper format, e.g.,
        `"geoapp_city"."point"`.  If `table_alias` is not specified, the
        database table associated with the model of this `GeoQuerySet` will be
        used.  If `column` is specified, it will be used instead of the value
        in `field.column`.
        
