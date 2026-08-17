---
style: plain
---

## OracleIntrospection.data_types_reverse#decorator:cached_property {lead}
Associating any OBJECTVAR instances with GeometryField. This won't work
right on Oracle objects that aren't MDSYS.SDO_GEOMETRY, but it is the
only object type supported within Django anyways.

## OracleIntrospection.get_geometry_type#with:self.connection.cursor()/try {lead}
Querying USER_SDO_GEOM_METADATA to get the SRID and dimension information.

## OracleIntrospection.get_geometry_type#with:self.connection.cursor()/assign:field_type {lead}
TODO: Research way to find a more specific geometry field type for
the column's contents.

## OracleIntrospection.get_geometry_type#with:self.connection.cursor()/assign:field_params {lead}
Getting the field parameters.

## OracleIntrospection.get_geometry_type#with:self.connection.cursor()/assign:dim {lead}
Size of object array (SDO_DIM_ARRAY) is number of dimensions.
