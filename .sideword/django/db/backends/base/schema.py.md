---
style: plain
---

## _is_relevant_relation {doc}

    When altering the given field, must constraints on its model from the given
    relation be temporarily dropped?
    

## _is_relevant_relation#if:field.many_to_many/return {lead}
M2M reverse field

## _is_relevant_relation#if:altered_field.primary_key and field.to_fields == [None]/return {lead}
Foreign key constraint on the primary key, which is being altered.

## _is_relevant_relation#return {lead}
Is the constraint targeting the field being altered?

## _related_non_m2m_objects#assign:related_fields {lead}
Filter out m2m objects from reverse relations.
Return (old_relation, new_relation) tuples.

## BaseDatabaseSchemaEditor {doc}

    This class and its subclasses are responsible for emitting schema-changing
    statements to the databases - model creation/removal/alteration, field
    renaming, index fiddling, and so on.
    

## BaseDatabaseSchemaEditor.sql_create_table {lead}
Overrideable SQL templates

## BaseDatabaseSchemaEditor.__enter__ {lead}
State-managing methods

## BaseDatabaseSchemaEditor.execute {lead}
Core utility functions

## BaseDatabaseSchemaEditor.execute {doc}
Execute the given SQL statement, with optional parameters.

## BaseDatabaseSchemaEditor.execute#if:not self.collect_sql and self.connection.in_atomic_block and not self.connection.features.can_rollback_ddl {lead}
Don't perform the transactional DDL check if SQL is being collected
as it's not going to be executed anyway.

## BaseDatabaseSchemaEditor.execute#assign:sql {lead}
Account for non-string statement objects.

## BaseDatabaseSchemaEditor.execute#call:logger.debug {lead}
Log the command we're running, then run it

## BaseDatabaseSchemaEditor.table_sql {doc}
Take a model and return its table definition.

## BaseDatabaseSchemaEditor.table_sql#for:field_names in model._meta.unique_together {lead}
Add any unique_togethers (always deferred, as some fields might be
created afterward, like geometry fields with some backends).

## BaseDatabaseSchemaEditor.table_sql#assign:column_sqls {lead}
Create column SQL, add FK deferreds if needed.

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/assign:definition, extra_params {lead}
SQL.

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/assign:db_params {lead}
Check constraints can go on the column SQL here.

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/assign:col_type_suffix {lead}
Autoincrement SQL (for backends with inline variant).

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/if:field.remote_field and field.db_constraint {lead}
FK.

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/call:column_sqls.append {lead}
Add the SQL to our big list.

## BaseDatabaseSchemaEditor.table_sql#for:field in model._meta.local_fields/if:field.get_internal_type() in ('AutoField', 'BigAutoField', 'SmallAutoField') {lead}
Autoincrement SQL (for backends with post table definition
variant).

## BaseDatabaseSchemaEditor._iter_column_sql {lead}
Field <-> database mapping functions

## BaseDatabaseSchemaEditor._iter_column_sql#assign:null {lead}
Work out nullability.

## BaseDatabaseSchemaEditor._iter_column_sql#assign:include_default {lead~1}
Include a default value, if requested.

## BaseDatabaseSchemaEditor._iter_column_sql#assign:include_default {lead~2}
Don't include a default value if it's a nullable field and the
default cannot be dropped in the ALTER COLUMN statement (e.g.
MySQL longtext and longblob).

## BaseDatabaseSchemaEditor._iter_column_sql#if:include_default/if:default_value is not None/if:self.connection.features.requires_literal_defaults/yield {lead}
Some databases can't take defaults as a parameter (Oracle).
If this is the case, the individual schema backend should
implement prepare_default().

## BaseDatabaseSchemaEditor._iter_column_sql#if:field.empty_strings_allowed and not field.primary_key and self.connection.features.interprets_empty_strings_as_nulls {lead}
Oracle treats the empty string ('') as null, so coerce the null
option whenever '' is a possible value.

## BaseDatabaseSchemaEditor._iter_column_sql#assign:tablespace {lead}
Optionally add the tablespace if it's an implicitly indexed column.

