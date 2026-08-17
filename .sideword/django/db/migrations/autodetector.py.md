---
style: plain
---

## MigrationAutodetector {doc}

    Take a pair of ProjectStates and compare them to see what the first would
    need doing to make it match the second (the second usually being the
    project's current state).

    Note that this naturally operates on entire projects at a time,
    as it's likely that changes interact (for example, you can't
    add a ForeignKey without having a migration to add the table it
    depends on first). A user interface may offer single-app usage
    if it wishes, with the caveat that it may not always be possible.
    

## MigrationAutodetector.changes {doc}

        Main entry point to produce a list of applicable changes.
        Take a graph to base names on and an optional set of apps
        to try and restrict to (restriction is not guaranteed)
        

## MigrationAutodetector.deep_deconstruct {doc}

        Recursive deconstruction for a field and its arguments.
        Used for full comparison for rename/alter; sometimes a single-level
        deconstruction will not compare correctly.
        

## MigrationAutodetector.deep_deconstruct#if:isinstance(obj, list)/elif:isinstance(obj, type)/return {lead}
If this is a type that implements 'deconstruct' as an instance method,
avoid treating this as being deconstructible itself - see #22951

## MigrationAutodetector.deep_deconstruct#if:isinstance(obj, list)/elif:hasattr(obj, 'deconstruct')/if:isinstance(obj, models.Field)/assign:deconstructed {lead}
we have a field which also returns a name

## MigrationAutodetector.only_relation_agnostic_fields {doc}

        Return a definition of the fields that ignores field names and
        what related fields actually relate to. Used for detecting renames (as
        the related fields change during renames).
        

## MigrationAutodetector._detect_changes {doc}

        Return a dict of migration plans which will achieve the
        change from from_state to to_state. The dict has app labels
        as keys and a list of migrations as values.

        The resulting migrations aren't specially named, but the names
        do matter for dependencies inside the set.

        convert_apps is the list of apps to convert to use migrations
        (i.e. to make initial migrations for, in the usual case)

        graph is an optional argument that, if provided, can help improve
        dependency generation and avoid potential circular dependencies.
        

## MigrationAutodetector.generated_operations {lead}
The first phase is generating all the operations for each app
and gathering them into a big per-app list.
Then go through that list, order it, and split into migrations to
resolve dependencies caused by M2Ms and FKs.

## MigrationAutodetector.old_model_keys {lead}
Prepare some old/new state and model lists, separating
proxy models and ignoring unmigrated apps.

## MigrationAutodetector._detect_changes#call:self.generate_renamed_models {lead}
Renames have to come first

## MigrationAutodetector._detect_changes#call:self._prepare_field_lists {lead}
Prepare lists of fields and generate through model map

## MigrationAutodetector._detect_changes#call:self.generate_deleted_models {lead}
Generate non-rename model operations

## MigrationAutodetector._detect_changes#call:self.create_altered_indexes {lead}
Create the altered indexes and store them in self.altered_indexes.
This avoids the same computation in generate_removed_indexes()
and generate_added_indexes().

## MigrationAutodetector._detect_changes#call:self.generate_removed_constraints {lead}
Generate index removal operations before field is removed

## MigrationAutodetector._detect_changes#call:self.generate_renamed_fields {lead}
Generate field operations

## MigrationAutodetector._prepare_field_lists {doc}

        Prepare field lists and a list of the fields that used through models
        in the old state so dependencies can be made from the through model
        deletion to the field that uses it.
        

## MigrationAutodetector._generate_through_model_map {doc}
Through model map generation.

## MigrationAutodetector._resolve_dependency {doc}

        Return the resolved dependency and a boolean denoting whether or not
        it was swappable.
        

