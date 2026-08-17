---
style: plain
---

## MigrationAutodetector {doc}

    Takes a pair of ProjectStates, and compares them to see what the
    first would need doing to make it match the second (the second
    usually being the project's current state).

    Note that this naturally operates on entire projects at a time,
    as it's likely that changes interact (for example, you can't
    add a ForeignKey without having a migration to add the table it
    depends on first). A user interface may offer single-app usage
    if it wishes, with the caveat that it may not always be possible.
    

## MigrationAutodetector.changes {doc}

        Main entry point to produce a list of applicable changes.
        Takes a graph to base names on and an optional set of apps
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
        what related fields actually relate to.
        Used for detecting renames (as, of course, the related fields
        change during renames)
        

## MigrationAutodetector._detect_changes {doc}

        Returns a dict of migration plans which will achieve the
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
We'll then go through that list later and order it and split
into migrations to resolve dependencies caused by M2Ms and FKs.

## MigrationAutodetector.old_apps {lead}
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

## MigrationAutodetector._detect_changes#call:self.generate_removed_indexes {lead}
Generate index removal operations before field is removed

## MigrationAutodetector._detect_changes#call:self.generate_renamed_fields {lead}
Generate field operations

## MigrationAutodetector._prepare_field_lists {doc}

        Prepare field lists, and prepare a list of the fields that used
        through models in the old state so we can make dependencies
        from the through model deletion to the field that uses it.
        

## MigrationAutodetector._generate_through_model_map {doc}

        Through model map generation
        

## MigrationAutodetector._build_migration_list {doc}

        We need to chop the lists of operations up into migrations with
        dependencies on each other. We do this by stepping up an app's list of
        operations until we find one that has an outgoing dependency that isn't
        in another app's migration yet (hasn't been chopped off its list). We
        then chop off the operations before it into a migration and move onto
        the next app. If we loop back around without doing anything, there's a
        circular dependency (which _should_ be impossible as the operations are
        all split at this point so they can't depend and be depended on).
        

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys()) {lead}
On every iteration, we step through all the apps and see if there
is a completed set of operations.
If we find that a subset of the operations are complete we can
try to chop it off from the rest and continue, but we only
do this if we've already been through the list once before
without any chopping and nothing has changed.

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys())/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] == "__setting__"/assign:resolved_app_label, resolved_object_name {lead}
We need to temporarily resolve the swappable dependency to prevent
circular references. While keeping the dependency checks on the
resolved model we still add the swappable dependencies.
See #23322

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys())/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label and dep[0] != "__setting__"/for:other_operation in self.generated_operations.get(dep[0], []) {lead}
External app dependency. See if it's not yet
satisfied.

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys())/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label and dep[0] != "__setting__"/if:not deps_satisfied/else/if:is_swappable_dep/else/if:chop_mode {lead}
If we can't find the other app, we add a first/last dependency,
but only if we've already been through once and checked everything

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys())/for:operation in list(self.generated_operations[app_label])/for:dep in operation._auto_deps/if:dep[0] != app_label and dep[0] != "__setting__"/if:not deps_satisfied/else/if:is_swappable_dep/else/if:chop_mode/if:graph and graph.leaf_nodes(dep[0]) {lead}
If the app already exists, we add a dependency on the last migration,
as we don't know which migration contains the target field.
If it's not yet migrated or has no migrations, we use __first__

## MigrationAutodetector._build_migration_list#while:num_ops/for:app_label in sorted(self.generated_operations.keys())/if:dependencies or chopped {lead}
Make a migration! Well, only if there's stuff to put in it

## MigrationAutodetector._sort_migrations {doc}

        Reorder to make things possible. The order we have already isn't bad,
        but we need to pull a few things around so FKs work nicely inside the
        same app
        

## MigrationAutodetector._sort_migrations#for:app_label, ops in sorted(self.generated_operations.items())/assign:dependency_graph {lead}
construct a dependency graph for intra-app dependencies

## MigrationAutodetector._sort_migrations#for:app_label, ops in sorted(self.generated_operations.items())/assign:self.generated_operations[app_label] {lead}
we use a stable sort for deterministic tests & general behavior