## BaseDatabaseSchemaEditor.column_sql {doc}

        Return the column definition for a field. The field must already have
        had set_attributes_from_name() called.
        

## BaseDatabaseSchemaEditor.column_sql#assign:db_params {lead}
Get the column's type and use that as the basis of the SQL.

## BaseDatabaseSchemaEditor.column_sql#if:column_db_type is None {lead}
Check for fields that aren't actually columns (e.g. M2M).

## BaseDatabaseSchemaEditor.column_sql#return/item:' '.join( self._iter_column_sql(column_db_type, params, model, field, include_default) )/arg:self._iter_column_sql(column_db_type, params, model, field, include_default) {lead}
This appends to the params being returned.

## BaseDatabaseSchemaEditor.skip_default {doc}

        Some backends don't accept default values for certain columns types
        (i.e. MySQL longtext and longblob).
        

## BaseDatabaseSchemaEditor.skip_default_on_alter {doc}

        Some backends don't accept default values for certain columns types
        (i.e. MySQL longtext and longblob) in the ALTER COLUMN statement.
        

## BaseDatabaseSchemaEditor.prepare_default {doc}

        Only used for backends which have requires_literal_defaults feature
        

## BaseDatabaseSchemaEditor._column_default_sql {doc}

        Return the SQL to use in a DEFAULT clause. The resulting string should
        contain a '%s' placeholder for a default value.
        

## BaseDatabaseSchemaEditor._effective_default#if:field.has_default() {lead}
This method allows testing its logic without a connection.

## BaseDatabaseSchemaEditor.effective_default {doc}
Return a field's effective database default value.

## BaseDatabaseSchemaEditor.quote_value {doc}

        Return a quoted version of the value so it's safe to use in an SQL
        string. This is not safe against injection from user code; it is
        intended only for use in making SQL scripts or preparing default values
        for particularly tricky backends (defaults are not user-defined, though,
        so this is safe).
        

## BaseDatabaseSchemaEditor.create_model {lead}
Actions

## BaseDatabaseSchemaEditor.create_model {doc}

        Create a table and any accompanying indexes or unique constraints for
        the given `model`.
        

## BaseDatabaseSchemaEditor.create_model#call:self.execute {lead}
Prevent using [] as params, in the case a literal '%' is used in the definition

## BaseDatabaseSchemaEditor.create_model#call:self.deferred_sql.extend {lead}
Add any field index and index_together's (deferred as SQLite _remake_table needs it)

## BaseDatabaseSchemaEditor.create_model#for:field in model._meta.local_many_to_many {lead}
Make M2M tables

## BaseDatabaseSchemaEditor.delete_model {doc}
Delete a model from the database.

## BaseDatabaseSchemaEditor.delete_model#for:field in model._meta.local_many_to_many {lead}
Handle auto-created intermediary models

## BaseDatabaseSchemaEditor.delete_model#call:self.execute {lead}
Delete the table

## BaseDatabaseSchemaEditor.delete_model#for:sql in list(self.deferred_sql) {lead}
Remove all deferred statements referencing the deleted table.

## BaseDatabaseSchemaEditor.add_index {doc}
Add an index on a model.

## BaseDatabaseSchemaEditor.add_index#call:self.execute {lead}
Index.create_sql returns interpolated SQL which makes params=None a
necessity to avoid escaping attempts on execution.

## BaseDatabaseSchemaEditor.remove_index {doc}
Remove an index from a model.

## BaseDatabaseSchemaEditor.add_constraint {doc}
Add a constraint to a model.

## BaseDatabaseSchemaEditor.add_constraint#if:sql/call:self.execute {lead}
Constraint.create_sql returns interpolated SQL which makes
params=None a necessity to avoid escaping attempts on execution.

## BaseDatabaseSchemaEditor.remove_constraint {doc}
Remove a constraint from a model.

## BaseDatabaseSchemaEditor.alter_unique_together {doc}

        Deal with a model changing its unique_together. The input
        unique_togethers must be doubly-nested, not the single-nested
        ["foo", "bar"] format.
        

## BaseDatabaseSchemaEditor.alter_unique_together#for:fields in olds.difference(news) {lead}
Deleted uniques

