---
style: plain
---

## DatabaseIntrospection.data_types_reverse#decorator:cached_property {lead}
Maps type objects to Django Field types.

## DatabaseIntrospection.get_table_list {doc}
Return a list of table and view names in the current database.

## DatabaseIntrospection.get_table_description {doc}

        Return a description of the table with the DB-API cursor.description
        interface.
        

## DatabaseIntrospection.get_table_description#call:cursor.execute~1 {lead}
user_tab_columns gives data default for columns

## DatabaseIntrospection.get_table_description#for:desc in cursor.description/assign:name~2 {trail}
cx_Oracle, for some reason, doubles percent signs.

## DatabaseIntrospection.identifier_converter {doc}
Identifier comparison is case insensitive under Oracle.

## DatabaseIntrospection.get_sequences#assign:row {lead}
Oracle allows only one identity column per table.

## DatabaseIntrospection.get_sequences#for:f in table_fields {lead}
To keep backward compatibility for AutoFields that aren't Oracle
identity columns.

## DatabaseIntrospection.get_relations {doc}

        Return a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index) across
        one or more columns.
        

## DatabaseIntrospection.get_constraints#call:cursor.execute~1 {lead}
Loop over the constraints, getting PKs, uniques, and checks

## DatabaseIntrospection.get_constraints#for:constraint, columns, pk, unique, check in cursor.fetchall()/assign:constraints[constraint]/key:index {trail}
All uniques come with an index

## DatabaseIntrospection.get_constraints#call:cursor.execute~2 {lead}
Foreign key constraints

## DatabaseIntrospection.get_constraints#call:cursor.execute~3 {lead}
Now get indexes
