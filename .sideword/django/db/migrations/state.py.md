---
style: plain
---

## _get_related_models {doc}

    Return all models that have a direct relationship to the given model.
    

## _get_related_models#assign:opts {lead}
Reverse accessors of foreign keys to proxy models are attached to their
concrete proxied model.

## get_related_models_recursive {doc}

    Return all models that have a direct or indirect relationship
    to the given model.

    Relationships are either defined by explicit relational fields, like
    ForeignKey, ManyToManyField or OneToOneField, or by inheriting from another
    model (a superclass is related to its subclasses, but not vice versa). Note,
    however, that a model inheriting from a concrete model is also related to
    its superclass through the implicit *_ptr OneToOneField on the subclass.
    

## ProjectState {doc}

    Represents the entire project's overall state.
    This is the item that is passed around - we do it here rather than at the
    app level so that cross-app FKs/etc. resolve properly.
    

## ProjectState.real_apps {lead}
Apps to include from main registry, usually unmigrated ones

## ProjectState.add_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.remove_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.remove_model#if:'apps' in self.__dict__/call:self.apps.clear_cache {lead}
Need to do this explicitly since unregister_model() doesn't clear
the cache automatically (#24513)

## ProjectState.reload_model#if:'apps' in self.__dict__ {trail}
hasattr would cache the property

## ProjectState.reload_model#if:'apps' in self.__dict__/try/else/assign:related_models {lead}
Get all relations to and from the old model before reloading,
as _meta.apps may change

## ProjectState.reload_model#if:'apps' in self.__dict__/assign:model_state {lead}
Get all outgoing references from the model to be rendered

## ProjectState.reload_model#if:'apps' in self.__dict__/assign:direct_related_models {lead}
Directly related models are the models pointed to by ForeignKeys,
OneToOneFields, and ManyToManyFields.

## ProjectState.reload_model#if:'apps' in self.__dict__/call:related_models.update {lead}
For all direct related models recursively get all related models.

## ProjectState.reload_model#if:'apps' in self.__dict__/call:related_models.add {lead}
Include the model itself

## ProjectState.reload_model#if:'apps' in self.__dict__/with:self.apps.bulk_update() {lead}
Unregister all related models

## ProjectState.reload_model#if:'apps' in self.__dict__/for:model_state in self.apps.real_models {lead}
Gather all models states of those models that will be rerendered.
This includes:
1. All related models of unmigrated apps

## ProjectState.reload_model#if:'apps' in self.__dict__/for:rel_app_label, rel_model_name in related_models {lead}
2. All related models of migrated apps

## ProjectState.reload_model#if:'apps' in self.__dict__/call:self.apps.render_multiple {lead}
Render all models

## ProjectState.clone {doc}
Returns an exact copy of this ProjectState

## ProjectState.from_apps {doc}
Takes in an Apps and returns a ProjectState matching it

## AppConfigStub {doc}

    Stubs a Django AppConfig. Only provides a label, and a dict of models.
    

## AppConfigStub.path {lead}
Not used, but required by AppConfig.__init__

## AppConfigStub.__init__#call:super(AppConfigStub, self).__init__ {lead}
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
The lock gets in the way of copying as implemented in clone(), which
is called whenever Django duplicates a StateApps before updating it.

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

        Return a clone of this registry, mainly used by the migration framework.
        

## StateApps.clone#for:app_config in clone.app_configs.values() {lead}
Set the pointer to the correct app registry.

## StateApps.clone#assign:clone.real_models {lead}
No need to actually clone them, they'll never change

## ModelState {doc}

    Represents a Django Model. We don't use the actual Model class
    as it's not designed to have its options changed - instead, we
    mutate this one and then render it into a Model as required.

    Note that while you are allowed to mutate .fields, you are not allowed
    to mutate the Field instances inside there themselves - you must instead
    assign new ones, as these are not detached during a clone.
    

## ModelState.__init__#if:isinstance(self.fields, dict) {lead}
Sanity-check that fields is NOT a dict. It must be ordered.

## ModelState.__init__#for:name, field in fields/if:hasattr(field, 'model') {lead}
Sanity-check that fields are NOT already bound to a model.

## ModelState.__init__#for:name, field in fields/if:field.is_relation and hasattr(field.related_model, '_meta') {lead}
Sanity-check that relation fields are NOT referring to a model class.

## ModelState.__init__#for:index in self.options['indexes'] {lead}
Sanity-check that indexes have their name set.

## ModelState.from_model {doc}

        Feed me a model, get a ModelState representing it out.
        

## ModelState.from_model#assign:fields {lead}
Deconstruct the fields

## ModelState.from_model#assign:options~1 {lead}
Extract the options

## ModelState.from_model#for:name in DEFAULT_NAMES/if:name in ["apps", "app_label"] {lead}
Ignore some special options

## ModelState.from_model#assign:options~2 {lead}
Force-convert all options to text_type (#23226)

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

## ModelState.from_model#if:not any((isinstance(base, six.string_types) or issubclass(base, models.Model)) for base in bases) {lead}
Ensure at least one base inherits from models.Model

## ModelState.from_model#for:manager in model._meta.managers/if:manager_name in manager_names/continue {lead}
Skip overridden managers.

## ModelState.from_model#for:manager in model._meta.managers/if:manager_name in manager_names/elif:manager.use_in_migrations/assign:new_manager {lead}
Copy managers usable in migrations.

## ModelState.from_model#for:manager in model._meta.managers/if:manager_name in manager_names/elif:manager is model._base_manager or manager is model._default_manager/assign:new_manager {lead}
Shim custom managers used as default and base managers.

## ModelState.from_model#if:managers == [('objects', default_manager_shim)] {lead}
Ignore a shimmed default manager called objects if it's the only one.

## ModelState.from_model#return {lead}
Construct the new ModelState

## ModelState.construct_managers {doc}
Deep-clone the managers using deconstruction

## ModelState.construct_managers#assign:sorted_managers {lead}
Sort all managers by their creation counter

## ModelState.clone {doc}
Returns an exact copy of this ModelState

## ModelState.render {doc}
Creates a Model object from our current state into the given apps

## ModelState.render#assign:meta_contents {lead}
First, make a Meta object

## ModelState.render#try {lead}
Then, work out our bases

## ModelState.render#assign:body {lead}
Turn fields into a dict for the body, add other bits

## ModelState.render#call:body.update {lead}
Restore managers

## ModelState.render#with:warnings.catch_warnings()/return {lead}
Then, make a Model object (apps.register_model is called in __new__)
