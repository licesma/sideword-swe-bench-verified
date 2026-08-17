---
style: plain
---

## AppConfig {doc}

    Class representing a Django application and its configuration.
    

## AppConfig.name {lead}
Full Python path to the application eg. 'django.contrib.admin'.

## AppConfig.module {lead}
Root module for the application eg. <module 'django.contrib.admin'
from 'django/contrib/admin/__init__.pyc'>.

## AppConfig.apps {lead}
Reference to the Apps registry that holds this AppConfig. Set by the
registry when it registers the AppConfig instance.

## AppConfig.__init__#if:not hasattr(self, 'label') {lead~1}
The following attributes could be defined at the class level in a
subclass, hence the test-and-set pattern.

## AppConfig.__init__#if:not hasattr(self, 'label') {lead~2}
Last component of the Python path to the application eg. 'admin'.
This value must be unique across a Django project.

## AppConfig.__init__#if:not hasattr(self, 'verbose_name') {lead}
Human-readable name for the application eg. "Admin".

## AppConfig.__init__#if:not hasattr(self, 'path') {lead}
Filesystem path to the application directory eg.
u'/usr/lib/python2.7/dist-packages/django/contrib/admin'. Unicode on
Python 2 and a str on Python 3.

## AppConfig.models_module {lead}
Module containing models eg. <module 'django.contrib.admin.models'
from 'django/contrib/admin/models.pyc'>. Set by import_models().
None if the application doesn't have a models module.

## AppConfig.models {lead}
Mapping of lower case model names to model classes. Initially set to
None to prevent accidental access before import_models() runs.

## AppConfig._path_from_module {doc}
Attempt to determine app's filesystem path from its module.

## AppConfig._path_from_module#assign:paths {lead}
See #21874 for extended discussion of the behavior of this method in
various cases.
Convert paths to list because Python 3's _NamespacePath does not
support indexing.

## AppConfig._path_from_module#if:len(paths) != 1/if:filename is not None/else/assign:paths {lead}
For unknown reasons, sometimes the list returned by __path__
contains duplicates that must be removed (#25246).

## AppConfig.create {doc}

        Factory that creates an app config from an entry in INSTALLED_APPS.
        

## AppConfig.create#try~1/assign:module {lead}
If import_module succeeds, entry is a path to an app module,
which may specify an app config class with default_app_config.
Otherwise, entry is a path to an app config class or an error.

## AppConfig.create#try~1/except:ImportError/assign:module {lead}
Track that importing as an app module failed. If importing as an
app config class fails too, we'll trigger the ImportError again.

## AppConfig.create#try~1/except:ImportError/if:not mod_path {lead}
Raise the original exception when entry cannot be a path to an
app config class.

## AppConfig.create#try~1/else/try/assign:entry {lead}
If this works, the app module specifies an app config class.

## AppConfig.create#try~1/else/try/except:AttributeError/return {lead}
Otherwise, it simply uses the default app config class.

## AppConfig.create#assign:mod {lead}
If we're reaching this point, we must attempt to load the app config
class located at <mod_path>.<cls_name>

## AppConfig.create#try~2/except:AttributeError/if:module is None/call:import_module {lead}
If importing as an app module failed, that error probably
contains the most informative traceback. Trigger it again.

## AppConfig.create#if:not issubclass(cls, AppConfig) {lead}
Check for obvious errors. (This check prevents duck typing, but
it could be removed if it became a problem in practice.)

## AppConfig.create#try~3 {lead}
Obtain app name here rather than in AppClass.__init__ to keep
all error checking for entries in INSTALLED_APPS in one place.

## AppConfig.create#try~4 {lead}
Ensure app_name points to a valid module.

## AppConfig.create#return {lead}
Entry is a path to an app config class.

## AppConfig.get_model {doc}

        Returns the model with the given case-insensitive model_name.

        Raises LookupError if no model exists with this name.
        

## AppConfig.get_models {doc}

        Returns an iterable of models.

        By default, the following models aren't included:

        - auto-created models for many-to-many relations without
          an explicit intermediate table,
        - models created to satisfy deferred attribute queries,
        - models that have been swapped out.

        Set the corresponding keyword argument to True to include such models.
        Keyword arguments aren't documented; they're a private API.
        

## AppConfig.import_models#assign:self.models {lead}
Dictionary of models for this app, primarily maintained in the
'all_models' attribute of the Apps this AppConfig is attached to.

## AppConfig.ready {doc}

        Override this method in subclasses to run code when Django starts.
        
