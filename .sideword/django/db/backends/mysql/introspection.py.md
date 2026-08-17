---
style: plain
---

## DatabaseIntrospection.get_table_list {doc}

        Returns a list of table and view names in the current database.
        

## DatabaseIntrospection.get_table_description {doc}

        Returns a description of the table, with the DB-API cursor.description interface."
        

## DatabaseIntrospection.get_table_description#call:cursor.execute~1 {lead}
information_schema database gives more accurate results for some figures:
- varchar length returned by cursor.description is an internal length,
  not visible length (#5725)
- precision and scale (for decimal fields) (#5014)
- auto_increment is not available in cursor.description

## DatabaseIntrospection.get_relations {doc}

        Returns a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_key_columns {doc}

        Returns a list of (column_name, referenced_table_name, referenced_column_name) for all
        key columns in given table.
        

## DatabaseIntrospection.get_indexes#assign:rows {lead}
Do a two-pass search for indexes: on first pass check which indexes
are multicolumn, on second pass check which single-column indexes
are present.

## DatabaseIntrospection.get_indexes#for:row in rows~2/if:row[2] == 'PRIMARY' {lead}
It's possible to have the unique and PK constraints in separate indexes.

## DatabaseIntrospection.get_storage_engine {doc}

        Retrieves the storage engine for a given table. Returns the default
        storage engine if the table doesn't exist.
        

## DatabaseIntrospection.get_constraints {doc}

        Retrieves any constraints or keys (unique, pk, fk, check, index) across one or more columns.
        

## DatabaseIntrospection.get_constraints#assign:name_query {lead}
Get the actual constraint names and columns

## DatabaseIntrospection.get_constraints#assign:type_query {lead}
Now get the constraint types

## DatabaseIntrospection.get_constraints#call:cursor.execute~3 {lead}
Now add in the indexes

## DatabaseIntrospection.get_constraints#for:constraint in constraints.values() {lead}
Convert the sorted sets to lists
