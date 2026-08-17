---
style: plain
---

## DatabaseIntrospection.data_types_reverse {lead}
Maps type codes to Django Field types.

## DatabaseIntrospection.data_types_reverse#key:1042 {trail}
blank-padded

## DatabaseIntrospection.get_table_list {doc}

        Returns a list of table and view names in the current database.
        

## DatabaseIntrospection.get_table_description {doc}
Returns a description of the table, with the DB-API cursor.description interface.

## DatabaseIntrospection.get_table_description#call:cursor.execute~1 {lead}
As cursor.description does not return reliably the nullable property,
we have to query the information_schema (#7783)

## DatabaseIntrospection.get_relations {doc}

        Returns a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_indexes#call:cursor.execute {lead}
This query retrieves each index on the given table, including the
first associated field name

## DatabaseIntrospection.get_indexes#for:row in cursor.fetchall()/if:' ' in row[1] {lead}
row[1] (idx.indkey) is stored in the DB as an array. It comes out as
a string of space-separated integers. This designates the field
indexes (1-based) of the fields that have indexes on the table.
Here, we skip any indexes across multiple fields.

## DatabaseIntrospection.get_indexes#for:row in cursor.fetchall()/if:row[3] {lead}
It's possible to have the unique and PK constraints in separate indexes.

## DatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index) across
        one or more columns. Also retrieve the definition of expression-based
        indexes.
        

## DatabaseIntrospection.get_constraints#call:cursor.execute~1 {lead}
Loop over the key table, collecting things as constraints. The column
array must return column names in the same order in which they were
created.
The subquery containing generate_series can be replaced with
"WITH ORDINALITY" when support for PostgreSQL 9.3 is dropped.

## DatabaseIntrospection.get_constraints#call:cursor.execute~2 {lead}
Now get indexes
