---
style: plain
---

## _get_related_models {doc}
Return all models that have a direct relationship to the given model.

## _get_related_models#assign:opts {lead}
Reverse accessors of foreign keys to proxy models are attached to their
concrete proxied model.

## get_related_models_tuples {doc}

    Return a list of typical (app_label, model_name) tuples for all related
    models for the given model.
    

## get_related_models_recursive {doc}

    Return all models that have a direct or indirect relationship
    to the given model.

    Relationships are either defined by explicit relational fields, like
    ForeignKey, ManyToManyField or OneToOneField, or by inheriting from another
    model (a superclass is related to its subclasses, but not vice versa). Note,
    however, that a model inheriting from a concrete model is also related to
    its superclass through the implicit *_ptr OneToOneField on the subclass.
    

## ProjectState {doc}

    Represent the entire project's overall state. This is the item that is
    passed around - do it here rather than at the app level so that cross-app
    FKs/etc. resolve properly.
    

## ProjectState.__init__#if:real_apps is None {lead}
Apps to include from main registry, usually unmigrated ones

## ProjectState._relations {lead}
{remote_model_key: {model_key: {field_name: field}}}

## ProjectState.add_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.remove_model#if:self._relations is not None/for:related_model_key, model_relations in list(self._relations.items()) {lead}
Call list() since _relations can change size during iteration.

