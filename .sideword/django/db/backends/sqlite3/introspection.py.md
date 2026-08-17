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

## DatabaseIntrospection.get_table_list {doc}

        Returns a list of table and view names in the current database.
        

## DatabaseIntrospection.get_table_list#call:cursor.execute {lead}
Skip the sqlite_sequence system table used for autoincrement key
generation.

## DatabaseIntrospection.get_table_description {doc}
Returns a description of the table, with the DB-API cursor.description interface.

## DatabaseIntrospection.column_name_converter {doc}

        SQLite will in some cases, e.g. when returning columns from views and
        subselects, return column names in 'alias."column"' format instead of
        simply 'column'.

        Affects SQLite < 3.7.15, fixed by http://www.sqlite.org/src/info/5526e0aa3c
        

## DatabaseIntrospection.column_name_converter#if:self.connection.Database.sqlite_version_info < (3, 7, 15) {lead}
TODO: remove when SQLite < 3.7.15 is sufficiently old.
3.7.13 ships in Debian stable as of 2014-03-21.

## DatabaseIntrospection.get_relations {doc}

        Return a dictionary of {field_name: (field_name_other_table, other_table)}
        representing all relationships to the given table.
        

## DatabaseIntrospection.get_relations#assign:relations {lead}
Dictionary of relations to return

## DatabaseIntrospection.get_relations#call:cursor.execute {lead}
Schema for this table

## DatabaseIntrospection.get_relations#try/except:TypeError/return {lead}
It might be a view, then no results will be returned

## DatabaseIntrospection.get_relations#for:field_desc in results.split(',') {lead}
Walk through and look for references to other tables. SQLite doesn't
really have enforced references, but since it echoes out the SQL used
to create the table we can look for REFERENCES statements used there.

## DatabaseIntrospection.get_relations#for:field_desc in results.split(',')/if:field_desc.startswith("FOREIGN KEY")/assign:m {lead}
Find name of the target FK field

## DatabaseIntrospection.get_key_columns {doc}

        Returns a list of (column_name, referenced_table_name, referenced_column_name) for all
        key columns in given table.
        

## DatabaseIntrospection.get_key_columns#call:cursor.execute {lead}
Schema for this table

## DatabaseIntrospection.get_key_columns#for:field_index, field_desc in enumerate(results.split(',')) {lead}
Walk through and look for references to other tables. SQLite doesn't
really have enforced references, but since it echoes out the SQL used
to create the table we can look for REFERENCES statements used there.

## DatabaseIntrospection.get_key_columns#for:field_index, field_desc in enumerate(results.split(','))/call:key_columns.append {lead}
This will append (column_name, referenced_table_name, referenced_column_name) to key_columns

## DatabaseIntrospection.get_indexes#for:index, unique in [(field[1], field[2]) for field in cursor.fetchall()] {lead}
seq, name, unique

## DatabaseIntrospection.get_indexes#for:index, unique in [(field[1], field[2]) for field in cursor.fetchall()]/if:len(info) != 1 {lead}
Skip indexes across multiple fields

## DatabaseIntrospection.get_indexes#for:index, unique in [(field[1], field[2]) for field in cursor.fetchall()]/assign:name {trail}
seqno, cid, name

## DatabaseIntrospection.get_primary_key_column {doc}

        Get the column name of the primary key for the given table.
        

## DatabaseIntrospection.get_primary_key_column#call:cursor.execute {lead}
Don't use PRAGMA because that causes issues with some transactions

## DatabaseIntrospection._table_info#return {lead~1}
cid, name, type, notnull, default_value, pk

## DatabaseIntrospection._table_info#return {lead~2}
undocumented

## DatabaseIntrospection.get_constraints {doc}

        Retrieves any constraints or keys (unique, pk, fk, check, index) across one or more columns.
        

## DatabaseIntrospection.get_constraints#call:cursor.execute {lead}
Get the index info

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/assign:number, index, unique {lead}
Sqlite3 3.8.9+ has 5 columns, however older versions only give 3
columns. Discard last 2 columns if there.

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/call:cursor.execute {lead}
Get the index info for that index

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:constraints[index]['index'] and not constraints[index]['unique'] {lead}
Add type and column orders for indexes

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:constraints[index]['index'] and not constraints[index]['unique']/assign:constraints[index]['type'] {lead}
SQLite doesn't support any index type other than b-tree

## DatabaseIntrospection.get_constraints#for:row in cursor.fetchall()/if:constraints[index]['index'] and not constraints[index]['unique']/for:sql, in cursor.fetchall() {lead}
There would be only 1 row to loop over

## DatabaseIntrospection.get_constraints#assign:pk_column {lead}
Get the PK

## DatabaseIntrospection.get_constraints#if:pk_column/assign:constraints["__primary__"] {lead}
SQLite doesn't actually give a name to the PK constraint,
so we invent one. This is fine, as the SQLite backend never
deletes PK constraints by name, as you can't delete constraints
in SQLite; we remake the table with a new PK instead.

## DatabaseIntrospection.get_constraints#if:pk_column/assign:constraints["__primary__"]/key:unique {trail}
It's not actually a unique constraint.
