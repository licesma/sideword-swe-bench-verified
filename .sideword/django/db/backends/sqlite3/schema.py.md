---
style: plain
---

## DatabaseSchemaEditor.__enter__#with:self.connection.cursor()/call:c.execute~1 {lead}
Some SQLite schema alterations need foreign key constraints to be
disabled. This is the default in SQLite but can be changed with a
build flag and might change in future, so can't be relied upon.
We enforce it here for the duration of the transaction.

## DatabaseSchemaEditor.__exit__#with:self.connection.cursor()/call:c.execute {lead}
Restore initial FK setting - PRAGMA values can't be parametrized

## DatabaseSchemaEditor.quote_value#try {lead}
The backend "mostly works" without this function and there are use
cases for compiling Python without the sqlite3 libraries (e.g.
security hardening).

## DatabaseSchemaEditor.quote_value#if:isinstance(value, type(True)) {lead}
Manual emulation of SQLite parameter quoting

## DatabaseSchemaEditor.quote_value#if:isinstance(value, type(True))/elif:isinstance(value, (bytes, bytearray, six.memoryview))/assign:value {lead}
Bytes are only allowed for BLOB fields, encoded as string
literals containing hexadecimal data and preceded by a single "X"
character:
value = b'\x01\x02' => value_hex = b'0102' => return X'0102'

## DatabaseSchemaEditor.quote_value#if:isinstance(value, type(True))/elif:isinstance(value, (bytes, bytearray, six.memoryview))/return {lead}
Use 'ascii' encoding for b'01' => '01', no need to use force_text here.

## DatabaseSchemaEditor._remake_table {doc}

        Shortcut to transform a model from old_model into new_model

        The essential steps are:
          1. rename the model's existing table, e.g. "app_model" to "app_model__old"
          2. create a table with the updated definition called "app_model"
          3. copy the data from the old renamed table to the new table
          4. delete the "app_model__old" table
        

## DatabaseSchemaEditor._remake_table.is_self_referential {lead}
Self-referential fields must be recreated rather than copied from
the old model to ensure their remote_field.field_name doesn't refer
to an altered field.

## DatabaseSchemaEditor._remake_table#assign:body~1 {lead}
Work out the new fields dict / mapping

## DatabaseSchemaEditor._remake_table#assign:mapping {lead}
Since mapping might mix column names and default values,
its values must be already quoted.

## DatabaseSchemaEditor._remake_table#assign:rename_mapping {lead}
This maps field names (not columns) for things like unique_together

## DatabaseSchemaEditor._remake_table#assign:restore_pk_field {lead}
If any of the new or altered fields is introducing a new PK,
remove the old one

## DatabaseSchemaEditor._remake_table#if:create_field {lead}
Add in any created fields

## DatabaseSchemaEditor._remake_table#if:create_field/if:not create_field.many_to_many and create_field.concrete {lead}
Choose a default and insert it into the copy map

## DatabaseSchemaEditor._remake_table#if:alter_field {lead}
Add in any altered fields

## DatabaseSchemaEditor._remake_table#if:delete_field~1 {lead}
Remove any deleted fields

## DatabaseSchemaEditor._remake_table#if:delete_field~1/if:delete_field.many_to_many and delete_field.remote_field.through._meta.auto_created {lead}
Remove any implicit M2M tables

## DatabaseSchemaEditor._remake_table#assign:apps {lead}
Work inside a new app registry

## DatabaseSchemaEditor._remake_table#assign:body~2 {lead}
Provide isolated instances of the fields to the new model body so
that the existing model's internals aren't interfered with when
the dummy model is constructed.

## DatabaseSchemaEditor._remake_table#assign:unique_together {lead}
Work out the new value of unique_together, taking renames into
account

## DatabaseSchemaEditor._remake_table#assign:index_together {lead}
Work out the new value for index_together, taking renames into
account

## DatabaseSchemaEditor._remake_table#assign:meta_contents {lead}
Construct a new model for the new state

## DatabaseSchemaEditor._remake_table.altered_table_name#decorator:contextlib.contextmanager {lead}
We need to modify model._meta.db_table, but everything explodes
if the change isn't reversed before the end of this method. This
context manager helps us avoid that situation.

## DatabaseSchemaEditor._remake_table#with:altered_table_name(model, model._meta.db_table + "__old")/call:self.alter_db_table {lead}
Rename the old table to make way for the new

## DatabaseSchemaEditor.deferred_sql {lead}
Create a new table with the updated schema. We remove things
from the deferred SQL that match our table name, too

## DatabaseSchemaEditor._remake_table#with:altered_table_name(model, model._meta.db_table + "__old")/assign:field_maps {lead}
Copy data from the old table into the new table

## DatabaseSchemaEditor._remake_table#with:altered_table_name(model, model._meta.db_table + "__old")/call:self.delete_model {lead}
Delete the old table

## DatabaseSchemaEditor._remake_table#for:sql in self.deferred_sql {lead}
Run deferred SQL on correct table

## DatabaseSchemaEditor._remake_table#if:restore_pk_field {lead}
Fix any PK-removed field

## DatabaseSchemaEditor.delete_model#if:handle_autom2m/else/call:self.execute {lead}
Delete the table (and only that)

## DatabaseSchemaEditor.add_field {doc}

        Creates a field on a model.
        Usually involves adding a column, but may involve adding a
        table instead (for M2M fields)
        

## DatabaseSchemaEditor.add_field#if:field.many_to_many and field.remote_field.through._meta.auto_created {lead}
Special-case implicit M2M tables

## DatabaseSchemaEditor.remove_field {doc}

        Removes a field from a model. Usually involves deleting a column,
        but for M2Ms may involve deleting a table.
        

## DatabaseSchemaEditor.remove_field#if:field.many_to_many {lead}
M2M fields are a special case

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/if:field.remote_field.through._meta.auto_created {lead}
For implicit M2M tables, delete the auto-created table

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/if:field.remote_field.through._meta.auto_created {post}
For explicit "through" M2M fields, do nothing

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/else {lead}
For everything else, remake.

## DatabaseSchemaEditor.remove_field#if:field.many_to_many/else/if:field.db_parameters(connection=self.connection)['type'] is None {lead}
It might not actually have a column behind it

## DatabaseSchemaEditor._alter_field {doc}
Actually perform a "physical" (non-ManyToMany) field update.

## DatabaseSchemaEditor._alter_field#call:self._remake_table {lead}
Alter by remaking table

## DatabaseSchemaEditor._alter_many_to_many {doc}

        Alters M2Ms to repoint their to= endpoints.
        

## DatabaseSchemaEditor._alter_many_to_many#if:old_field.remote_field.through._meta.db_table == new_field.remote_field.through._meta.db_table/call:self._remake_table {lead}
The field name didn't change, but some options did; we have to propagate this altering.

## DatabaseSchemaEditor._alter_many_to_many#if:old_field.remote_field.through._meta.db_table == new_field.remote_field.through._meta.db_table/call:self._remake_table/arg:alter_field/item:old_field.remote_field.through._meta.get_field(old_field.m2m_reverse_field_name()) {lead}
We need the field that points to the target model, so we can tell alter_field to change it -
this is m2m_reverse_field_name() (as opposed to m2m_field_name, which points to our model)

## DatabaseSchemaEditor._alter_many_to_many#call:self.create_model {lead}
Make a new through table

## DatabaseSchemaEditor._alter_many_to_many#call:self.execute {lead}
Copy the data across

## DatabaseSchemaEditor._alter_many_to_many#call:self.delete_model {lead}
Delete the old through table
