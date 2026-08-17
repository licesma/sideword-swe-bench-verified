---
style: plain
---

## MigrationRecorder {doc}

    Deal with storing migration records in the database.

    Because this table is actually itself used for dealing with model
    creation, it's the one thing we can't do normally via migrations.
    We manually handle table creation/schema updating (using schema backend)
    and then have a floating model to do queries with.

    If a migration is unapplied its row is removed from the table. Having
    a row in the table always means a migration is applied.
    

## MigrationRecorder.Migration {doc}

        Lazy load to avoid AppRegistryNotReady if installed apps import
        MigrationRecorder.
        

## MigrationRecorder.has_table {doc}
Return True if the django_migrations table exists.

## MigrationRecorder.ensure_schema {doc}
Ensure the table exists and has the correct schema.

## MigrationRecorder.ensure_schema#if:self.has_table() {lead}
If the table's there, that's fine - we've never changed its schema
in the codebase.

## MigrationRecorder.ensure_schema#try {lead}
Make the table

## MigrationRecorder.applied_migrations {doc}

        Return a dict mapping (app_name, migration_name) to Migration instances
        for all applied migrations.
        

## MigrationRecorder.applied_migrations#if:self.has_table()/else/return {lead}
If the django_migrations table doesn't exist, then no migrations
are applied.

## MigrationRecorder.record_applied {doc}
Record that a migration was applied.

## MigrationRecorder.record_unapplied {doc}
Record that a migration was unapplied.

## MigrationRecorder.flush {doc}
Delete all migration records. Useful for testing migrations.
