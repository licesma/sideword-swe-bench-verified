---
style: plain
---

## DatabaseSchemaEditor.sql_create_column_inline_fk {lead}
Setting the constraint to IMMEDIATE to allow changing data in the same
transaction.

## DatabaseSchemaEditor.sql_delete_fk {lead}
Setting the constraint to IMMEDIATE runs any deferred checks to allow
dropping it in the same transaction.

## DatabaseSchemaEditor.quote_value#return {lead}
getquoted() returns a quoted bytestring of the adapted value.

## DatabaseSchemaEditor._field_base_data_types#if:field.base_field.get_internal_type() == 'ArrayField' {lead}
Yield base data types for array fields.

## DatabaseSchemaEditor._create_like_index_sql {doc}

        Return the statement to create an index with varchar operator pattern
        when the column type is 'varchar' or 'text', otherwise return None.
        

## DatabaseSchemaEditor._create_like_index_sql#if:db_type is not None and (field.db_index or field.unique)/if:'[' in db_type {lead}
Fields with database column types of `varchar` and `text` need
a second index that specifies their operator class, which is
needed when performing correct LIKE queries outside the
C locale. See #12234.

The same doesn't apply to array fields such as varchar[size]
and text[size], so skip them.

## DatabaseSchemaEditor._alter_column_type_sql#assign:using_sql {lead}
Cast when data type changed.

## DatabaseSchemaEditor._alter_column_type_sql#if:new_internal_type == 'ArrayField' and new_internal_type == old_internal_type/if:list(self._field_base_data_types(old_field)) != list(self._field_base_data_types(new_field)) {lead}
Compare base data types for array fields.

## DatabaseSchemaEditor._alter_column_type_sql#assign:table {lead}
Make ALTER TYPE with SERIAL make sense.

## DatabaseSchemaEditor._alter_column_type_sql#if:new_type.lower() in serial_fields_map/elif:old_field.db_parameters(connection=self.connection)['type'] in serial_fields_map/assign:column {lead}
Drop the sequence if migrating away from AutoField.

## DatabaseSchemaEditor._alter_field#if:(old_field.db_index or old_field.unique) and ( (old_type.startswith('varchar') and not new_type.startswith('varchar')) or (old_type.startswith('text') and not new_type.startswith('text')) or (old_type.startswith('citext') and not new_type.startswith('citext')) ) {lead}
Drop indexes on varchar/text/citext columns that are changing to a
different type.

## DatabaseSchemaEditor._alter_field#if:(not (old_field.db_index or old_field.unique) and new_field.db_index) or (not old_field.unique and new_field.unique) {lead}
Added an index? Create any PostgreSQL-specific indexes.

## DatabaseSchemaEditor._alter_field#if:old_field.unique and not (new_field.db_index or new_field.unique) {lead}
Removed an index? Drop any PostgreSQL-specific indexes.
