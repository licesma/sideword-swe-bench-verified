---
style: plain
---

## Command.handle#for:app_config in apps.get_app_configs() {lead}
Import the 'management' module within each installed app, to register
dispatcher events.

## Command.handle#assign:db {lead}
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

## Command.handle#assign:target_app_labels_only {lead}
If they supplied command line arguments, work out what they mean.

## Command.handle#if:self.verbosity >= 1~1 {lead}
Print some useful info

## Command.handle#if:run_syncdb {lead}
Run the syncdb phase.

## Command.handle#if:self.verbosity >= 1~2 {lead}
Migrate!

## Command.handle#if:not plan/if:self.verbosity >= 1/assign:autodetector {lead}
If there's changes that aren't in migrations yet, tell them how to fix it.

## Command.handle#with:post_migrate_apps.bulk_update() {lead}
Re-render models of real apps to include relationships now that
we've got a final state. This wouldn't be necessary if real apps
models were rendered with relationships in the first place.

## Command.handle#call:emit_post_migrate_signal {lead}
Send the post_migrate signal, so individual apps can do whatever they need
to do at this point.

## Command.sync_apps {doc}
Runs the old syncdb-style operation on a list of app_labels.

## Command.sync_apps#try/assign:tables {lead}
Get a list of already installed *models* so that references work right.

## Command.sync_apps#try/assign:all_models {lead}
Build the manifest of apps and models that are to be synchronized

## Command.sync_apps.model_installed#return {lead}
Note that if a model is unmanaged we short-circuit and never try to install it

## Command.sync_apps#try/if:self.verbosity >= 1 {lead}
Create the tables for each model
