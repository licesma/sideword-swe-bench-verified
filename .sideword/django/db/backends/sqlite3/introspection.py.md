---
style: plain
---

## get_field_size {doc}
 Extract the size number from a "varchar(11)" type name 

## FlexibleFieldLookupDict {lead}
This light wrapper "fakes" a dictionary interface, because some SQLite data
types include variables in them -- e.g. "varchar(30)" -- and can't be matched
as a simple dictionary lookup.

## FlexibleFieldLookupDict.base_data_types_reverse {lead}
Maps SQL types to Django Field types. Some of the SQL types have multiple
entries here because SQLite allows for anything and doesn't normalize the
field type; it uses whatever was given.

## DatabaseIntrospection.get_field_type#if:description.pk and field_type in {'BigIntegerField', 'IntegerField', 'SmallIntegerField'}/return {lead}
No support for BigAutoField or SmallAutoField as SQLite treats
all integer primary keys as signed 64-bit integers.

## DatabaseIntrospection.get_table_list {doc}
Return a list of table and view names in the current database.

## DatabaseIntrospection.get_table_list#call:cursor.execute {lead}
Skip the sqlite_sequence system table used for autoincrement key
generation.

## DatabaseIntrospection.get_table_description {doc}

        Return a description of the table with the DB-API cursor.description
        interface.
        

## DatabaseIntrospection.get_relations {doc}

        Return a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_relations#assign:relations {lead}
Dictionary of relations to return

## DatabaseIntrospection.get_relations#call:cursor.execute {lead}
Schema for this table

## DatabaseIntrospection.get_relations#if:table_type == 'view'/return {lead}
It might be a view, then no results will be returned

## DatabaseIntrospection.get_relations#for:field_desc in results.split(',') {lead}
Walk through and look for references to other tables. SQLite doesn't
really have enforced references, but since it echoes out the SQL used
to create the table we can look for REFERENCES statements used there.

## DatabaseIntrospection.get_relations#for:field_desc in results.split(',')/if:field_desc.startswith("FOREIGN KEY")/assign:m {lead}
Find name of the target FK field

## DatabaseIntrospection.get_key_columns {doc}

        Return a list of (column_name, referenced_table_name, referenced_column_name)
        for all key columns in given table.
        

## DatabaseIntrospection.get_key_columns#call:cursor.execute {lead}
Schema for this table

## DatabaseIntrospection.get_key_columns#for:field_index, field_desc in enumerate(results.split(',')) {lead}
Walk through and look for references to other tables. SQLite doesn't
really have enforced references, but since it echoes out the SQL used
to create the table we can look for REFERENCES statements used there.

## DatabaseIntrospection.get_key_columns#for:field_index, field_desc in enumerate(results.split(','))/call:key_columns.append {lead}
This will append (column_name, referenced_table_name, referenced_column_name) to key_columns

## DatabaseIntrospection.get_primary_key_column {doc}
Return the column name of the primary key for the given table.

## DatabaseIntrospection.get_primary_key_column#call:cursor.execute {lead}
Don't use PRAGMA because that causes issues with some transactions

## DatabaseIntrospection.get_primary_key_column#if:table_type == 'view'/return {lead}
Views don't have a primary key.

## DatabaseIntrospection._get_foreign_key_constraints#for:row in cursor.fetchall()/assign:id_, _, table, from_, to {lead}
Remaining on_update/on_delete/match values are of no interest.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:token.match(sqlparse.tokens.Punctuation, '(')/elif:token.match(sqlparse.tokens.Punctuation, ')')/if:braces_deep < 0/break {lead}
End of columns and constraints for table definition.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:token.match(sqlparse.tokens.Punctuation, '(')/elif:braces_deep == 0 and token.match(sqlparse.tokens.Punctuation, ',')/break {lead}
End of current column or constraint definition.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:is_constraint_definition is None {lead}
Detect column or constraint definition by first token.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:is_constraint_definition/if:constraint_name is None {lead}
Detect constraint name by second token.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:is_constraint_definition/if:token.match(sqlparse.tokens.Keyword, 'UNIQUE') {lead}
Start constraint columns parsing after UNIQUE keyword.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:is_constraint_definition/if:token.match(sqlparse.tokens.Keyword, 'UNIQUE')/elif:unique/if:unique_braces_deep == braces_deep/if:unique_columns/assign:unique {lead}
Stop constraint parsing.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:is_constraint_definition/else/if:field_name is None {lead}
Detect field name by first token.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:token.match(sqlparse.tokens.Keyword, 'CHECK') {lead}
Start constraint columns parsing after CHECK keyword.

## DatabaseIntrospection._parse_column_or_constraint_definition#for:token in tokens/if:token.match(sqlparse.tokens.Keyword, 'CHECK')/elif:check/if:check_braces_deep == braces_deep/if:check_columns/assign:check {lead}
Stop constraint parsing.

## DatabaseIntrospection._parse_table_constraints#assign:statement {lead}
Check constraint parsing is based of SQLite syntax diagram.
https://www.sqlite.org/syntaxdiagrams.html#table-constraint

## DatabaseIntrospection._parse_table_constraints#for:token in tokens {lead}
Go to columns and constraint definition

## DatabaseIntrospection._parse_table_constraints#while:True {lead}
Parse columns and constraint definition

## DatabaseIntrospection.get_constraints {doc}

        Retrieve any constraints or keys (unique, pk, fk, check, index) across
        one or more columns.
        

## DatabaseIntrospection.get_constraints#try {lead}
Find inline check constraints.

## DatabaseIntrospection.get_constraints#try/except:TypeError/pass {lead}
table_name is a view.

## DatabaseIntrospection.get_constraints#call:cursor.execute {lead}
Get the index info

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/assign:number, index, unique {lead}
SQLite 3.8.9+ has 5 columns, however older versions only give 3
columns. Discard last 2 columns if there.

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/assign:sql, {lead}
There's at most one row.

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:not sql {lead}
Inline constraints are already detected in
_parse_table_constraints(). The reasons to avoid fetching inline
constraints from `PRAGMA index_list` are:
- Inline constraints can have a different name and information
  than what `PRAGMA index_list` gives.
- Not all inline constraints may appear in `PRAGMA index_list`.

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:not sql/continue {lead}
An inline constraint

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/call:cursor.execute~2 {lead}
Get the index info for that index

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:constraints[index]['index'] {lead}
Add type and column orders for indexes

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:constraints[index]['index']/assign:constraints[index]['type'] {lead}
SQLite doesn't support any index type other than b-tree

## DatabaseIntrospection.get_constraints#assign:pk_column {lead}
Get the PK

## DatabaseIntrospection.get_constraints#if:pk_column/assign:constraints["__primary__"] {lead}
SQLite doesn't actually give a name to the PK constraint,
so we invent one. This is fine, as the SQLite backend never
deletes PK constraints by name, as you can't delete constraints
in SQLite; we remake the table with a new PK instead.

## DatabaseIntrospection.get_constraints#if:pk_column/assign:constraints["__primary__"]/key:unique {trail}
It's not actually a unique constraint.
