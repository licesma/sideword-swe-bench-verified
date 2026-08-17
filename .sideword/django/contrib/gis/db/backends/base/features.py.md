---
style: plain
---

## BaseSpatialFeatures.has_spatialrefsys_table {lead}
Does the database contain a SpatialRefSys model to store SRID information?

## BaseSpatialFeatures.supports_add_srs_entry {lead}
Does the backend support the django.contrib.gis.utils.add_srs_entry() utility?

## BaseSpatialFeatures.supports_geometry_field_introspection {lead}
Does the backend introspect GeometryField to its subtypes?

## BaseSpatialFeatures.supports_3d_storage {lead}
Does the backend support storing 3D geometries?

## BaseSpatialFeatures.supports_3d_functions {lead}
Reference implementation of 3D functions is:
http://postgis.net/docs/PostGIS_Special_Functions_Index.html#PostGIS_3D_Functions

## BaseSpatialFeatures.supports_transform {lead}
Does the database support SRID transform operations?

## BaseSpatialFeatures.supports_real_shape_operations {lead}
Do geometric relationship operations operate on real shapes (or only on bounding boxes)?

## BaseSpatialFeatures.supports_null_geometries {lead}
Can geometry fields be null?

## BaseSpatialFeatures.supports_distance_geodetic {lead}
Can the the function be applied on geodetic coordinate systems?

## BaseSpatialFeatures.supports_num_points_poly {lead}
Is the database able to count vertices on polygons (with `num_points`)?

## BaseSpatialFeatures.supports_distances_lookups {lead}
The following properties indicate if the database backend support
certain lookups (dwithin, left and right, relate, ...)

## BaseSpatialFeatures.supports_raster {lead}
Does the database have raster support?

## BaseSpatialFeatures.supports_geometry_field_unique_index {lead}
Does the database support a unique index on geometry fields?

## BaseSpatialFeatures.geoqueryset_methods {lead}
For each of those methods, the class will have a property named
`has_<name>_method` (defined in __init__) which accesses connection.ops
to determine GIS method availability.

## BaseSpatialFeatures.supports_collect_aggr#decorator:property {lead}
Specifies whether the Collect and Extent aggregates are supported by the database

## BaseSpatialFeatures.__init__#for:method in self.geoqueryset_methods/call:setattr {lead}
Add dynamically properties for each GQS method, e.g. has_force_rhr_method, etc.
