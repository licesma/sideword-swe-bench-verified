---
style: plain
---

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

## DatabaseSchemaEditor._alter_column_type_sql {doc}

        Makes ALTER TYPE with SERIAL make sense.
        

## DatabaseSchemaEditor._alter_field#if:(not (old_field.db_index or old_field.unique) and new_field.db_index) or (not old_field.unique and new_field.unique) {lead}
Added an index? Create any PostgreSQL-specific indexes.

## DatabaseSchemaEditor._alter_field#if:old_field.unique and not (new_field.db_index or new_field.unique) {lead}
Removed an index? Drop any PostgreSQL-specific indexes.
