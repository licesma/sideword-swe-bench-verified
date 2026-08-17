---
style: plain
---

## DatabaseIntrospection.data_types_reverse {lead}
Maps type codes to Django Field types.

## DatabaseIntrospection.data_types_reverse#key:1042 {trail}
blank-padded

## DatabaseIntrospection.index_default_access_method {lead}
A hook for subclasses.

## DatabaseIntrospection.get_table_list {doc}
Return a list of table and view names in the current database.

## DatabaseIntrospection.get_table_description {doc}

        Return a description of the table with the DB-API cursor.description
        interface.
        

## DatabaseIntrospection.get_table_description#call:cursor.execute~1 {lead}
Query the pg_catalog tables as cursor.description does not reliably
return the nullable property and information_schema.columns does not
contain details of materialized views.

## DatabaseIntrospection.get_relations {doc}

        Return a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index) across
        one or more columns. Also retrieve the definition of expression-based
        indexes.
        

## DatabaseIntrospection.get_constraints#call:cursor.execute~1 {lead}
Loop over the key table, collecting things as constraints. The column
array must return column names in the same order in which they were
created.

## DatabaseIntrospection.get_constraints#call:cursor.execute~2 {lead}
Now get indexes

## DatabaseIntrospection.get_constraints#for:index, columns, unique, primary, orders, type_, definition, options in cursor.fetchall()/if:index not in constraints/assign:basic_index {lead}
'_btree' references
django.contrib.postgres.indexes.BTreeIndex.suffix.
