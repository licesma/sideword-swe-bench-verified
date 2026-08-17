---
style: plain
---

## MigrationExecutor {doc}

    End-to-end migration execution - load migrations and run them up or down
    to a specified set of targets.
    

## MigrationExecutor.migration_plan {doc}

        Given a set of targets, return a list of (Migration instance, backwards?).
        

## MigrationExecutor.migration_plan#for:target in targets/if:target[1] is None {lead}
If the target is (app_label, None), that means unmigrate everything

## MigrationExecutor.migration_plan#for:target in targets/if:target[1] is None/elif:target in applied {lead}
If the migration is already applied, do backwards mode,
otherwise do forwards mode.

## MigrationExecutor.migration_plan#for:target in targets/if:target[1] is None/elif:target in applied/if:self.loader.replace_migrations and target not in self.loader.graph.node_map {lead}
If the target is missing, it's likely a replaced migration.
Reload the graph without replacements.

## MigrationExecutor.migration_plan#for:target in targets/if:target[1] is None/elif:target in applied/assign:next_in_app {lead}
Don't migrate backwards all the way to the target node (that
may roll back dependencies in other apps that don't need to
be rolled back); instead roll back through target's immediate
child(ren) in the same app, and no further.

## MigrationExecutor._create_project_state {doc}

        Create a project state including all the applications without
        migrations and applied migrations if with_applied_migrations=True.
        

## MigrationExecutor._create_project_state#if:with_applied_migrations/assign:full_plan {lead}
Create the forwards plan Django would follow on an empty database

## MigrationExecutor.migrate {doc}

        Migrate the database up to the given targets.

        Django first needs to create all project states before a migration is
        (un)applied and in a second step run all the database operations.
        

## MigrationExecutor.migrate#call:self.recorder.ensure_schema {lead}
The django_migrations table must be present to record applied
migrations.

## MigrationExecutor.migrate#assign:full_plan {lead}
Create the forwards plan Django would follow on an empty database

## MigrationExecutor.migrate#if:not plan/if:state is None/assign:state {lead}
The resulting state should include applied migrations.

## MigrationExecutor.migrate#if:not plan/elif:all_forwards == all_backwards/raise:InvalidMigrationPlan {lead}
This should only happen if there's a mixed plan

## MigrationExecutor.migrate#if:not plan/elif:all_forwards/if:state is None/assign:state {lead}
The resulting state should still include applied migrations.

## MigrationExecutor.migrate#if:not plan/else/assign:state {lead}
No need to check for `elif all_backwards` here, as that condition
would always evaluate to true.

## MigrationExecutor._migrate_all_forwards {doc}

        Take a list of 2-tuples of the form (migration instance, False) and
        apply them in the order they occur in the full_plan.
        

## MigrationExecutor._migrate_all_forwards#for:migration, _ in full_plan/if:not migrations_to_run/break {lead}
We remove every migration that we applied from these sets so
that we can bail out once the last migration has been applied
and don't always run until the very end of the migration
process.

## MigrationExecutor._migrate_all_forwards#for:migration, _ in full_plan/if:migration in migrations_to_run/if:'apps' not in state.__dict__/expr:state.apps {trail}
Render all -- performance critical

## MigrationExecutor._migrate_all_backwards {doc}

        Take a list of 2-tuples of the form (migration instance, True) and
        unapply them in reverse order they occur in the full_plan.

        Since unapplying a migration requires the project state prior to that
        migration, Django will compute the migration states before each of them
        in a first run over the plan and then unapply them in a second run over
        the plan.
        

## MigrationExecutor._migrate_all_backwards#assign:states {lead}
Holds all migration states prior to the migrations being unapplied

## MigrationExecutor._migrate_all_backwards#for:migration, _ in full_plan/if:not migrations_to_run/break {lead}
We remove every migration that we applied from this set so
that we can bail out once the last migration has been applied
and don't always run until the very end of the migration
process.

## MigrationExecutor._migrate_all_backwards#for:migration, _ in full_plan/if:migration in migrations_to_run/if:'apps' not in state.__dict__/expr:state.apps {trail}
Render all -- performance critical