## ProjectState.remove_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.remove_model#if:'apps' in self.__dict__/call:self.apps.clear_cache {lead}
Need to do this explicitly since unregister_model() doesn't clear
the cache automatically (#24513)

## ProjectState.rename_model#assign:old_name_lower {lead}
Add a new model.

## ProjectState.rename_model#assign:old_model_tuple {lead}
Repoint all fields pointing to the old model to the new one.

## ProjectState.rename_model#call:self.reload_models {lead}
Reload models related to old model before removing the old model.

## ProjectState.rename_model#call:self.remove_model {lead}
Remove the old model.

## ProjectState.add_field#if:not preserve_default {lead}
If preserve default is off, don't use the default for future state.

## ProjectState.add_field#assign:delay {lead}
Delay rendering of relationships if it's not a relational field.

## ProjectState.remove_field#assign:delay {lead}
Delay rendering of relationships if it's not a relational field.

## ProjectState.alter_field#assign:delay {lead}
TODO: investigate if old relational fields must be reloaded or if
it's sufficient if the new field is (#27737).
Delay rendering of relationships if it's not a relational field and
not referenced by a foreign key.

## ProjectState.rename_field#assign:fields {lead}
Rename the field.

## ProjectState.rename_field#for:field in fields.values()/assign:from_fields {lead}
Fix from_fields to refer to the new field.

## ProjectState.rename_field#assign:options {lead}
Fix index/unique_together to refer to the new field.

## ProjectState.rename_field#assign:delay {lead}
Fix to_fields to refer to the new field.

## ProjectState._find_reload_model#try/else/if:delay {lead}
Get all relations to and from the old model before reloading,
as _meta.apps may change

## ProjectState._find_reload_model#assign:model_state {lead}
Get all outgoing references from the model to be rendered

## ProjectState._find_reload_model#assign:direct_related_models {lead}
Directly related models are the models pointed to by ForeignKeys,
OneToOneFields, and ManyToManyFields.

## ProjectState._find_reload_model#call:related_models.update {lead}
For all direct related models recursively get all related models.

## ProjectState._find_reload_model#call:related_models.add {lead}
Include the model itself

## ProjectState.reload_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.reload_models#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState._reload#with:self.apps.bulk_update() {lead}
Unregister all related models

## ProjectState._reload#for:model_state in self.apps.real_models {lead}
Gather all models states of those models that will be rerendered.
This includes:
1. All related models of unmigrated apps

## ProjectState._reload#for:rel_app_label, rel_model_name in related_models {lead}
2. All related models of migrated apps

## ProjectState._reload#call:self.apps.render_multiple {lead}
Render all models

## ProjectState.update_model_field_relation#if:field_name in self.models[model_key].fields/assert:field_name not in relations_to_remote_model[model_key] {lead}
The assert holds because it's a new relation, or an altered
relation, in which case references have been removed by
alter_field().

## ProjectState.resolve_fields_and_relations#for:model_state in self.models.values() {lead}
Resolve fields.

## ProjectState.resolve_fields_and_relations#assign:self._relations {lead}
Resolve relations.
{remote_model_key: {model_key: {field_name: field}}}

## ProjectState._get_concrete_models_mapping_and_proxy_models#for:model_key, model_state in self.models.items() {lead}
Split models to proxy and concrete models.

## ProjectState._get_concrete_models_mapping_and_proxy_models#for:model_key, model_state in self.models.items()/if:model_state.options.get('proxy')/assign:concrete_models_mapping[model_key] {lead}
Find a concrete model for the proxy.

## ProjectState._find_concrete_model_from_proxy#for:base in model_state.bases/if:not base_state/return {lead}
Concrete model found, stop looking at bases.

## ProjectState.clone {doc}
Return an exact copy of this ProjectState.

## ProjectState.from_apps {doc}
Take an Apps and return a ProjectState matching it.

## AppConfigStub {doc}
Stub of an AppConfig. Only provides a label and a dict of models.

## AppConfigStub.label {lead}
App-label and app-name are not the same thing, so technically passing
in the label here is wrong. In practice, migrations don't care about
the app name, but we need something unique, and the label works fine.

## StateApps {doc}

    Subclass of the global Apps registry class to better handle dynamic model
    additions and removals.
    

## StateApps.real_models {lead}
Any apps in self.real_apps should have all their models included
in the render. We don't use the original model instances as there
are some variables that refer to the Apps object.
FKs/M2Ms from real apps are also not included as they just
mess things up with partial states (due to lack of dependencies)

## StateApps.__init__#assign:app_labels {lead}
Populate the app registry with a stub for each application.

## StateApps._lock {lead}
These locks get in the way of copying as implemented in clone(),
which is called whenever Django duplicates a StateApps before
updating it.

## StateApps.__init__#import:django.core.checks.model_checks {lead}
There shouldn't be any operations pending at this point.

## StateApps.bulk_update#assign:ready {lead}
Avoid clearing each model's cache for each change. Instead, clear
all caches when we're finished updating the model instances.

## StateApps.render_multiple#if:not model_states {lead}
We keep trying to render the models in a loop, ignoring invalid
base errors, until the size of the unrendered models doesn't
decrease by at least one, meaning there's a base dependency loop/
missing base.

## StateApps.render_multiple#with:self.bulk_update() {lead}
Prevent that all model caches are expired for each render.

## StateApps.clone {doc}
Return a clone of this registry.

## StateApps.clone#for:app_config in clone.app_configs.values() {lead}
Set the pointer to the correct app registry.

## StateApps.clone#assign:clone.real_models {lead}
No need to actually clone them, they'll never change

## ModelState {doc}

    Represent a Django Model. Don't use the actual Model class as it's not
    designed to have its options changed - instead, mutate this one and then
    render it into a Model as required.

    Note that while you are allowed to mutate .fields, you are not allowed
    to mutate the Field instances inside there themselves - you must instead
    assign new ones, as these are not detached during a clone.
    

## ModelState.__init__#for:name, field in self.fields.items()/if:hasattr(field, 'model') {lead}
Sanity-check that fields are NOT already bound to a model.

## ModelState.__init__#for:name, field in self.fields.items()/if:field.is_relation and hasattr(field.related_model, '_meta') {lead}
Sanity-check that relation fields are NOT referring to a model class.

## ModelState.__init__#for:index in self.options['indexes'] {lead}
Sanity-check that indexes have their name set.

## ModelState.from_model {doc}
Given a model, return a ModelState representing it.

## ModelState.from_model#assign:fields {lead}
Deconstruct the fields

## ModelState.from_model#assign:options {lead}
Extract the options

## ModelState.from_model#for:name in DEFAULT_NAMES/if:name in ["apps", "app_label"] {lead}
Ignore some special options

## ModelState.from_model#if:exclude_rels {lead}
If we're ignoring relationships, remove all field-listing model
options (that option basically just means "make a stub model")

## ModelState.from_model#if:exclude_rels/elif:options.get('order_with_respect_to') in {field.name for field in model._meta.private_fields} {lead}
Private fields are ignored, so remove options that refer to them.

## ModelState.from_model#assign:flattened_bases {lead}
We can't rely on __mro__ directly because we only want to flatten
abstract models and not the whole tree. However by recursing on
__bases__ we may end up with duplicates and ordering issues, we
therefore discard any duplicates and reorder the bases according
to their index in the MRO.

## ModelState.from_model#assign:bases {lead}
Make our record

## ModelState.from_model#if:not any((isinstance(base, str) or issubclass(base, models.Model)) for base in bases) {lead}
Ensure at least one base inherits from models.Model

## ModelState.from_model#for:manager in model._meta.managers/if:manager.name in manager_names/continue {lead}
Skip overridden managers.

## ModelState.from_model#for:manager in model._meta.managers/if:manager.name in manager_names/elif:manager.use_in_migrations/assign:new_manager {lead}
Copy managers usable in migrations.

## ModelState.from_model#for:manager in model._meta.managers/if:manager.name in manager_names/elif:manager is model._base_manager or manager is model._default_manager/assign:new_manager {lead}
Shim custom managers used as default and base managers.

## ModelState.from_model#if:managers == [('objects', default_manager_shim)] {lead}
Ignore a shimmed default manager called objects if it's the only one.

## ModelState.from_model#return {lead}
Construct the new ModelState

## ModelState.construct_managers {doc}
Deep-clone the managers using deconstruction.

## ModelState.construct_managers#assign:sorted_managers {lead}
Sort all managers by their creation counter

## ModelState.clone {doc}
Return an exact copy of this ModelState.

## ModelState.clone#return/arg:options {lead}
Since options are shallow-copied here, operations such as
AddIndex must replace their option (e.g 'indexes') rather
than mutating it.

## ModelState.render {doc}
Create a Model object from our current state into the given apps.

## ModelState.render#assign:meta_contents {lead}
First, make a Meta object

## ModelState.render#try {lead}
Then, work out our bases

## ModelState.render#assign:body {lead}
Clone fields for the body, add other bits.

## ModelState.render#call:body.update {lead}
Restore managers

## ModelState.render#return {lead}
Then, make a Model object (apps.register_model is called in __new__)