## MigrationAutodetector._optimize_migrations#for:app_label, migrations in self.migrations.items()~1 {lead}
Add in internal dependencies among the migrations

## MigrationAutodetector._optimize_migrations#for:app_label, migrations in self.migrations.items()~2 {lead}
De-dupe dependencies

## MigrationAutodetector._optimize_migrations#for:app_label, migrations in self.migrations.items()~3 {lead}
Optimize migrations

## MigrationAutodetector.check_dependency {doc}

        Returns ``True`` if the given operation depends on the given dependency,
        ``False`` otherwise.
        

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

        Sorting key function that places potential swappable models first in
        lists of created models (only real way to solve #22783)
        

## MigrationAutodetector.generate_renamed_models {doc}

        Finds any renamed models, and generates the operations for them,
        and removes the old entry from the model lists.
        Must be run before other model-level generation.
        

## MigrationAutodetector.generate_created_models {doc}

        Find all new models (both managed and unmanaged) and make create
        operations for them as well as separate operations to create any
        foreign key or M2M relationships (we'll optimize these back in later
        if we can).

        We also defer any model options that refer to collections of fields
        that might be deferred (e.g. unique_together, index_together).
        

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:related_fields {lead}
Gather related fields

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:field in model_opts.local_fields/if:field.remote_field/if:getattr(field.remote_field, "through", None) and not field.remote_field.through._meta.auto_created {lead}
through will be none on M2Ms on swapped-out models;
we can treat lack of through as auto_created=True, though.

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:indexes {lead}
Are there indexes/unique|index_together to defer?

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:dependencies {lead}
Depend on the deletion of any possible proxy version of us

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:base in model_state.bases {lead}
Depend on all bases

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:primary_key_rel {lead}
Depend on the other end of the primary key if it's a relation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/call:self.add_operation {lead}
Generate creation operation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:not model_opts.managed {lead}
Don't add operations which modify the database for unmanaged models

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items()) {lead}
Generate operations for each related field

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items())/call:dependencies.append {lead}
Depend on our own model being created

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/for:name, field in sorted(related_fields.items())/call:self.add_operation {lead}
Make operation

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/assign:related_dependencies {lead}
Generate other opns

## MigrationAutodetector.generate_created_models#for:app_label, model_name in all_added_models/if:(app_label, model_name) in self.old_proxy_keys {lead}
Fix relationships if the model changed from a proxy model to a
concrete model.

## MigrationAutodetector.generate_created_proxies {doc}

        Makes CreateModel statements for proxy models.
        We use the same statements as that way there's less code duplication,
        but of course for proxy models we can skip all that pointless field
        stuff and just chuck out an operation.
        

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
        foreign key or M2M relationships (we'll optimize these back in later
        if we can).

        We also bring forward removal of any model options that refer to
        collections of fields - the inverse of generate_created_models().
        

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/if:not model._meta.managed/continue {lead}
Skip here, no need to handle fields for unmanaged models

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:related_fields {lead}
Gather related fields

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/for:field in model._meta.local_fields/if:field.remote_field/if:getattr(field.remote_field, "through", None) and not field.remote_field.through._meta.auto_created {lead}
through will be none on M2Ms on swapped-out models;
we can treat lack of through as auto_created=True, though.

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/assign:unique_together {lead}
Generate option removal first

## MigrationAutodetector.generate_deleted_models#for:app_label, model_name in all_deleted_models/for:name, field in sorted(related_fields.items())~1 {lead}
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

        Makes DeleteModel statements for proxy models.
        

## MigrationAutodetector.generate_renamed_fields {doc}

        Works out renamed fields
        

## MigrationAutodetector.generate_renamed_fields#for:app_label, model_name, field_name in sorted(self.new_field_keys - self.old_field_keys)/assign:field_dec {lead}
Scan to see if this is actually a rename!

## MigrationAutodetector.generate_added_fields {doc}

        Fields that have been added
        

## MigrationAutodetector._generate_added_field#assign:dependencies {lead}
Fields that are foreignkeys/m2ms depend on stuff

## MigrationAutodetector._generate_added_field#assign:preserve_default {lead}
You can't just add NOT NULL fields with no default or fields
which don't allow empty strings as default.

