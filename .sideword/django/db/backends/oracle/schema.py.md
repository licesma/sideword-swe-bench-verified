---
style: plain
---

## DatabaseSchemaEditor.delete_model#call:super(DatabaseSchemaEditor, self).delete_model {lead}
Run superclass action

## DatabaseSchemaEditor.delete_model#call:self.execute {lead}
Clean up any autoincrement trigger

## DatabaseSchemaEditor.alter_field#try/except:DatabaseError/if:'ORA-22858' in description or 'ORA-22859' in description {lead}
If we're changing type to an unsupported type we need a
SQLite-ish workaround

## DatabaseSchemaEditor._alter_field_type_workaround {doc}

        Oracle refuses to change from some type to other type.
        What we need to do instead is:
        - Add a nullable version of the desired field with a temporary name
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
https://docs.oracle.com/cd/B19306_01/server.102/b14200/sql_elements002.htm#sthref340

## DatabaseSchemaEditor._alter_field_type_workaround#if:re.match('^N?VARCHAR2', old_type)/if:new_internal_type == 'DateField'/elif:new_internal_type == 'TimeField'/assign:new_value {lead}
TimeField are stored as TIMESTAMP with a 1900-01-01 date part.

## DatabaseSchemaEditor._alter_field_type_workaround#call:self.execute {lead}
Transfer values across

## DatabaseSchemaEditor._alter_field_type_workaround#call:self.remove_field {lead}
Drop the old field

## DatabaseSchemaEditor._alter_field_type_workaround#call:super(DatabaseSchemaEditor, self).alter_field {lead}
Rename and possibly make the new field NOT NULL

## DatabaseSchemaEditor.normalize_name {doc}

        Get the properly shortened and uppercased identifier as returned by
        quote_name(), but without the actual quotes.
        

## DatabaseSchemaEditor._generate_temp_name {doc}

        Generates temporary names for workarounds that need temp columns
        
