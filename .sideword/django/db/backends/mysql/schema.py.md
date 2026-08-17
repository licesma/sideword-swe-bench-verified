---
style: plain
---

## DatabaseSchemaEditor.sql_delete_column {lead}
No 'CASCADE' which works as a no-op in MySQL but is undocumented

## DatabaseSchemaEditor.quote_value#import:MySQLdb.converters {lead}
Inner import to allow module to fail to load gracefully

## DatabaseSchemaEditor.skip_default {doc}

        MySQL doesn't accept default values for some data types and implicitly
        treats these columns as nullable.
        

## DatabaseSchemaEditor.add_field#if:self.skip_default(field) and field.default not in (None, NOT_PROVIDED) {lead}
Simulate the effect of a one-off default.
field.default may be unhashable, so a set isn't used for "in" check.

## DatabaseSchemaEditor._field_should_be_indexed#if:storage == "InnoDB" and create_index and field.get_internal_type() == 'ForeignKey' and field.db_constraint {lead}
No need to create an index for ForeignKey fields except if
db_constraint=False because the index from that constraint won't be
created.

## DatabaseSchemaEditor._delete_composed_index {doc}

        MySQL can remove an implicit FK index on a field when that field is
        covered by another index like a unique_together. "covered" here means
        that the more complex index starts like the simpler one.
        http://bugs.mysql.com/bug.php?id=37910 / Django ticket #24757
        We check here before removing the [unique|index]_together if we have to
        recreate a FK index.
        

## DatabaseSchemaEditor._set_field_new_type_null_status {doc}

        Keep the null property of the old field. If it has changed, it will be
        handled separately.
        
