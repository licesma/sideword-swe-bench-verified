---
style: plain
---

## MySQLGISSchemaEditor.skip_default#return {lead}
Geometry fields are stored as BLOB/TEXT and can't have defaults.

## MySQLGISSchemaEditor.column_sql#if:isinstance(field, GeometryField) and field.spatial_index and not field.null {lead}
MySQL doesn't support spatial indexes on NULL columns
