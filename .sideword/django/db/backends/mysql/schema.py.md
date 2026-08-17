---
style: plain
---

## DatabaseSchemaEditor.sql_delete_column {lead}
No 'CASCADE' which works as a no-op in MySQL but is undocumented

## DatabaseSchemaEditor.sql_delete_check#if:self.connection.mysql_is_mariadb/return {lead}
The name of the column check constraint is the same as the field
name on MariaDB. Adding IF EXISTS clause prevents migrations
crash. Constraint is removed during a "MODIFY" column statement.

## DatabaseSchemaEditor.sql_rename_column#if:self.connection.mysql_is_mariadb {lead}
MariaDB >= 10.5.2 and MySQL >= 8.0.4 support an
"ALTER TABLE ... RENAME COLUMN" statement.

## DatabaseSchemaEditor.quote_value#assign:quoted {lead}
MySQLdb escapes to string, PyMySQL to bytes.

## DatabaseSchemaEditor.skip_default_on_alter#if:self._is_limited_data_type(field) and not self.connection.mysql_is_mariadb/return {lead}
MySQL doesn't support defaults for BLOB and TEXT in the
ALTER COLUMN statement.

## DatabaseSchemaEditor._supports_limited_data_type_defaults#if:self.connection.mysql_is_mariadb {lead}
MariaDB >= 10.2.1 and MySQL >= 8.0.13 supports defaults for BLOB
and TEXT.

## DatabaseSchemaEditor._column_default_sql#if:not self.connection.mysql_is_mariadb and self._supports_limited_data_type_defaults and self._is_limited_data_type(field)/return {lead}
MySQL supports defaults for BLOB and TEXT columns only if the
default value is written as an expression i.e. in parentheses.

## DatabaseSchemaEditor.add_field#if:self.skip_default(field) and field.default not in (None, NOT_PROVIDED) {lead}
Simulate the effect of a one-off default.
field.default may be unhashable, so a set isn't used for "in" check.

## DatabaseSchemaEditor._field_should_be_indexed#if:storage == "InnoDB" and create_index and field.get_internal_type() == 'ForeignKey' and field.db_constraint {lead}
No need to create an index for ForeignKey fields except if
db_constraint=False because the index from that constraint won't be
created.

## DatabaseSchemaEditor._delete_composed_index {doc}

        MySQL can remove an implicit FK index on a field when that field is
        covered by another index like a unique_together. "covered" here means
        that the more complex index starts like the simpler one.
        http://bugs.mysql.com/bug.php?id=37910 / Django ticket #24757
        We check here before removing the [unique|index]_together if we have to
        recreate a FK index.
        

## DatabaseSchemaEditor._set_field_new_type_null_status {doc}

        Keep the null property of the old field. If it has changed, it will be
        handled separately.
        
