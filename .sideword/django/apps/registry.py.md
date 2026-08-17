---
style: plain
---

## Apps {doc}

    A registry that stores the configuration of installed applications.

    It also keeps track of models, e.g. to provide reverse relations.
    

## Apps.__init__#if:installed_apps is None and hasattr(sys.modules[__name__], 'apps') {lead}
installed_apps is set to None when creating the master registry
because it cannot be populated at that point. Other registries must
provide a list of installed apps and are populated immediately.

## Apps.all_models {lead}
Mapping of app labels => model names => model classes. Every time a
model is imported, ModelBase.__new__ calls apps.register_model which
creates an entry in all_models. All imported models are registered,
regardless of whether they're defined in an installed application
and whether the registry has been populated. Since it isn't possible
to reimport a module safely (it could reexecute initialization code)
all_models is never overridden or reset.

## Apps.app_configs {lead}
Mapping of labels to AppConfig instances for installed apps.

## Apps.stored_app_configs {lead}
Stack of app_configs. Used to store the current state in
set_available_apps and set_installed_apps.

## Apps.__init__#assign:self.apps_ready {lead}
Whether the registry is populated.

## Apps.ready_event {lead}
For the autoreloader.

## Apps._lock {lead}
Lock for thread-safe population.

## Apps._pending_operations {lead}
Maps ("app_label", "modelname") tuples to lists of functions to be
called when the corresponding model is ready. Used by this class's
`lazy_model_operation()` and `do_pending_operations()` methods.

## Apps.__init__#if:installed_apps is not None {lead}
Populate apps and models, unless it's the master registry.

## Apps.populate {doc}

        Load application configurations and models.

        Import each application module and then each model module.

        It is thread-safe and idempotent, but not reentrant.
        

## Apps.populate#with:self._lock {lead}
populate() might be called by two threads in parallel on servers
that create threads before initializing the WSGI callable.

## Apps.populate#with:self._lock/if:self.loading {lead}
An RLock prevents other threads from entering this section. The
compare and set operation below is atomic.

## Apps.populate#with:self._lock/if:self.loading/raise:RuntimeError {lead}
Prevent reentrant calls to avoid running AppConfig.ready()
methods twice.

## Apps.populate#with:self._lock/for:entry in installed_apps {lead}
Phase 1: initialize app configs and import app modules.

## Apps.populate#with:self._lock/assign:counts {lead}
Check for duplicate app names.

## Apps.populate#with:self._lock/for:app_config in self.app_configs.values() {lead}
Phase 2: import models modules.

## Apps.populate#with:self._lock/for:app_config in self.get_app_configs() {lead}
Phase 3: run ready() methods of app configs.

## Apps.check_apps_ready {doc}
Raise an exception if all apps haven't been imported yet.

## Apps.check_apps_ready#if:not self.apps_ready/expr:settings.INSTALLED_APPS {lead}
If "not ready" is due to unconfigured settings, accessing
INSTALLED_APPS raises a more helpful ImproperlyConfigured
exception.

## Apps.check_models_ready {doc}
Raise an exception if all models haven't been imported yet.

## Apps.get_app_configs {doc}
Import applications and return an iterable of app configs.

## Apps.get_app_config {doc}

        Import applications and returns an app config for the given label.

        Raise LookupError if no application exists with this label.
        

## Apps.get_models#decorator:functools.lru_cache {lead}
This method is performance-critical at least for Django's test suite.

## Apps.get_models {doc}

        Return a list of all installed models.

        By default, the following models aren't included:

        - auto-created models for many-to-many relations without
          an explicit intermediate table,
        - models that have been swapped out.

        Set the corresponding keyword argument to True to include such models.
        

## Apps.get_model {doc}

        Return the model matching the given app_label and model_name.

        As a shortcut, app_label may be in the form <app_label>.<model_name>.

        model_name is case-insensitive.

        Raise LookupError if no application exists with this label, or no
        model exists with this name in the application. Raise ValueError if
        called with a single argument that doesn't contain exactly one dot.
        

## Apps.register_model#assign:model_name {lead}
Since this method is called when models are imported, it cannot
perform imports because of the risk of import loops. It mustn't
call get_app_config().