## MigrationExecutor._migrate_all_backwards#for:migration, _ in full_plan/if:migration in migrations_to_run/assign:states[migration] {lead}
The state before this migration

## MigrationExecutor._migrate_all_backwards#for:migration, _ in full_plan/if:migration in migrations_to_run/assign:state {lead}
The old state keeps as-is, we continue with the new state

## MigrationExecutor._migrate_all_backwards#for:migration, _ in full_plan/if:migration in migrations_to_run/elif:migration in applied_migrations/call:migration.mutate_state {lead}
Only mutate the state if the migration is actually applied
to make sure the resulting state doesn't include changes
from unrelated migrations.

## MigrationExecutor._migrate_all_backwards#assign:last_unapplied_migration {lead}
Generate the post migration state by starting from the state before
the last migration is unapplied and mutating it to include all the
remaining applied migrations.

## MigrationExecutor.apply_migration {doc}
Run a migration forwards.

## MigrationExecutor.apply_migration#if:not fake/if:fake_initial/assign:applied, state {lead}
Test to see if this is an already-applied initial migration

## MigrationExecutor.apply_migration#if:not fake/if:not fake/with:self.connection.schema_editor(atomic=migration.atomic) {lead}
Alright, do it normally

## MigrationExecutor.apply_migration#if:self.progress_callback~2 {lead}
Report progress

## MigrationExecutor.record_migration#if:migration.replaces {lead}
For replacement migrations, record individual statuses

## MigrationExecutor.unapply_migration {doc}
Run a migration backwards.

## MigrationExecutor.unapply_migration#if:migration.replaces {lead}
For replacement migrations, also record individual statuses.

## MigrationExecutor.unapply_migration#if:self.progress_callback~2 {lead}
Report progress

## MigrationExecutor.check_replacements {doc}

        Mark replacement migrations applied if their replaced set all are.

        Do this unconditionally on every migrate, rather than just when
        migrations are applied or unapplied, to correctly handle the case
        when a new squash migration is pushed to a deployment that already had
        all its replaced migrations applied. In this case no new migration will
        be applied, but the applied state of the squashed migration must be
        maintained.
        

## MigrationExecutor.detect_soft_applied {doc}

        Test whether a migration has been implicitly applied - that the
        tables or columns it would create exist. This is intended only for use
        on initial migrations (as it only looks for CreateModel and AddField).
        

## MigrationExecutor.detect_soft_applied.should_skip_detecting_model {doc}

            No need to detect tables for proxy models, unmanaged models, or
            models that can't be migrated on the current database.
            

## MigrationExecutor.detect_soft_applied#if:migration.initial is None/if:any(app == migration.app_label for app, name in migration.dependencies) {lead}
Bail if the migration isn't the first one in its app

## MigrationExecutor.detect_soft_applied#if:migration.initial is None/elif:migration.initial is False/return {lead}
Bail if it's NOT an initial migration

## MigrationExecutor.detect_soft_applied#for:operation in migration.operations {lead}
Make sure all create model and add field operations are done

## MigrationExecutor.detect_soft_applied#for:operation in migration.operations/if:isinstance(operation, migrations.CreateModel)/if:model._meta.swapped/assign:model {lead}
We have to fetch the model to test with from the
main app cache, as it's not a direct dependency.

## MigrationExecutor.detect_soft_applied#for:operation in migration.operations/if:isinstance(operation, migrations.CreateModel)/elif:isinstance(operation, migrations.AddField)/if:model._meta.swapped/assign:model {lead}
We have to fetch the model to test with from the
main app cache, as it's not a direct dependency.

## MigrationExecutor.detect_soft_applied#for:operation in migration.operations/if:isinstance(operation, migrations.CreateModel)/elif:isinstance(operation, migrations.AddField)/if:field.many_to_many {lead}
Handle implicit many-to-many tables created by AddField.

## MigrationExecutor.detect_soft_applied#return {lead}
If we get this far and we found at least one CreateModel or AddField migration,
the migration is considered implicitly applied.
