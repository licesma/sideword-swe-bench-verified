---
style: plain
---

## Command.handle#try {lead}
Validate app_label.

## Command.handle#assign:loader {lead}
Load the current graph state, check the app and migration they asked for exists

## Command.handle#assign:migrations_to_squash {lead}
Work out the list of predecessor migrations

## Command.handle#if:self.verbosity > 0 or self.interactive {lead}
Tell them what we're doing and optionally ask if we should proceed

## Command.handle#assign:operations {lead}
Load the operations from all those migrations and concat together,
along with collecting external dependencies and detecting
double-squashing

## Command.handle#assign:first_migration {lead}
We need to take all dependencies from the first migration in the list
as it may be 0002 depending on 0001

## Command.handle#assign:replaces {lead}
Work out the value of replaces (any squashed ones we're re-squashing)
need to feed their replaces into ours

## Command.handle#assign:subclass {lead}
Make a new migration with those operations

## Command.handle#if:start_migration_name~2/if:squashed_name/assign:prefix, _ {lead}
Use the name from --squashed-name.

## Command.handle#if:start_migration_name~2/if:squashed_name/else/assign:name {lead}
Generate a name.

## Command.handle#assign:writer {lead}
Write out the new migration file
