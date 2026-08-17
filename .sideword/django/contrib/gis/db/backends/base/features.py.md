---
style: plain
---

## BaseSpatialFeatures.has_spatialrefsys_table {lead}
Does the database contain a SpatialRefSys model to store SRID information?

## BaseSpatialFeatures.supports_add_srs_entry {lead}
Does the backend support the django.contrib.gis.utils.add_srs_entry() utility?

## BaseSpatialFeatures.supports_geometry_field_introspection {lead}
Does the backend introspect GeometryField to its subtypes?

## BaseSpatialFeatures.supports_geography {lead}
Does the database have a geography type?

## BaseSpatialFeatures.supports_3d_storage {lead}
Does the backend support storing 3D geometries?

## BaseSpatialFeatures.supports_3d_functions {lead}
Reference implementation of 3D functions is:
https://postgis.net/docs/PostGIS_Special_Functions_Index.html#PostGIS_3D_Functions

## BaseSpatialFeatures.supports_transform {lead}
Does the database support SRID transform operations?

## BaseSpatialFeatures.supports_null_geometries {lead}
Can geometry fields be null?

## BaseSpatialFeatures.supports_empty_geometries {lead}
Are empty geometries supported?

## BaseSpatialFeatures.supports_distance_geodetic {lead}
Can the function be applied on geodetic coordinate systems?

## BaseSpatialFeatures.supports_num_points_poly {lead}
Is the database able to count vertices on polygons (with `num_points`)?

## BaseSpatialFeatures.supports_dwithin_distance_expr {lead}
Does the backend support expressions for specifying distance in the
dwithin lookup?

## BaseSpatialFeatures.supports_raster {lead}
Does the database have raster support?

## BaseSpatialFeatures.supports_geometry_field_unique_index {lead}
Does the database support a unique index on geometry fields?

## BaseSpatialFeatures.can_alter_geometry_field {lead}
Can SchemaEditor alter geometry fields?

## BaseSpatialFeatures.supports_tolerance_parameter {lead}
Do the database functions/aggregates support the tolerance parameter?

## BaseSpatialFeatures.unsupported_geojson_options {lead}
Set of options that AsGeoJSON() doesn't support.

## BaseSpatialFeatures.empty_intersection_returns_none {lead}
Does Intersection() return None (rather than an empty GeometryCollection)
for empty results?

## BaseSpatialFeatures.supports_collect_aggr#decorator:property {lead}
Is the aggregate supported by the database?