## MigrationAutodetector._build_migration_list {doc}

        Chop the lists of operations up into migrations with dependencies on
        each other. Do this by going through an app's list of operations until
        one is found that has an outgoing dependency that isn't in another
        app's migration yet (hasn't been chopped off its list). Then chop off
        the operations before it into a migration and move onto the next app.
        If the loops completes without doing anything, there's a circular
        dependency (which _should_ be impossible as the operations are
        all split at this point so they can't depend and be depended on).
        

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations) {lead}
On every iteration, we step through all the apps and see if there
is a completed set of operations.
If we find that a subset of the operations are complete we can
try to chop it off from the rest and continue, but we only
do this if we've already been through the list once before
without any chopping and nothing has changed.

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations)/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/assign:original_dep {lead}
Temporarily resolve the swappable dependency to
prevent circular references. While keeping the
dependency checks on the resolved model, add the
swappable dependencies.

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations)/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label/for:other_operation in self.generated_operations.get(dep[0], []) {lead}
External app dependency. See if it's not yet
satisfied.

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations)/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label/if:not deps_satisfied/else/if:is_swappable_dep/else/if:chop_mode {lead}
If we can't find the other app, we add a first/last dependency,
but only if we've already been through once and checked everything

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations)/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label/if:not deps_satisfied/else/if:is_swappable_dep/else/if:chop_mode/if:graph and graph.leaf_nodes(dep[0]) {lead}
If the app already exists, we add a dependency on the last migration,
as we don't know which migration contains the target field.
If it's not yet migrated or has no migrations, we use __first__

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations)/if:dependencies or chopped {lead}
Make a migration! Well, only if there's stuff to put in it

## MigrationAutodetector._sort_migrations {doc}

        Reorder to make things possible. Reordering may be needed so FKs work
        nicely inside the same app.
        

## MigrationAutodetector._sort_migrations#for:app_label, ops in sorted(self.generated_operations.items())/assign:dependency_graph {lead}
construct a dependency graph for intra-app dependencies

## MigrationAutodetector._sort_migrations#for:app_label, ops in sorted(self.generated_operations.items())/for:op in ops/for:dep in op._auto_deps/assign:dep {lead}
Resolve intra-app dependencies to handle circular
references involving a swappable model.

## MigrationAutodetector._sort_migrations#for:app_label, ops in sorted(self.generated_operations.items())/assign:self.generated_operations[app_label] {lead}
we use a stable sort for deterministic tests & general behavior

## MigrationAutodetector._optimize_migrations#for:app_label, migrations in self.migrations.items()~1 {lead}
Add in internal dependencies among the migrations

## MigrationAutodetector._optimize_migrations#for:migrations in self.migrations.values() {lead}
De-dupe dependencies

## MigrationAutodetector._optimize_migrations#for:app_label, migrations in self.migrations.items()~2 {lead}
Optimize migrations

## MigrationAutodetector.check_dependency {doc}

        Return True if the given operation depends on the given dependency,
        False otherwise.
        

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True {lead}
Created model

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is not None and dependency[3] is True {lead}
Created field

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is not None and dependency[3] is False {lead}
Removed field

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is None and dependency[3] is False {lead}
Removed model

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is not None and dependency[3] == "alter" {lead}
Field being altered

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is not None and dependency[3] == "order_wrt_unset" {lead}
order_with_respect_to being unset for a field

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/elif:dependency[2] is not None and dependency[3] == "foo_together_change" {lead}
Field is removed and part of an index/unique_together

## MigrationAutodetector.check_dependency#if:dependency[2] is None and dependency[3] is True/else {lead}
Unknown dependency. Raise an error.

## MigrationAutodetector.add_operation#assign:operation._auto_deps {lead}
Dependencies are (app_label, model_name, field_name, create/delete as True/False)

## MigrationAutodetector.swappable_first_key {doc}

        Place potential swappable models first in lists of created models (only
        real way to solve #22783).
        

## MigrationAutodetector.generate_renamed_models {doc}

        Find any renamed models, generate the operations for them, and remove
        the old entry from the model lists. Must be run before other
        model-level generation.
        

## MigrationAutodetector.generate_created_models {doc}

        Find all new models (both managed and unmanaged) and make create
        operations for them as well as separate operations to create any
        foreign key or M2M relationships (these are optimized later, if
        possible).

        Defer any model options that refer to collections of fields that might
        be deferred (e.g. unique_together, index_together).
        

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:related_fields {lead}
Gather related fields

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:indexes {lead}
Are there indexes/unique|index_together to defer?

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:dependencies {lead}
Depend on the deletion of any possible proxy version of us

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:base in model_state.bases {lead}
Depend on all bases

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:base in model_state.bases/if:isinstance(base, str) and "." in base/assign:old_base_model_state {lead}
Depend on the removal of base fields if the new model has
a field with the same name.

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:primary_key_rel {lead}
Depend on the other end of the primary key if it's a relation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/call:self.add_operation {lead}
Generate creation operation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:not model_state.options.get('managed', True) {lead}
Don't add operations which modify the database for unmanaged models

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items()) {lead}
Generate operations for each related field

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items())/call:dependencies.append {lead}
Depend on our own model being created

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items())/call:self.add_operation {lead}
Make operation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:order_with_respect_to {lead}
Generate other opns

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:relations {lead}
Fix relationships if the model changed from a proxy model to a
concrete model.