## MigrationAutodetector.generate_removed_fields {doc}

        Fields that have been removed.
        

## MigrationAutodetector._generate_removed_field#call:self.add_operation/arg:dependencies {lead}
We might need to depend on the removal of an
order_with_respect_to or index/unique_together operation;
this is safely ignored if there isn't one

## MigrationAutodetector.generate_altered_fields {doc}

        Fields that have been altered.
        

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys.intersection(self.new_field_keys))/assign:old_model_name {lead}
Did the field change?

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys.intersection(self.new_field_keys))/if:hasattr(new_field, "remote_field") and getattr(new_field.remote_field, "model", None) {lead}
Implement any model renames on relations; these are handled by RenameModel
so we need to exclude them from the comparison

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys.intersection(self.new_field_keys))/if:old_field_dec != new_field_dec/if:both_m2m or neither_m2m/assign:preserve_default {lead}
Either both fields are m2m or neither is

## MigrationAutodetector.generate_altered_fields#for:app_label, model_name, field_name in sorted(self.old_field_keys.intersection(self.new_field_keys))/if:old_field_dec != new_field_dec/if:both_m2m or neither_m2m/else/call:self._generate_removed_field {lead}
We cannot alter between m2m and concrete fields

## MigrationAutodetector._get_dependencies_for_foreign_key#assign:swappable_setting {lead}
Account for FKs to swappable models

## MigrationAutodetector._generate_altered_foo_together#for:app_label, model_name in sorted(self.kept_model_keys)/assign:old_value {lead}
We run the old version through the field renames to account for those

## MigrationAutodetector.generate_altered_options {doc}

        Works out if any non-schema-affecting options have changed and
        makes an operation to represent them in state changes (in case Python
        code in migrations needs them)
        

## MigrationAutodetector.generate_altered_options#assign:models_to_check/arg:set(self.old_unmanaged_keys).intersection(self.new_model_keys) {lead}
unmanaged converted to managed

## MigrationAutodetector.generate_altered_options#assign:models_to_check/arg:set(self.old_model_keys).intersection(self.new_unmanaged_keys) {lead}
managed converted to unmanaged

## MigrationAutodetector.generate_altered_order_with_respect_to#for:app_label, model_name in sorted(self.kept_model_keys)/if:old_model_state.options.get("order_with_respect_to") != new_model_state.options.get("order_with_respect_to")/assign:dependencies {lead}
Make sure it comes second if we're adding
(removal dependency is part of RemoveField)

## MigrationAutodetector.generate_altered_order_with_respect_to#for:app_label, model_name in sorted(self.kept_model_keys)/if:old_model_state.options.get("order_with_respect_to") != new_model_state.options.get("order_with_respect_to")/call:self.add_operation {lead}
Actually generate the operation

## MigrationAutodetector.arrange_for_graph {doc}

        Takes in a result from changes() and a MigrationGraph,
        and fixes the names and dependencies of the changes so they
        extend the graph from the leaf nodes for each app.
        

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

## MigrationAutodetector.arrange_for_graph#for:app_label, migrations in changes.items() {lead}
Now fix dependencies

## MigrationAutodetector._trim_to_apps {doc}

        Takes changes from arrange_for_graph and set of app labels and
        returns a modified set of changes which trims out as many migrations
        that are not in app_labels as possible.
        Note that some other migrations may still be present, as they may be
        required dependencies.
        

## MigrationAutodetector._trim_to_apps#assign:app_dependencies {lead}
Gather other app dependencies in a first pass

## MigrationAutodetector._trim_to_apps#assign:old_required_apps {lead}
Keep resolving till there's no change

## MigrationAutodetector._trim_to_apps#for:app_label in list(changes.keys()) {lead}
Remove all migrations that aren't needed

## MigrationAutodetector.suggest_name {doc}

        Given a set of operations, suggests a name for the migration
        they might represent. Names are not guaranteed to be unique,
        but we put some effort in to the fallback name to avoid VCS conflicts
        if we can.
        

## MigrationAutodetector.parse_number {doc}

        Given a migration name, tries to extract a number from the
        beginning of it. If no number found, returns None.
        
