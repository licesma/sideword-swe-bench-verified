---
style: plain
---

## Command.handle#for:app_config in apps.get_app_configs() {lead}
Import the 'management' module within each installed app, to register
dispatcher events.

## Command.handle#assign:connection {lead}
Get the database we're operating from

## Command.handle#call:connection.prepare_database {lead}
Hook for backends needing any database preparation

## Command.handle#assign:executor {lead}
Work out which apps have migrations and which do not

## Command.handle#call:executor.loader.check_consistent_history {lead}
Raise an error if any migrations are applied before their dependencies.

## Command.handle#assign:conflicts {lead}
Before anything else, see if there's conflicting apps and drop out
hard if there are any

## Command.handle#assign:run_syncdb~1 {lead}
If they supplied command line arguments, work out what they mean.

## Command.handle#if:options['app_label']/assign:app_label {lead}
Validate app_label.

## Command.handle#if:options['app_label'] and options['migration_name']/if:migration_name == "zero"/else/if:target not in executor.loader.graph.nodes and target in executor.loader.replacements {lead}
Partially applied squashed migrations are not included in the
graph, use the last replacement instead.

## Command.handle#assign:run_syncdb~2 {lead}
At this point, ignore run_syncdb if there aren't any apps to sync.

## Command.handle#if:self.verbosity >= 1~1 {lead}
Print some useful info

## Command.handle#if:run_syncdb {lead}
Run the syncdb phase.

## Command.handle#if:self.verbosity >= 1~2 {lead}
Migrate!

## Command.handle#if:not plan/if:self.verbosity >= 1/assign:autodetector {lead}
If there's changes that aren't in migrations yet, tell them how to fix it.

## Command.handle#call:post_migrate_state.clear_delayed_apps_cache {lead}
post_migrate signals have access to all models. Ensure that all models
are reloaded in case any are delayed.

## Command.handle#with:post_migrate_apps.bulk_update() {lead}
Re-render models of real apps to include relationships now that
we've got a final state. This wouldn't be necessary if real apps
models were rendered with relationships in the first place.

## Command.handle#call:emit_post_migrate_signal {lead}
Send the post_migrate signal, so individual apps can do whatever they need
to do at this point.

## Command.sync_apps {doc}
Run the old syncdb-style operation on a list of app_labels.

## Command.sync_apps#assign:all_models {lead}
Build the manifest of apps and models that are to be synchronized.

## Command.sync_apps#if:self.verbosity >= 1 {lead}
Create the tables for each model

## Command.sync_apps#with:connection.schema_editor()/for:app_name, model_list in manifest.items()/for:model in model_list/if:not model._meta.can_migrate(connection) {lead}
Never install unmanaged models, etc.

## Command.sync_apps#with:connection.schema_editor()/if:self.verbosity >= 1 {lead}
Deferred SQL is executed when exiting the editor's context.

## Command.describe_operation {doc}
Return a string that describes a migration operation for --plan.