## BaseDatabaseSchemaEditor.alter_unique_together#for:field_names in news.difference(olds) {lead}
Created uniques

## BaseDatabaseSchemaEditor.alter_index_together {doc}

        Deal with a model changing its index_together. The input
        index_togethers must be doubly-nested, not the single-nested
        ["foo", "bar"] format.
        

## BaseDatabaseSchemaEditor.alter_index_together#for:fields in olds.difference(news) {lead}
Deleted indexes

## BaseDatabaseSchemaEditor.alter_index_together#for:field_names in news.difference(olds) {lead}
Created indexes

## BaseDatabaseSchemaEditor.alter_db_table {doc}
Rename the table a model points to.

## BaseDatabaseSchemaEditor.alter_db_table#for:sql in self.deferred_sql {lead}
Rename all references to the old table name.

## BaseDatabaseSchemaEditor.alter_db_tablespace {doc}
Move a model's table between tablespaces.

## BaseDatabaseSchemaEditor.add_field {doc}

        Create a field on a model. Usually involves adding a column, but may
        involve adding a table instead (for M2M fields).
        

## BaseDatabaseSchemaEditor.add_field#if:field.many_to_many and field.remote_field.through._meta.auto_created {lead}
Special-case implicit M2M tables

## BaseDatabaseSchemaEditor.add_field#assign:definition, params {lead}
Get the column's definition

## BaseDatabaseSchemaEditor.add_field#if:definition is None {lead}
It might not actually have a column behind it

## BaseDatabaseSchemaEditor.add_field#assign:db_params {lead}
Check constraints can go on the column SQL here

## BaseDatabaseSchemaEditor.add_field#if:field.remote_field and self.connection.features.supports_foreign_keys and field.db_constraint/if:self.sql_create_column_inline_fk {lead}
Add FK constraint inline, if supported.

## BaseDatabaseSchemaEditor.add_field#if:field.remote_field and self.connection.features.supports_foreign_keys and field.db_constraint/if:self.sql_create_column_inline_fk/else {lead}
Otherwise, add FK constraints later.

## BaseDatabaseSchemaEditor.add_field#assign:sql {lead}
Build the SQL and run it

## BaseDatabaseSchemaEditor.add_field#if:not self.skip_default_on_alter(field) and self.effective_default(field) is not None {lead}
Drop the default if we need to
(Django usually does not use in-database defaults)

## BaseDatabaseSchemaEditor.add_field#call:self.deferred_sql.extend {lead}
Add an index, if required

## BaseDatabaseSchemaEditor.add_field#if:self.connection.features.connection_persists_old_columns {lead}
Reset connection if required

## BaseDatabaseSchemaEditor.remove_field {doc}

        Remove a field from a model. Usually involves deleting a column,
        but for M2Ms may involve deleting a table.
        

## BaseDatabaseSchemaEditor.remove_field#if:field.many_to_many and field.remote_field.through._meta.auto_created {lead}
Special-case implicit M2M tables

## BaseDatabaseSchemaEditor.remove_field#if:field.db_parameters(connection=self.connection)['type'] is None {lead}
It might not actually have a column behind it

## BaseDatabaseSchemaEditor.remove_field#if:field.remote_field {lead}
Drop any FK constraints, MySQL requires explicit deletion

## BaseDatabaseSchemaEditor.remove_field#assign:sql {lead}
Delete the column

## BaseDatabaseSchemaEditor.remove_field#if:self.connection.features.connection_persists_old_columns {lead}
Reset connection if required

## BaseDatabaseSchemaEditor.remove_field#for:sql in list(self.deferred_sql) {lead}
Remove all deferred statements referencing the deleted column.

## BaseDatabaseSchemaEditor.alter_field {doc}

        Allow a field's type, uniqueness, nullability, default, column,
        constraints, etc. to be modified.
        `old_field` is required to compute the necessary changes.
        If `strict` is True, raise errors if the old column does not match
        `old_field` precisely.
        

## BaseDatabaseSchemaEditor.alter_field#assign:old_db_params {lead}
Ensure this field is even column-based

