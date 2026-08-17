---
style: plain
---

## DatabaseIntrospection.get_field_type#if:description.has_json_constraint {lead}
JSON data type is an alias for LONGTEXT in MariaDB, use check
constraints clauses to introspect JSONField.

## DatabaseIntrospection.get_table_list {doc}
Return a list of table and view names in the current database.

## DatabaseIntrospection.get_table_description {doc}

        Return a description of the table with the DB-API cursor.description
        interface."
        

## DatabaseIntrospection.get_table_description#if:self.connection.mysql_is_mariadb and self.connection.features.can_introspect_json_field/call:cursor.execute {lead}
JSON data type is an alias for LONGTEXT in MariaDB, select
JSON_VALID() constraints to introspect JSONField.

## DatabaseIntrospection.get_table_description#call:cursor.execute~1 {lead}
A default collation for the given table.

## DatabaseIntrospection.get_table_description#call:cursor.execute~2 {lead}
information_schema database gives more accurate results for some figures:
- varchar length returned by cursor.description is an internal length,
  not visible length (#5725)
- precision and scale (for decimal fields) (#5014)
- auto_increment is not available in cursor.description

## DatabaseIntrospection.get_sequences#for:field_info in self.get_table_description(cursor, table_name)/if:'auto_increment' in field_info.extra/return {lead}
MySQL allows only one auto-increment column per table.

## DatabaseIntrospection.get_relations {doc}

        Return a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_key_columns {doc}

        Return a list of (column_name, referenced_table_name, referenced_column_name)
        for all key columns in the given table.
        

## DatabaseIntrospection.get_storage_engine {doc}

        Retrieve the storage engine for a given table. Return the default
        storage engine if the table doesn't exist.
        

## DatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index) across
        one or more columns.
        

## DatabaseIntrospection.get_constraints#assign:name_query {lead}
Get the actual constraint names and columns

## DatabaseIntrospection.get_constraints#if:self.connection.features.can_introspect_check_constraints {lead}
Add check constraints.

## DatabaseIntrospection.get_constraints#if:self.connection.features.can_introspect_check_constraints/for:constraint, check_clause in cursor.fetchall()/if:set(constraint_columns) == {constraint} {lead}
Ensure uniqueness of unnamed constraints. Unnamed unique
and check columns constraints have the same name as
a column.

## DatabaseIntrospection.get_constraints#call:cursor.execute~2 {lead}
Now add in the indexes

## DatabaseIntrospection.get_constraints#for:constraint in constraints.values() {lead}
Convert the sorted sets to lists
