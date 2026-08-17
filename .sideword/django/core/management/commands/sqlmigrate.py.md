---
style: plain
---

## Command.execute#assign:options['no_color'] {lead}
sqlmigrate doesn't support coloring its output but we need to force
no_color=True so that the BEGIN/COMMIT statements added by
output_transaction don't get colored either.

## Command.handle#assign:connection {lead}
Get the database we're operating from

## Command.handle#assign:loader {lead}
Load up an loader to get all the migration data, but don't replace
migrations.

## Command.handle#assign:app_label, migration_name {lead}
Resolve command-line arguments into a migration

## Command.handle#try~1 {lead}
Validate app_label

## Command.handle#assign:self.output_transaction {lead}
Show begin/end around output for atomic migrations, if the database
supports transactional DDL.

## Command.handle#assign:plan {lead}
Make a plan that represents just the requested migrations and show SQL
for it
