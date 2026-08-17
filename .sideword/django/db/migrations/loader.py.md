---
style: plain
---

## MigrationLoader {doc}

    Loads migration files from disk, and their status from the database.

    Migration files are expected to live in the "migrations" directory of
    an app. Their names are entirely unimportant from a code perspective,
    but will probably follow the 1234_name.py convention.

    On initialization, this class will scan those directories, and open and
    read the python files, looking for a class called Migration, which should
    inherit from django.db.migrations.Migration. See
    django.db.migrations.migration for what that looks like.

    Some migrations will be marked as "replacing" another set of migrations.
    These are loaded into a separate set of migrations away from the main ones.
    If all the migrations they replace are either unapplied or missing from
    disk, then they are injected into the main set, replacing the named migrations.
    Any dependency pointers to the replaced migrations are re-pointed to the
    new migration.

    This does mean that this class MUST also talk to the database as well as
    to disk, but this is probably fine. We're already not just operating
    in memory.
    

## MigrationLoader.migrations_module {doc}

        Return the path to the migrations module for the specified app_label
        and a boolean indicating if the module is specified in
        settings.MIGRATION_MODULE.
        

## MigrationLoader.load_disk {doc}

        Loads the migrations from all INSTALLED_APPS from disk.
        

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/assign:module_name, explicit {lead}
Get the migrations module directory

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/try/except:ImportError/if:(explicit and self.ignore_no_migrations) or ( not explicit and "No module named" in str(e) and MIGRATIONS_MODULE_NAME in str(e)) {lead}
I hate doing this, but I don't want to squash other import errors.
Might be better to try a directory check directly.

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/try/else/if:not hasattr(module, '__file__') {lead}
PY3 will happily import empty dirs as namespaces.

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/try/else/if:not hasattr(module, '__path__') {lead}
Module is not a package (e.g. migrations.py).

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/try/else/if:was_loaded {lead}
Force a reload if it's already loaded (tests need this)

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/assign:migration_names {lead}
Scan for .py files

## MigrationLoader.load_disk#for:app_config in apps.get_app_configs()/for:migration_name in migration_names {lead}
Load them

## MigrationLoader.get_migration {doc}
Gets the migration exactly named, or raises `graph.NodeNotFoundError`

## MigrationLoader.get_migration_by_prefix {doc}
Returns the migration(s) which match the given app label and name _prefix_

## MigrationLoader.get_migration_by_prefix#assign:results {lead}
Do the search

## MigrationLoader.check_key#if:key[0] == current_app {lead}
Special-case __first__, which means "the first migration" for
migrated apps, and is ignored for unmigrated apps. It allows
makemigrations to declare dependencies on apps before they even have
migrations.

## MigrationLoader.check_key#if:key[0] == current_app/return {lead}
Ignore __first__ references to the same app (#22325)

## MigrationLoader.check_key#if:key[0] in self.unmigrated_apps/return {lead}
This app isn't migrated, but something depends on it.
The models will get auto-added into the state, though
so we're fine.

## MigrationLoader.check_key#if:key[0] in self.migrated_apps/try/if:key[1] == "__first__"/else {trail}
"__latest__"

## MigrationLoader.add_internal_dependencies {doc}

        Internal dependencies need to be added first to ensure `__first__`
        dependencies find the correct root node.
        

## MigrationLoader.add_internal_dependencies#for:parent in migration.dependencies/if:parent[0] != key[0] or parent[1] == '__first__'/continue {lead}
Ignore __first__ references to the same app (#22325).

## MigrationLoader.add_external_dependencies#for:parent in migration.dependencies/if:key[0] == parent[0] {lead}
Skip internal dependencies

## MigrationLoader.build_graph {doc}

        Builds a migration dependency graph using both the disk and database.
        You'll need to rebuild the graph if you apply migrations. This isn't
        usually a problem as generally migration stuff runs in a one-shot process.
        

## MigrationLoader.build_graph#call:self.load_disk {lead}
Load disk data

## MigrationLoader.build_graph#if:self.connection is None {lead}
Load database data

## MigrationLoader.graph {lead}
To start, populate the migration graph with nodes for ALL migrations
and their dependencies. Also make note of replacing migrations at this step.

## MigrationLoader.build_graph#for:key, migration in self.disk_migrations.items()~1/call:self.add_internal_dependencies {lead}
Internal (aka same-app) dependencies.

## MigrationLoader.build_graph#for:key, migration in self.disk_migrations.items()~1/if:migration.replaces {lead}
Replacing migrations.

## MigrationLoader.build_graph#for:key, migration in self.disk_migrations.items()~2 {lead}
Add external dependencies now that the internal ones have been resolved.

## MigrationLoader.build_graph#for:key, migration in self.replacements.items() {lead}
Carry out replacements where possible.

## MigrationLoader.build_graph#for:key, migration in self.replacements.items()/assign:applied_statuses {lead}
Get applied status of each of this migration's replacement targets.

## MigrationLoader.build_graph#for:key, migration in self.replacements.items()/if:all(applied_statuses) {lead}
Ensure the replacing migration is only marked as applied if all of
its replacement targets are.

## MigrationLoader.build_graph#for:key, migration in self.replacements.items()/if:all(applied_statuses) or (not any(applied_statuses)) {lead}
A replacing migration can be used if either all or none of its
replacement targets have been applied.

## MigrationLoader.build_graph#for:key, migration in self.replacements.items()/if:all(applied_statuses) or (not any(applied_statuses))/else/call:self.graph.remove_replacement_node {lead}
This replacing migration cannot be used because it is partially applied.
Remove it from the graph and remap dependencies to it (#25945).

## MigrationLoader.build_graph#try {lead}
Ensure the graph is consistent.

## MigrationLoader.build_graph#try/except:NodeNotFoundError/assign:reverse_replacements {lead}
Check if the missing node could have been replaced by any squash
migration but wasn't because the squash migration was partially
applied before. In that case raise a more understandable exception
(#23556).
Get reverse replacements.

## MigrationLoader.build_graph#try/except:NodeNotFoundError/if:exc.node in reverse_replacements {lead}
Try to reraise exception with more detail.

## MigrationLoader.check_consistent_history {doc}

        Raise InconsistentMigrationHistory if any applied migrations have
        unapplied dependencies.
        

## MigrationLoader.check_consistent_history#for:migration in applied/if:migration not in self.graph.nodes {lead}
If the migration is unknown, skip it.

## MigrationLoader.check_consistent_history#for:migration in applied/for:parent in self.graph.node_map[migration].parents/if:parent not in applied/if:parent in self.replacements {lead}
Skip unapplied squashed migrations that have all of their
`replaces` applied.

## MigrationLoader.detect_conflicts {doc}

        Looks through the loaded graph and detects any conflicts - apps
        with more than one leaf migration. Returns a dict of the app labels
        that conflict with the migration names that conflict.
        

## MigrationLoader.project_state {doc}

        Returns a ProjectState object representing the most recent state
        that the migrations we loaded represent.

        See graph.make_state for the meaning of "nodes" and "at_end"
        