## MigrationAutodetector.generate_created_proxies {doc}

        Make CreateModel statements for proxy models. Use the same statements
        as that way there's less code duplication, but for proxy models it's
        safe to skip all the pointless field stuff and chuck out an operation.
        

## MigrationAutodetector.generate_created_proxies#for:app_label, model_name in sorted(added)/assign:dependencies {lead}
Depend on the deletion of any possible non-proxy version of us

## MigrationAutodetector.generate_created_proxies#for:app_label, model_name in sorted(added)/for:base in model_state.bases {lead}
Depend on all bases

## MigrationAutodetector.generate_created_proxies#for:app_label, model_name in sorted(added)/call:self.add_operation {lead}
Generate creation operation

## MigrationAutodetector.generate_created_proxies#for:app_label, model_name in sorted(added)/call:self.add_operation/arg:dependencies {lead}
Depend on the deletion of any possible non-proxy version of us

## MigrationAutodetector.generate_deleted_models {doc}

        Find all deleted models (managed and unmanaged) and make delete
        operations for them as well as separate operations to delete any
        foreign key or M2M relationships (these are optimized later, if
        possible).

        Also bring forward removal of any model options that refer to
        collections of fields - the inverse of generate_created_models().
        

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:related_fields {lead}
Gather related fields

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:unique_together {lead}
Generate option removal first

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/for:name in sorted(related_fields)~1 {lead}
Then remove each related field

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:dependencies {lead}
Finally, remove the model.
This depends on both the removal/alteration of all incoming fields
and the removal of all its own related fields, and if it's
a through model the field that references it.

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:through_user {lead}
We're referenced in another field's through=

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/call:self.add_operation {lead}
Finally, make the operation, deduping any dependencies

## MigrationAutodetector.generate_deleted_proxies {doc}
Make DeleteModel options for proxy models.

## MigrationAutodetector.generate_renamed_fields {doc}
Work out renamed fields.

## MigrationAutodetector.generate_renamed_fields#for:app_label, model_name, field_name in sorted(self.new_field_keys - self.old_field_keys)/assign:field_dec {lead}
Scan to see if this is actually a rename!

## MigrationAutodetector.generate_renamed_fields#for:app_label, model_name, field_name in sorted(self.new_field_keys - self.old_field_keys)/for:rem_app_label, rem_model_name, rem_field_name in sorted(self.old_field_keys - self.new_field_keys)/if:rem_app_label == app_label and rem_model_name == model_name/assign:old_db_column {post}
Was the field renamed and db_column equal to the
old field's column added?

## MigrationAutodetector.generate_renamed_fields#for:app_label, model_name, field_name in sorted(self.new_field_keys - self.old_field_keys)/for:rem_app_label, rem_model_name, rem_field_name in sorted(self.old_field_keys - self.new_field_keys)/if:rem_app_label == app_label and rem_model_name == model_name/if:old_field_dec == field_dec or ( old_field_dec[0:2] == field_dec[0:2] and dict(old_field_dec[2], db_column=old_db_column) == field_dec[2])/if:self.questioner.ask_rename(model_name, rem_field_name, field_name, field)/if:old_field.db_column != field.db_column {lead}
A db_column mismatch requires a prior noop
AlterField for the subsequent RenameField to be a
noop on attempts at preserving the old name.

## MigrationAutodetector.generate_added_fields {doc}
Make AddField operations.

## MigrationAutodetector._generate_added_field#assign:dependencies {lead}
Fields that are foreignkeys/m2ms depend on stuff

## MigrationAutodetector._generate_added_field#assign:time_fields {lead}
You can't just add NOT NULL fields with no default or fields
which don't allow empty strings as default.

## MigrationAutodetector.generate_removed_fields {doc}
Make RemoveField operations.

## MigrationAutodetector._generate_removed_field#call:self.add_operation/arg:dependencies {lead}
We might need to depend on the removal of an
order_with_respect_to or index/unique_together operation;
this is safely ignored if there isn't one

