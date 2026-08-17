---
style: plain
---

## DatabaseSchemaEditor.remove_field#if:self._is_identity_column(model._meta.db_table, field.column) {lead}
If the column is an identity column, drop the identity before
removing the field.

## DatabaseSchemaEditor.delete_model#call:super().delete_model {lead}
Run superclass action

## DatabaseSchemaEditor.delete_model#call:self.execute {lead}
Clean up manually created sequence.

## DatabaseSchemaEditor.alter_field#try/except:DatabaseError/if:'ORA-22858' in description or 'ORA-22859' in description {lead}
If we're changing type to an unsupported type we need a
SQLite-ish workaround

## DatabaseSchemaEditor.alter_field#try/except:DatabaseError/if:'ORA-22858' in description or 'ORA-22859' in description/elif:'ORA-30675' in description {lead}
If an identity column is changing to a non-numeric type, drop the
identity first.

## DatabaseSchemaEditor.alter_field#try/except:DatabaseError/if:'ORA-22858' in description or 'ORA-22859' in description/elif:'ORA-30673' in description and old_field.primary_key {lead}
If a primary key column is changing to an identity column, drop
the primary key first.

## DatabaseSchemaEditor._alter_field_type_workaround {doc}

        Oracle refuses to change from some type to other type.
        What we need to do instead is:
        - Add a nullable version of the desired field with a temporary name. If
          the new column is an auto field, then the temporary column can't be
          nullable.
        - Update the table to transfer values from old to new
        - Drop old column
        - Rename the new column and possibly drop the nullable property
        

## DatabaseSchemaEditor._alter_field_type_workaround#assign:new_temp_field {lead}
Make a new field that's like the new one but with a temporary
column name.

## DatabaseSchemaEditor._alter_field_type_workaround#call:self.add_field {lead}
Add it

## DatabaseSchemaEditor._alter_field_type_workaround#assign:new_value {lead}
Explicit data type conversion
https://docs.oracle.com/en/database/oracle/oracle-database/18/sqlrf
/Data-Type-Comparison-Rules.html#GUID-D0C5A47E-6F93-4C2D-9E49-4F2B86B359DD

## DatabaseSchemaEditor._alter_field_type_workaround#if:re.match('^N?VARCHAR2', old_type)/if:new_internal_type == 'DateField'/elif:new_internal_type == 'TimeField'/assign:new_value {lead}
TimeField are stored as TIMESTAMP with a 1900-01-01 date part.

## DatabaseSchemaEditor._alter_field_type_workaround#call:self.execute {lead}
Transfer values across

## DatabaseSchemaEditor._alter_field_type_workaround#call:self.remove_field {lead}
Drop the old field

## DatabaseSchemaEditor._alter_field_type_workaround#call:super().alter_field {lead}
Rename and possibly make the new field NOT NULL

## DatabaseSchemaEditor._alter_field_type_workaround#assign:new_type {lead}
Recreate foreign key (if necessary) because the old field is not
passed to the alter_field() and data types of new_temp_field and
new_field always match.

## DatabaseSchemaEditor._alter_column_type_sql#if:old_field.get_internal_type() in auto_field_types and new_field.get_internal_type() not in auto_field_types and self._is_identity_column(model._meta.db_table, new_field.column) {lead}
Drop the identity if migrating away from AutoField.

## DatabaseSchemaEditor.normalize_name {doc}

        Get the properly shortened and uppercased identifier as returned by
        quote_name() but without the quotes.
        

## DatabaseSchemaEditor._generate_temp_name {doc}
Generate temporary names for workarounds that need temp columns.
