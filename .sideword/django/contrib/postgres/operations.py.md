---
style: plain
---

## CreateExtension.database_forwards#call:get_hstore_oids.cache_clear {lead}
Clear cached, stale oids.

## CreateExtension.database_forwards#call:register_type_handlers {lead}
Registering new type handlers cannot be done before the extension is
installed, otherwise a subsequent data migration would use the same
connection.

## CreateExtension.database_backwards#call:get_hstore_oids.cache_clear {lead}
Clear cached, stale oids.

## AddIndexConcurrently {doc}
Create an index using PostgreSQL's CREATE INDEX CONCURRENTLY syntax.

## RemoveIndexConcurrently {doc}
Remove an index using PostgreSQL's DROP INDEX CONCURRENTLY syntax.

## CreateCollation {doc}
Create a collation.

## RemoveCollation {doc}
Remove a collation.

## AddConstraintNotValid {doc}

    Add a table constraint without enforcing validation, using PostgreSQL's
    NOT VALID syntax.
    

## AddConstraintNotValid.database_forwards#if:self.allow_migrate_model(schema_editor.connection.alias, model)/if:constraint_sql/call:schema_editor.execute {lead}
Constraint.create_sql returns interpolated SQL which makes
params=None a necessity to avoid escaping attempts on
execution.

## ValidateConstraint {doc}
Validate a table NOT VALID constraint.

## ValidateConstraint.database_backwards#pass {lead}
PostgreSQL does not provide a way to make a constraint invalid.
