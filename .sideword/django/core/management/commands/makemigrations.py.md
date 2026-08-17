---
style: plain
---

## Command.handle#assign:app_labels {lead}
Make sure the app they asked for exists

## Command.handle#assign:loader {lead}
Load the current graph state. Pass in None for the connection so
the loader doesn't try to resolve replaced migrations from DB.

## Command.handle#assign:consistency_check_labels {lead}
Raise an error if any migrations are applied before their dependencies.

## Command.handle#assign:aliases_to_check {lead}
Non-default databases are only checked if database routers used.

## Command.handle#for:alias in sorted(aliases_to_check)/assign:connection {post}
At least one model must be migrated to the database.

## Command.handle#assign:conflicts {lead}
Before anything else, see if there's conflicting apps and drop out
hard if there are any and they don't want to merge

## Command.handle#if:app_labels {lead}
If app_labels is specified, filter out conflicting migrations for unspecified apps

## Command.handle#if:self.merge and not conflicts {lead}
If they want to merge and there's nothing to merge, then politely exit

## Command.handle#if:self.merge and conflicts {lead}
If they want to merge and there is something to merge, then
divert into the merge code

## Command.handle#assign:autodetector {lead}
Set up autodetector

## Command.handle#if:self.empty {lead}
If they want to make an empty migration, make one for each app

## Command.handle#if:self.empty/assign:changes~1 {lead}
Make a fake changes() result we can pass to arrange_for_graph

## Command.handle#assign:changes {lead}
Detect changes

## Command.handle#if:not changes/if:self.verbosity >= 1 {lead}
No changes? Tell them.

## Command.write_migration_files {doc}

        Takes a changes dict and writes them out as migration files.
        

## Command.write_migration_files#for:app_label, app_migrations in changes.items()/for:migration in app_migrations/assign:writer {lead}
Describe the migration

## Command.write_migration_files#for:app_label, app_migrations in changes.items()/for:migration in app_migrations/if:self.verbosity >= 1/try {lead}
Display a relative path if it's below the current working
directory, or an absolute path otherwise.

## Command.write_migration_files#for:app_label, app_migrations in changes.items()/for:migration in app_migrations/if:not self.dry_run/assign:migrations_directory {lead}
Write the migrations file to the disk.

## Command.write_migration_files#for:app_label, app_migrations in changes.items()/for:migration in app_migrations/if:not self.dry_run/if:not directory_created.get(app_label)/assign:directory_created[app_label] {lead}
We just do this once per app

## Command.write_migration_files#for:app_label, app_migrations in changes.items()/for:migration in app_migrations/if:not self.dry_run/elif:self.verbosity == 3/call:self.stdout.write~1 {lead}
Alternatively, makemigrations --dry-run --verbosity 3
will output the migrations to stdout rather than saving
the file to the disk.

## Command.handle_merge {doc}

        Handles merging together conflicted migrations interactively,
        if it's safe; otherwise, advises on how to fix it.
        

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/assign:merge_migrations {lead}
Grab out the migrations in question, and work out their
common ancestor.

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/for:migration in merge_migrations {lead}
Now work out the operations along each divergent branch

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/if:self.verbosity > 0 {lead}
In future, this could use some of the Optimizer code
(can_optimize_through) to automatically see if they're
mergeable. For now, we always just prompt the user.

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/if:questioner.ask_merge(app_label)/assign:numbers {lead}
If they still want to merge it, then write out an empty
file depending on the migrations needing merging.

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/if:questioner.ask_merge(app_label)/if:not self.dry_run/with:io.open(writer.path, "w", encoding='utf-8') {lead}
Write the merge migrations file to the disk

## Command.handle_merge#for:app_label, migration_names in conflicts.items()/if:questioner.ask_merge(app_label)/if:not self.dry_run/elif:self.verbosity == 3/call:self.stdout.write~1 {lead}
Alternatively, makemigrations --merge --dry-run --verbosity 3
will output the merge migrations to stdout rather than saving
the file to the disk.
