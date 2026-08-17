---
style: plain
---

## DatabaseIntrospection.data_types_reverse {lead}
Maps type objects to Django Field types.

## DatabaseIntrospection.get_field_type#if:data_type == cx_Oracle.NUMBER {lead}
If it's a NUMBER with scale == 0, consider it an IntegerField

## DatabaseIntrospection.get_table_list {doc}

        Returns a list of table and view names in the current database.
        

## DatabaseIntrospection.get_table_description {doc}
Returns a description of the table, with the DB-API cursor.description interface.

## DatabaseIntrospection.get_table_description#for:desc in cursor.description/assign:name~1/arg:desc[0] {trail}
cx_Oracle always returns a 'str' on both Python 2 and 3

## DatabaseIntrospection.get_table_description#for:desc in cursor.description/assign:name~2 {trail}
cx_Oracle, for some reason, doubles percent signs.

## DatabaseIntrospection.table_name_converter {doc}
Table name comparison is case insensitive under Oracle

## DatabaseIntrospection._name_to_index {doc}

        Returns a dictionary of {field_name: field_index} for the given table.
        Indexes are 0-based.
        

## DatabaseIntrospection.get_relations {doc}

        Returns a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_constraints {doc}

        Retrieves any constraints or keys (unique, pk, fk, check, index) across one or more columns.
        

## DatabaseIntrospection.get_constraints#call:cursor.execute~1 {lead}
Loop over the constraints, getting PKs, uniques, and checks

## DatabaseIntrospection.get_constraints#for:constraint, column, pk, unique, check, index in cursor.fetchall()/if:constraint not in constraints {lead}
If we're the first column, make the record

## DatabaseIntrospection.get_constraints#for:constraint, column, pk, unique, check, index in cursor.fetchall()/if:constraint not in constraints/assign:constraints[constraint]/key:index {trail}
All P and U come with index

## DatabaseIntrospection.get_constraints#for:constraint, column, pk, unique, check, index in cursor.fetchall()/call:constraints[constraint]['columns'].append {lead}
Record the details

## DatabaseIntrospection.get_constraints#call:cursor.execute~2 {lead}
Foreign key constraints

## DatabaseIntrospection.get_constraints#for:constraint, column, other_table, other_column in cursor.fetchall()/if:constraint not in constraints {lead}
If we're the first column, make the record

## DatabaseIntrospection.get_constraints#for:constraint, column, other_table, other_column in cursor.fetchall()/call:constraints[constraint]['columns'].append {lead}
Record the details

## DatabaseIntrospection.get_constraints#call:cursor.execute~3 {lead}
Now get indexes

## DatabaseIntrospection.get_constraints#for:constraint, column, order, type_ in cursor.fetchall()/if:constraint not in constraints {lead}
If we're the first column, make the record

## DatabaseIntrospection.get_constraints#for:constraint, column, order, type_ in cursor.fetchall()/call:constraints[constraint]['columns'].append {lead}
Record the details
