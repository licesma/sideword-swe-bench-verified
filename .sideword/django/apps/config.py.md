---
style: plain
---

## AppConfig {doc}
Class representing a Django application and its configuration.

## AppConfig.name {lead}
Full Python path to the application e.g. 'django.contrib.admin'.

## AppConfig.module {lead}
Root module for the application e.g. <module 'django.contrib.admin'
from 'django/contrib/admin/__init__.py'>.

## AppConfig.apps {lead}
Reference to the Apps registry that holds this AppConfig. Set by the
registry when it registers the AppConfig instance.

## AppConfig.__init__#if:not hasattr(self, 'label') {lead~1}
The following attributes could be defined at the class level in a
subclass, hence the test-and-set pattern.

## AppConfig.__init__#if:not hasattr(self, 'label') {lead~2}
Last component of the Python path to the application e.g. 'admin'.
This value must be unique across a Django project.

## AppConfig.__init__#if:not hasattr(self, 'verbose_name') {lead}
Human-readable name for the application e.g. "Admin".

## AppConfig.__init__#if:not hasattr(self, 'path') {lead}
Filesystem path to the application directory e.g.
'/path/to/django/contrib/admin'.

## AppConfig.models_module {lead}
Module containing models e.g. <module 'django.contrib.admin.models'
from 'django/contrib/admin/models.py'>. Set by import_models().
None if the application doesn't have a models module.

## AppConfig.models {lead}
Mapping of lowercase model names to model classes. Initially set to
None to prevent accidental access before import_models() runs.

## AppConfig._path_from_module {doc}
Attempt to determine app's filesystem path from its module.

## AppConfig._path_from_module#assign:paths {lead}
See #21874 for extended discussion of the behavior of this method in
various cases.
Convert to list because __path__ may not support indexing.

## AppConfig._path_from_module#if:len(paths) != 1/if:filename is not None/else/assign:paths {lead}
For unknown reasons, sometimes the list returned by __path__
contains duplicates that must be removed (#25246).

## AppConfig.create {doc}

        Factory that creates an app config from an entry in INSTALLED_APPS.
        

## AppConfig.create#assign:app_config_class {lead}
create() eventually returns app_config_class(app_name, app_module).

## AppConfig.create#try~1 {lead}
If import_module succeeds, entry points to the app module.

## AppConfig.create#try~1/else/if:module_has_submodule(app_module, APPS_MODULE_NAME) {lead}
If app_module has an apps submodule that defines a single
AppConfig subclass, use it automatically.
To prevent this, an AppConfig subclass can declare a class
variable default = False.
If the apps module defines more than one AppConfig subclass,
the default one can declare default = True.

## AppConfig.create#try~1/else/if:module_has_submodule(app_module, APPS_MODULE_NAME)/assign:app_configs {lead}
Check if there's exactly one AppConfig candidate,
excluding those that explicitly define default = False.

## AppConfig.create#try~1/else/if:module_has_submodule(app_module, APPS_MODULE_NAME)/if:len(app_configs) == 1/else/assign:app_configs {lead}
Check if there's exactly one AppConfig subclass,
among those that explicitly define default = True.

## AppConfig.create#try~1/else/try {lead}
If app_module specifies a default_app_config, follow the link.
default_app_config is deprecated, but still takes over the
automatic detection for backwards compatibility during the
deprecation period.

## AppConfig.create#try~1/else/try/except:AttributeError/if:app_config_class is None {lead}
Use the default app config class if we didn't find anything.

## AppConfig.create#if:app_config_class is None {lead}
If import_string succeeds, entry is an app config class.

## AppConfig.create#if:app_module is None and app_config_class is None {lead}
If both import_module and import_string failed, it means that entry
doesn't have a valid value.

## AppConfig.create#if:app_module is None and app_config_class is None/assign:mod_path, _, cls_name {lead}
If the last component of entry starts with an uppercase letter,
then it was likely intended to be an app config class; if not,
an app module. Provide a nice error message in both cases.

## AppConfig.create#if:app_module is None and app_config_class is None/if:mod_path and cls_name[0].isupper()/assign:mod {lead}
We could simply re-trigger the string import exception, but
we're going the extra mile and providing a better error
message for typos in INSTALLED_APPS.
This may raise ImportError, which is the best exception
possible if the module at mod_path cannot be imported.

## AppConfig.create#if:app_module is None and app_config_class is None/if:mod_path and cls_name[0].isupper()/else/call:import_module {lead}
Re-trigger the module import exception.

## AppConfig.create#if:not issubclass(app_config_class, AppConfig) {lead}
Check for obvious errors. (This check prevents duck typing, but
it could be removed if it became a problem in practice.)

## AppConfig.create#if:app_name is None {lead}
Obtain app name here rather than in AppClass.__init__ to keep
all error checking for entries in INSTALLED_APPS in one place.

## AppConfig.create#try~2 {lead}
Ensure app_name points to a valid module.

## AppConfig.create#return {lead}
Entry is a path to an app config class.

## AppConfig.get_model {doc}

        Return the model with the given case-insensitive model_name.

        Raise LookupError if no model exists with this name.
        

## AppConfig.get_models {doc}

        Return an iterable of models.

        By default, the following models aren't included:

        - auto-created models for many-to-many relations without
          an explicit intermediate table,
        - models that have been swapped out.

        Set the corresponding keyword argument to True to include such models.
        Keyword arguments aren't documented; they're a private API.
        

## AppConfig.import_models#assign:self.models {lead}
Dictionary of models for this app, primarily maintained in the
'all_models' attribute of the Apps this AppConfig is attached to.

## AppConfig.ready {doc}

        Override this method in subclasses to run code when Django starts.
        
