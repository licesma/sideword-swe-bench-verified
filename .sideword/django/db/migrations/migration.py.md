---
style: plain
---

## Migration {doc}

    The base class for all migrations.

    Migration files will import this from django.db.migrations.Migration
    and subclass it as a class called Migration. It will have one or more
    of the following attributes:

     - operations: A list of Operation instances, probably from django.db.migrations.operations
     - dependencies: A list of tuples of (app_path, migration_name)
     - run_before: A list of tuples of (app_path, migration_name)
     - replaces: A list of migration_names

    Note that all migrations come out of migrations and into the Loader or
    Graph as instances, having been initialized with their app label and name.
    

## Migration.operations {lead}
Operations to apply during this migration, in order.

## Migration.dependencies {lead}
Other migrations that should be run before this migration.
Should be a list of (app, migration_name).

## Migration.run_before {lead}
Other migrations that should be run after this one (i.e. have
this migration added to their dependencies). Useful to make third-party
apps' migrations run after your AUTH_USER replacement, for example.

## Migration.replaces {lead}
Migration names in this app that this migration replaces. If this is
non-empty, this migration will only be applied if all these migrations
are not applied.

## Migration.initial {lead}
Is this an initial migration? Initial migrations are skipped on
--fake-initial if the table or fields already exist. If None, check if
the migration has any dependencies to determine if there are dependencies
to tell if db introspection needs to be done. If True, always perform
introspection. If False, never perform introspection.

## Migration.atomic {lead}
Whether to wrap the whole migration in a transaction. Only has an effect
on database backends which support transactional DDL.

## Migration.__init__#assign:self.operations {lead}
Copy dependencies & other attrs as we might mutate them at runtime

## Migration.mutate_state {doc}

        Take a ProjectState and return a new one with the migration's
        operations applied to it. Preserve the original object state by
        default and return a mutated state from a copy.
        

## Migration.apply {doc}

        Take a project_state representing all migrations prior to this one
        and a schema_editor for a live database and apply the migration
        in a forwards order.

        Return the resulting project state for efficient reuse by following
        Migrations.
        

## Migration.apply#for:operation in self.operations/if:collect_sql {lead}
If this operation cannot be represented as SQL, place a comment
there instead

## Migration.apply#for:operation in self.operations/assign:old_state {lead}
Save the state before the operation has run

## Migration.apply#for:operation in self.operations/assign:atomic_operation {lead}
Run the operation

## Migration.apply#for:operation in self.operations/if:not schema_editor.atomic_migration and atomic_operation/with:atomic(schema_editor.connection.alias) {lead}
Force a transaction on a non-transactional-DDL backend or an
atomic operation inside a non-atomic migration.

## Migration.apply#for:operation in self.operations/if:not schema_editor.atomic_migration and atomic_operation/else/call:operation.database_forwards {lead}
Normal behaviour

## Migration.unapply {doc}

        Take a project_state representing all migrations prior to this one
        and a schema_editor for a live database and apply the migration
        in a reverse order.

        The backwards migration process consists of two phases:

        1. The intermediate states from right before the first until right
           after the last operation inside this migration are preserved.
        2. The operations are applied in reverse order using the states
           recorded in step 1.
        

## Migration.unapply#assign:to_run {lead}
Construct all the intermediate states we need for a reverse migration

## Migration.unapply#for:operation in self.operations {lead}
Phase 1

## Migration.unapply#for:operation in self.operations/if:not operation.reversible {lead}
If it's irreversible, error out

## Migration.unapply#for:operation in self.operations/assign:new_state {lead}
Preserve new state from previous run to not tamper the same state
over all operations

## Migration.unapply#for:operation, to_state, from_state in to_run {lead}
Phase 2

## Migration.unapply#for:operation, to_state, from_state in to_run/if:not schema_editor.atomic_migration and atomic_operation/with:atomic(schema_editor.connection.alias) {lead}
Force a transaction on a non-transactional-DDL backend or an
atomic operation inside a non-atomic migration.

## Migration.unapply#for:operation, to_state, from_state in to_run/if:not schema_editor.atomic_migration and atomic_operation/else/call:operation.database_backwards {lead}
Normal behaviour

## Migration.suggest_name {doc}

        Suggest a name for the operations this migration might represent. Names
        are not guaranteed to be unique, but put some effort into the fallback
        name to avoid VCS conflicts if possible.
        

## SwappableTuple {doc}

    Subclass of tuple so Django can tell this was originally a swappable
    dependency when it reads the migration file.
    

## swappable_dependency {doc}
Turn a setting value into a dependency.
