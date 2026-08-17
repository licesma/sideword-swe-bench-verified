---
style: plain
---

## MySQLIntrospection.data_types_reverse {lead}
Updating the data_types_reverse dictionary with the appropriate
type for Geometry fields.

## MySQLIntrospection.get_geometry_type#with:self.connection.cursor()/call:cursor.execute {lead}
In order to get the specific geometry type of the field,
we introspect on the table definition using `DESCRIBE`.

## MySQLIntrospection.get_geometry_type#with:self.connection.cursor()/for:column, typ, null, key, default, extra in cursor.fetchall() {lead}
Increment over description info until we get to the geometry
column.

## MySQLIntrospection.get_geometry_type#with:self.connection.cursor()/for:column, typ, null, key, default, extra in cursor.fetchall()/if:column == description.name/assign:field_type {lead}
Using OGRGeomType to convert from OGC name to Django field.
MySQL does not support 3D or SRIDs, so the field params
are empty.

## MySQLIntrospection.supports_spatial_index#assign:storage_engine {lead}
Supported with MyISAM/Aria, or InnoDB on MySQL 5.7.5+/MariaDB 10.2.2+
