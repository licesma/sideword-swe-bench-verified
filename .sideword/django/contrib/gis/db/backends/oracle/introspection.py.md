---
style: plain
---

## OracleIntrospection.data_types_reverse {lead}
Associating any OBJECTVAR instances with GeometryField.  Of course,
this won't work right on Oracle objects that aren't MDSYS.SDO_GEOMETRY,
but it is the only object type supported within Django anyways.

## OracleIntrospection.get_geometry_type#try/try {lead}
Querying USER_SDO_GEOM_METADATA to get the SRID and dimension information.

## OracleIntrospection.get_geometry_type#try/assign:field_type {lead}
TODO: Research way to find a more specific geometry field type for
the column's contents.

## OracleIntrospection.get_geometry_type#try/assign:field_params {lead}
Getting the field parameters.

## OracleIntrospection.get_geometry_type#try/assign:dim {lead}
Length of object array ( SDO_DIM_ARRAY ) is number of dimensions.
