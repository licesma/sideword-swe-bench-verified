---
style: plain
---

## Command.handle_inspection#assign:table_name_filter {lead}
'table_name_filter' is a stealth option

## Command.handle_inspection#with:connection.cursor()/assign:types {lead}
Determine types of tables and/or views to be introspected.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/assign:used_column_names {trail}
Holds column names used in the table so far

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/assign:column_to_field_name {trail}
Maps column names to names of model fields

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/assign:comment_notes {trail}
Holds Field notes, to be displayed in a Python comment.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/assign:extra_params {trail}
Holds Field parameters such as 'db_column'.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/if:column_name == primary_key_column {lead}
Add primary_key and unique, if necessary.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/if:is_relation/else/assign:field_type, field_params, field_notes {lead}
Calling `get_field_type` to get the field type string and any
additional parameters and notes.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/if:att_name == 'id' and extra_params == {'primary_key': True} {lead}
Don't output 'id = meta.AutoField(primary_key=True)', because
that's assumed if it doesn't exist.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/if:row.null_ok {lead}
Add 'null' and 'blank', if the 'null_ok' flag was present in the
table description.

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/if:row.null_ok {trail}
If it's NULL...

## Command.handle_inspection#with:connection.cursor()/for:table_name in (options['table'] or sorted(info.name for info in table_info if info.type in types)/for:row in table_description/assign:field_desc~1 {lead}
Custom fields will have a dotted path

## Command.normalize_col_name {doc}

        Modify the column name to make it Python-compatible as a field name
        

## Command.normalize_col_name#if:new_name.find(LOOKUP_SEP) >= 0/if:col_name.lower().find(LOOKUP_SEP) >= 0/call:field_notes.append {lead}
Only add the comment if the double underscore was in the original name

## Command.get_field_type {doc}

        Given the database connection, the table name, and the cursor row
        description, this routine will return the given field type name, as
        well as any additional keyword parameters and notes for the field.
        

## Command.get_field_type#if:field_type == 'CharField' and row.internal_size {lead}
Add max_length for all CharFields.

## Command.get_meta {doc}

        Return a sequence comprising the lines of code necessary
        to construct the inner Meta class for the model corresponding
        to the given database table name.
        
