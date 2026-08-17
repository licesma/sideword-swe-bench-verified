---
style: plain
---

## Command.execute#assign:options['no_color'] {lead}
sqlmigrate doesn't support coloring its output but we need to force
no_color=True so that the BEGIN/COMMIT statements added by
output_transaction don't get colored either.

## Command.handle#assign:connection {lead}
Get the database we're operating from

## Command.handle#assign:executor {lead}
Load up an executor to get all the migration data

## Command.handle#assign:app_label, migration_name {lead}
Resolve command-line arguments into a migration

## Command.handle#assign:self.output_transaction {lead}
Show begin/end around output only for atomic migrations

## Command.handle#assign:plan {lead}
Make a plan that represents just the requested migrations and show SQL
for it