## BaseDatabaseSchemaEditor.alter_field#if:(old_type is None and old_field.remote_field is None) or (new_type is None and new_field.remote_field is None)/elif:old_type is None and new_type is None and ( old_field.remote_field.through and new_field.remote_field.through and not old_field.remote_field.through._meta.auto_created and not new_field.remote_field.through._meta.auto_created)~2/return {lead}
Both sides have through models; this is a no-op.

## BaseDatabaseSchemaEditor._alter_field {doc}
Perform a "physical" (non-ManyToMany) field update.

## BaseDatabaseSchemaEditor._alter_field#assign:fks_dropped {lead}
Drop any FK constraints, we'll remake them later

## BaseDatabaseSchemaEditor._alter_field#if:old_field.unique and (not new_field.unique or self._field_became_primary_key(old_field, new_field)) {lead}
Has unique been removed?

## BaseDatabaseSchemaEditor._alter_field#if:old_field.unique and (not new_field.unique or self._field_became_primary_key(old_field, new_field))/assign:meta_constraint_names {lead}
Find the unique constraint for this field

## BaseDatabaseSchemaEditor._alter_field#assign:drop_foreign_keys {lead}
Drop incoming FK constraints if the field is a primary key or unique,
which might be a to_field target, and things are going to change.

## BaseDatabaseSchemaEditor._alter_field#if:drop_foreign_keys~1/for:_old_rel, new_rel in _related_non_m2m_objects(old_field, new_field) {lead}
'_meta.related_field' also contains M2M reverse fields, these
will be filtered out

## BaseDatabaseSchemaEditor._alter_field#if:old_field.db_index and not old_field.unique and (not new_field.db_index or new_field.unique) {lead}
Removed an index? (no strict check, as multiple indexes are possible)
Remove indexes if db_index switched to False or a unique constraint
will now be used in lieu of an index. The following lines from the
truth table show all True cases; the rest are False:

old_field.db_index | old_field.unique | new_field.db_index | new_field.unique
------------------------------------------------------------------------------
True               | False            | False              | False
True               | False            | False              | True
True               | False            | True               | True

## BaseDatabaseSchemaEditor._alter_field#if:old_field.db_index and not old_field.unique and (not new_field.db_index or new_field.unique)/assign:meta_index_names {lead}
Find the index for this field

## BaseDatabaseSchemaEditor._alter_field#if:old_field.db_index and not old_field.unique and (not new_field.db_index or new_field.unique)/assign:index_names {lead}
Retrieve only BTREE indexes since this is what's created with
db_index=True.

