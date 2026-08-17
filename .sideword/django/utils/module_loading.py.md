---
style: plain
---

## cached_import#if:not ( (module := sys.modules.get(module_path)) and (spec := getattr(module, '__spec__', None)) and getattr(spec, '_initializing', False) is False ) {lead}
Check whether module is loaded and fully initialized.

## import_string {doc}

    Import a dotted module path and return the attribute/class designated by the
    last name in the path. Raise ImportError if the import failed.
    

## autodiscover_modules {doc}

    Auto-discover INSTALLED_APPS modules and fail silently when
    not present. This forces an import on them to register any admin bits they
    may want.

    You may provide a register_to keyword parameter as a way to access a
    registry. This register_to object must have a _registry instance variable
    to access it.
    

## autodiscover_modules#for:app_config in apps.get_app_configs()/for:module_to_search in args/try {lead}
Attempt to import the app's module.

## autodiscover_modules#for:app_config in apps.get_app_configs()/for:module_to_search in args/try/except:Exception/if:register_to {lead}
Reset the registry to the state before the last import
as this import will have to reoccur on the next request and
this could raise NotRegistered and AlreadyRegistered
exceptions (see #8245).

## autodiscover_modules#for:app_config in apps.get_app_configs()/for:module_to_search in args/try/except:Exception/if:module_has_submodule(app_config.module, module_to_search) {lead}
Decide whether to bubble up this error. If the app just
doesn't have the module in question, we can ignore the error
attempting to import it, otherwise we want it to bubble up.

## module_has_submodule {doc}
See if 'module' is in 'package'.

## module_has_submodule#try~1/except:AttributeError/return {lead}
package isn't a package.

## module_has_submodule#try~2/except:ModuleNotFoundError/return {lead}
When module_name is an invalid dotted path, Python raises
ModuleNotFoundError.

## module_dir {doc}

    Find the name of the directory that contains a module, if possible.

    Raise ValueError otherwise, e.g. for namespace packages that are split
    over several directories.
    

## module_dir#assign:paths {lead}
Convert to list because __path__ may not support indexing.
