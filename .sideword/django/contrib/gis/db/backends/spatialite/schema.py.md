---
style: plain
---

## SpatialiteSchemaEditor.column_sql#call:self.geometry_sql.append {lead}
Geometry columns are created by the `AddGeometryColumn` function

## SpatialiteSchemaEditor.create_model#for:sql in self.geometry_sql {lead}
Create geometry columns

## SpatialiteSchemaEditor.delete_model#for:field in model._meta.local_fields {lead}
Drop spatial metadata (dropping the table does not automatically remove them)

## SpatialiteSchemaEditor.delete_model#for:geom_table in self.geometry_tables {lead}
Make sure all geom stuff is gone

## SpatialiteSchemaEditor.add_field#if:isinstance(field, GeometryField)/call:self.column_sql {lead}
Populate self.geometry_sql

## SpatialiteSchemaEditor.remove_field#if:isinstance(field, GeometryField) {lead}
NOTE: If the field is a geometry field, the table is just recreated,
the parent's remove_field can't be used cause it will skip the
recreation if the field does not have a database type. Geometry fields
do not have a db type cause they are added and removed via stored
procedures.

## SpatialiteSchemaEditor.alter_db_table#for:field in model._meta.local_fields~1 {lead}
Remove geometry-ness from temp table

## SpatialiteSchemaEditor.alter_db_table#call:super(SpatialiteSchemaEditor, self).alter_db_table {lead}
Alter table

## SpatialiteSchemaEditor.alter_db_table#for:geom_table in self.geometry_tables {lead}
Repoint any straggler names

## SpatialiteSchemaEditor.alter_db_table#for:field in model._meta.local_fields~2 {lead}
Re-add geometry-ness and rename spatial index tables
