---
style: plain
---

## <module> {doc}

 The GeometryColumns and SpatialRefSys models for the Oracle spatial
 backend.

 It should be noted that Oracle Spatial does not have database tables
 named according to the OGC standard, so the closest analogs are used.
 For example, the `USER_SDO_GEOM_METADATA` is used for the GeometryColumns
 model and the `SDO_COORD_REF_SYS` is used for the SpatialRefSys model.


## OracleGeometryColumns {doc}
Maps to the Oracle USER_SDO_GEOM_METADATA table.

## OracleGeometryColumns.srid#arg:primary_key {post}
TODO: Add support for `diminfo` column (type MDSYS.SDO_DIM_ARRAY).

## OracleGeometryColumns.table_name_col {doc}

        Returns the name of the metadata column used to store the feature table
        name.
        

## OracleGeometryColumns.geom_col_name {doc}

        Returns the name of the metadata column used to store the feature
        geometry column.
        

## OracleSpatialRefSys {doc}
Maps to the Oracle MDSYS.CS_SRS table.

## OracleSpatialRefSys.cs_bounds {lead}
Optional geometry representing the bounds of this coordinate
system.  By default, all are NULL in the table.
