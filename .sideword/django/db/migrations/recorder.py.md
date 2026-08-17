---
style: plain
---

## MigrationRecorder {doc}

    Deals with storing migration records in the database.

    Because this table is actually itself used for dealing with model
    creation, it's the one thing we can't do normally via migrations.
    We manually handle table creation/schema updating (using schema backend)
    and then have a floating model to do queries with.

    If a migration is unapplied its row is removed from the table. Having
    a row in the table always means a migration is applied.
    

## MigrationRecorder.ensure_schema {doc}

        Ensures the table exists and has the correct schema.
        

## MigrationRecorder.ensure_schema#if:self.Migration._meta.db_table in self.connection.introspection.table_names(self.connection.cursor()) {lead}
If the table's there, that's fine - we've never changed its schema
in the codebase.

## MigrationRecorder.ensure_schema#try {lead}
Make the table

## MigrationRecorder.applied_migrations {doc}

        Returns a set of (app, name) of applied migrations.
        

## MigrationRecorder.record_applied {doc}

        Records that a migration was applied.
        

## MigrationRecorder.record_unapplied {doc}

        Records that a migration was unapplied.
        

## MigrationRecorder.flush {doc}

        Deletes all migration records. Useful if you're testing migrations.
        