## BaseDatabaseSchemaEditor._alter_field#if:old_field.db_index and not old_field.unique and (not new_field.db_index or new_field.unique)/for:index_name in index_names/call:self.execute {lead}
The only way to check if an index was created with
db_index=True or with Index(['field'], name='foo')
is to look at its name (refs #28053).

## BaseDatabaseSchemaEditor._alter_field#if:old_db_params['check'] != new_db_params['check'] and old_db_params['check'] {lead}
Change check constraints?

## BaseDatabaseSchemaEditor._alter_field#if:old_field.column != new_field.column {lead}
Have they renamed the column?

## BaseDatabaseSchemaEditor._alter_field#if:old_field.column != new_field.column/for:sql in self.deferred_sql {lead}
Rename all references to the renamed column.

## BaseDatabaseSchemaEditor._alter_field#assign:actions {lead}
Next, start accumulating actions to do

## BaseDatabaseSchemaEditor._alter_field#assign:old_collation {lead}
Collation change?

## BaseDatabaseSchemaEditor._alter_field#if:old_collation != new_collation/assign:fragment {lead}
Collation change handles also a type change.

## BaseDatabaseSchemaEditor._alter_field#if:old_collation != new_collation/elif:old_type != new_type {lead}
Type change?

## BaseDatabaseSchemaEditor._alter_field#assign:needs_database_default {lead}
When changing a column NULL constraint to NOT NULL with a given
default value, we need to perform 4 steps:
 1. Add a default for new incoming writes
 2. Update existing NULL rows with new default
 3. Replace NULL constraint with NOT NULL
 4. Drop the default again.
Default change?

## BaseDatabaseSchemaEditor._alter_field#if:old_field.null != new_field.null {lead}
Nullability change?

## BaseDatabaseSchemaEditor._alter_field#assign:four_way_default_alteration {lead}
Only if we have a default and there is a change from NULL to NOT NULL

## BaseDatabaseSchemaEditor._alter_field#if:actions or null_actions/if:not four_way_default_alteration/assign:actions {lead}
If we don't have to do a 4-way default alteration we can
directly run a (NOT) NULL alteration

## BaseDatabaseSchemaEditor._alter_field#if:actions or null_actions/if:self.connection.features.supports_combined_alters and actions {lead}
Combine actions together if we can (e.g. postgres)

## BaseDatabaseSchemaEditor._alter_field#if:actions or null_actions/for:sql, params in actions {lead}
Apply those actions

## BaseDatabaseSchemaEditor._alter_field#if:actions or null_actions/if:four_way_default_alteration/call:self.execute {lead}
Update existing rows with default value

## BaseDatabaseSchemaEditor._alter_field#if:actions or null_actions/if:four_way_default_alteration/for:sql, params in null_actions {lead}
Since we didn't run a NOT NULL change before we need to do it
now

## BaseDatabaseSchemaEditor._alter_field#if:old_field.primary_key and not new_field.primary_key {lead}
If primary_key changed to False, delete the primary key constraint.

## BaseDatabaseSchemaEditor._alter_field#if:self._unique_should_be_added(old_field, new_field) {lead}
Added a unique?

## BaseDatabaseSchemaEditor._alter_field#if:(not old_field.db_index or old_field.unique) and new_field.db_index and not new_field.unique {lead}
Added an index? Add an index if db_index switched to True or a unique
constraint will no longer be used in lieu of an index. The following
lines from the truth table show all True cases; the rest are False:

old_field.db_index | old_field.unique | new_field.db_index | new_field.unique
------------------------------------------------------------------------------
False              | False            | True               | False
False              | True             | True               | False
True               | True             | True               | False

## BaseDatabaseSchemaEditor._alter_field#assign:rels_to_update {lead}
Type alteration on primary key? Then we need to alter the column
referring to us.

## BaseDatabaseSchemaEditor._alter_field#if:self._field_became_primary_key(old_field, new_field) {lead}
Changed to become primary key?

## BaseDatabaseSchemaEditor._alter_field#if:self._field_became_primary_key(old_field, new_field)/call:self.execute {lead}
Make the new one

## BaseDatabaseSchemaEditor._alter_field#if:self._field_became_primary_key(old_field, new_field)/call:rels_to_update.extend {lead}
Update all referencing columns

## BaseDatabaseSchemaEditor._alter_field#for:old_rel, new_rel in rels_to_update {lead}
Handle our type alters on the other end of rels from the PK stuff above

## BaseDatabaseSchemaEditor._alter_field#if:self.connection.features.supports_foreign_keys and new_field.remote_field and (fks_dropped or not old_field.remote_field or not old_field.db_constraint) and new_field.db_constraint {lead}
Does it have a foreign key?

## BaseDatabaseSchemaEditor._alter_field#if:drop_foreign_keys~3 {lead}
Rebuild FKs that pointed to us if we previously had to drop them

## BaseDatabaseSchemaEditor._alter_field#if:old_db_params['check'] != new_db_params['check'] and new_db_params['check'] {lead}
Does it have check constraints we need to add?

## BaseDatabaseSchemaEditor._alter_field#if:needs_database_default {lead}
Drop the default if we need to
(Django usually does not use in-database defaults)

## BaseDatabaseSchemaEditor._alter_field#if:self.connection.features.connection_persists_old_columns {lead}
Reset connection if required

## BaseDatabaseSchemaEditor._alter_column_null_sql {doc}

        Hook to specialize column null alteration.

        Return a (sql, params) fragment to set a column to null or non-null
        as required by new_field, or None if no changes are required.
        

## BaseDatabaseSchemaEditor._alter_column_null_sql#if:self.connection.features.interprets_empty_strings_as_nulls and new_field.empty_strings_allowed/return {lead}
The field is nullable in the database anyway, leave it alone.

## BaseDatabaseSchemaEditor._alter_column_default_sql {doc}

        Hook to specialize column default alteration.

        Return a (sql, params) fragment to add or drop (depending on the drop
        argument) a default to new_field's column.
        

## BaseDatabaseSchemaEditor._alter_column_default_sql#if:drop~1/elif:self.connection.features.requires_literal_defaults/assign:default {lead}
Some databases (Oracle) can't take defaults as a parameter
If this is the case, the SchemaEditor for that database should
implement prepare_default().

## BaseDatabaseSchemaEditor._alter_column_type_sql {doc}

        Hook to specialize column type alteration for different backends,
        for cases when a creation type is different to an alteration type
        (e.g. SERIAL in PostgreSQL, PostGIS fields).

        Return a two-tuple of: an SQL fragment of (sql, params) to insert into
        an ALTER TABLE statement and a list of extra (sql, params) tuples to
        run once the field is altered.
        

## BaseDatabaseSchemaEditor._alter_many_to_many {doc}
Alter M2Ms to repoint their to= endpoints.

## BaseDatabaseSchemaEditor._alter_many_to_many#if:old_field.remote_field.through._meta.db_table != new_field.remote_field.through._meta.db_table {lead}
Rename the through table

## BaseDatabaseSchemaEditor._alter_many_to_many#call:self.alter_field~1 {lead}
Repoint the FK to the other side

## BaseDatabaseSchemaEditor._alter_many_to_many#call:self.alter_field~1/arg:old_field.remote_field.through._meta.get_field(old_field.m2m_reverse_field_name()) {lead}
We need the field that points to the target model, so we can tell alter_field to change it -
this is m2m_reverse_field_name() (as opposed to m2m_field_name, which points to our model)

## BaseDatabaseSchemaEditor._alter_many_to_many#call:self.alter_field~2/arg:old_field.remote_field.through._meta.get_field(old_field.m2m_field_name()) {lead}
for self-referential models we need to alter field from the other end too

## BaseDatabaseSchemaEditor._create_index_name {doc}

        Generate a unique name for an index/unique constraint.

        The name is divided into 3 parts: the table name, the column names,
        and a unique digest and suffix.
        

## BaseDatabaseSchemaEditor._create_index_name#assign:index_name~1 {lead}
If everything fits into max_length, use that name.

## BaseDatabaseSchemaEditor._create_index_name#if:len(hash_suffix_part) > max_length / 3 {lead}
Shorten a long suffix.

## BaseDatabaseSchemaEditor._create_index_name#if:index_name[0] == "_" or index_name[0].isdigit() {lead}
Prepend D if needed to prevent the name from starting with an
underscore or a number (not permitted on Oracle).

## BaseDatabaseSchemaEditor._create_index_sql {doc}

        Return the SQL statement to create the index for one or several fields
        or expressions. `sql` can be specified if the syntax differs from the
        standard (GIS indexes, ...).
        

## BaseDatabaseSchemaEditor._model_indexes_sql {doc}

        Return a list of all index SQL statements (field indexes,
        index_together, Meta.indexes) for the specified model.
        

## BaseDatabaseSchemaEditor._field_indexes_sql {doc}

        Return a list of all index SQL statements for the specified field.
        

## BaseDatabaseSchemaEditor._field_should_be_altered#assign:non_database_attrs {lead}
Don't alter when:
- changing only a field name
- changing an attribute that doesn't affect the schema
- adding only a db_column and the column name is not changed

## BaseDatabaseSchemaEditor._field_should_be_altered#assign:non_database_attrs/item:'on_delete' {lead}
Database-level options are not supported, see #21961.

## BaseDatabaseSchemaEditor._unique_sql#if:condition or include or opclasses or expressions/assign:sql {lead}
Databases support conditional, covering, and functional unique
constraints via a unique index.

## BaseDatabaseSchemaEditor._constraint_names {doc}
Return all constraint names matching the columns and conditions.