## Apps.is_installed {doc}

        Check whether an application with this name exists in the registry.

        app_name is the full name of the app e.g. 'django.contrib.admin'.
        

## Apps.get_containing_app_config {doc}

        Look for an app config containing a given object.

        object_name is the dotted Python path to the object.

        Return the app config for the inner application in case of nesting.
        Return None if the object isn't in any registered app config.
        

## Apps.get_registered_model {doc}

        Similar to get_model(), but doesn't require that an app exists with
        the given app_label.

        It's safe to call this method at import time, even while the registry
        is being populated.
        

## Apps.get_swappable_settings_name {doc}

        For a given model string (e.g. "auth.User"), return the name of the
        corresponding settings name if it refers to a swappable model. If the
        referred model is not swappable, return None.

        This method is decorated with lru_cache because it's performance
        critical when it comes to migrations. Since the swappable settings don't
        change after Django has loaded the settings, there is no reason to get
        the respective settings attribute over and over again.
        

## Apps.get_swappable_settings_name#for:model in self.get_models(include_swapped=True)/if:swapped and swapped == to_string {lead}
Is this model swapped out for the model given by to_string?

## Apps.get_swappable_settings_name#for:model in self.get_models(include_swapped=True)/if:model._meta.swappable and model._meta.label == to_string {lead}
Is this model swappable and the one given by to_string?

## Apps.set_available_apps {doc}

        Restrict the set of installed apps used by get_app_config[s].

        available must be an iterable of application names.

        set_available_apps() must be balanced with unset_available_apps().

        Primarily used for performance optimization in TransactionTestCase.

        This method is safe in the sense that it doesn't trigger any imports.
        

## Apps.unset_available_apps {doc}
Cancel a previous call to set_available_apps().

## Apps.set_installed_apps {doc}

        Enable a different set of installed apps for get_app_config[s].

        installed must be an iterable in the same format as INSTALLED_APPS.

        set_installed_apps() must be balanced with unset_installed_apps(),
        even if it exits with an exception.

        Primarily used as a receiver of the setting_changed signal in tests.

        This method may trigger new imports, which may add new models to the
        registry of all imported models. They will stay in the registry even
        after unset_installed_apps(). Since it isn't possible to replay
        imports safely (e.g. that could lead to registering listeners twice),
        models are registered when they're imported and never removed.
        

## Apps.unset_installed_apps {doc}
Cancel a previous call to set_installed_apps().

## Apps.clear_cache {doc}

        Clear all internal caches, for methods that alter the app registry.

        This is mostly used in tests.
        

## Apps.clear_cache#call:self.get_models.cache_clear {lead}
Call expire cache on each model. This will purge
the relation tree and the fields cache.

## Apps.clear_cache#if:self.ready/for:app_config in self.app_configs.values() {lead}
Circumvent self.get_models() to prevent that the cache is refilled.
This particularly prevents that an empty value is cached while cloning.

## Apps.lazy_model_operation {doc}

        Take a function and a number of ("app_label", "modelname") tuples, and
        when all the corresponding models have been imported and registered,
        call the function with the model classes as its arguments.

        The function passed to this method must accept exactly n models as
        arguments, where n=len(model_keys).
        

## Apps.lazy_model_operation#if:not model_keys {lead}
Base case: no arguments, just execute the function.

## Apps.lazy_model_operation#if:not model_keys/else {lead}
Recursive case: take the head of model_keys, wait for the
corresponding model class to be imported and registered, then apply
that argument to the supplied function. Pass the resulting partial
to lazy_model_operation() along with the remaining model args and
repeat until all models are loaded and all arguments are applied.

## Apps.lazy_model_operation.apply_next_model {lead}
This will be executed after the class corresponding to next_model
has been imported and registered. The `func` attribute provides
duck-type compatibility with partials.

## Apps.lazy_model_operation#if:not model_keys/else/try {lead}
If the model has already been imported and registered, partially
apply it to the function now. If not, add it to the list of
pending operations for the model, where it will be executed with
the model class as its sole argument once the model is ready.

## Apps.do_pending_operations {doc}

        Take a newly-prepared model and pass it to each function waiting for
        it. This is called at the very end of Apps.register_model().
        