## MigrationAutodetector.generate_altered_fields {doc}

        Make AlterField operations, or possibly RemovedField/AddField if alter
        isn't possible.
        

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/assign:old_model_name {lead}
Did the field change?

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:hasattr(new_field, "remote_field") and getattr(new_field.remote_field, "model", None) {lead}
Implement any model renames on relations; these are handled by RenameModel
so we need to exclude them from the comparison

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:hasattr(new_field, "remote_field") and getattr(new_field.remote_field, "model", None)/assign:remote_field_name {lead}
Handle ForeignKey which can only have a single to_field.

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:hasattr(new_field, "remote_field") and getattr(new_field.remote_field, "model", None)/if:remote_field_name/if:to_field_rename_key in self.renamed_fields/assign:new_field.remote_field.model {lead}
Repoint both model and field name because to_field
inclusion in ForeignKey.deconstruct() is based on
both.

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:hasattr(new_field, "remote_field") and getattr(new_field.remote_field, "model", None)/assign:from_fields {lead}
Handle ForeignObjects which can have multiple from_fields/to_fields.

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:old_field_dec != new_field_dec and old_field_name == field_name {lead}
If the field was confirmed to be renamed it means that only
db_column was allowed to change which generate_renamed_fields()
already accounts for by adding an AlterField operation.

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:old_field_dec != new_field_dec and old_field_name == field_name/if:both_m2m or neither_m2m/assign:preserve_default {lead}
Either both fields are m2m or neither is

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys & self.new_field_keys)/if:old_field_dec != new_field_dec and old_field_name == field_name/if:both_m2m or neither_m2m/else/call:self._generate_removed_field {lead}
We cannot alter between m2m and concrete fields

## MigrationAutodetector._get_dependencies_for_foreign_key#assign:swappable_setting {lead}
Account for FKs to swappable models

## MigrationAutodetector._generate_altered_foo_together#for:app_label, model_name in sorted(self.kept_model_keys)/assign:old_value~1 {lead}
We run the old version through the field renames to account for those

## MigrationAutodetector.generate_altered_options {doc}

        Work out if any non-schema-affecting options have changed and make an
        operation to represent them in state changes (in case Python code in
        migrations needs them).
        

## MigrationAutodetector.generate_altered_options#assign:models_to_check/arg:self.old_unmanaged_keys & self.new_model_keys {lead}
unmanaged converted to managed

## MigrationAutodetector.generate_altered_options#assign:models_to_check/arg:self.old_model_keys & self.new_unmanaged_keys {lead}
managed converted to unmanaged

## MigrationAutodetector.generate_altered_order_with_respect_to#for:app_label, model_name in sorted(self.kept_model_keys)/if:old_model_state.options.get("order_with_respect_to") != new_model_state.options.get("order_with_respect_to")/assign:dependencies {lead}
Make sure it comes second if we're adding
(removal dependency is part of RemoveField)

## MigrationAutodetector.generate_altered_order_with_respect_to#for:app_label, model_name in sorted(self.kept_model_keys)/if:old_model_state.options.get("order_with_respect_to") != new_model_state.options.get("order_with_respect_to")/call:self.add_operation {lead}
Actually generate the operation

## MigrationAutodetector.arrange_for_graph {doc}

        Take a result from changes() and a MigrationGraph, and fix the names
        and dependencies of the changes so they extend the graph from the leaf
        nodes for each app.
        

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in list(changes.items())/assign:app_leaf {lead}
Find the app label's current leaf node

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in list(changes.items())/if:app_leaf is None and not self.questioner.ask_initial(app_label) {lead}
Do they want an initial migration for this app?

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in list(changes.items())/if:app_leaf is None and not self.questioner.ask_initial(app_label)/for:migration in migrations {lead}
They don't.

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in list(changes.items())/if:app_leaf is None {lead}
Work out the next number in the sequence

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in list(changes.items())/for:i, migration in enumerate(migrations) {lead}
Name each migration

## MigrationAutodetector.arrange_for_graph#for:migrations in changes.values() {lead}
Now fix dependencies

## MigrationAutodetector._trim_to_apps {doc}

        Take changes from arrange_for_graph() and set of app labels, and return
        a modified set of changes which trims out as many migrations that are
        not in app_labels as possible. Note that some other migrations may
        still be present as they may be required dependencies.
        

## MigrationAutodetector._trim_to_apps#assign:app_dependencies {lead}
Gather other app dependencies in a first pass

## MigrationAutodetector._trim_to_apps#assign:old_required_apps {lead}
Keep resolving till there's no change

## MigrationAutodetector._trim_to_apps#for:app_label in list(changes) {lead}
Remove all migrations that aren't needed

## MigrationAutodetector.parse_number {doc}

        Given a migration name, try to extract a number from the beginning of
        it. For a squashed migration such as '0001_squashed_0004…', return the
        second number. If no number is found, return None.
        
