---
style: plain
---

## MySQLGISSchemaEditor.skip_default#if:isinstance(field, GeometryField) and not self._supports_limited_data_type_defaults {lead}
Geometry fields are stored as BLOB/TEXT, for which MySQL < 8.0.13 and
MariaDB < 10.2.1 don't support defaults.

## MySQLGISSchemaEditor.column_sql#if:isinstance(field, GeometryField) and field.spatial_index and not field.null {lead}
MySQL doesn't support spatial indexes on NULL columns
