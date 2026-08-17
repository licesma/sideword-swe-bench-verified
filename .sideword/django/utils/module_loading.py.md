---
style: plain
---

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

## module_has_submodule~1 {doc}
See if 'module' is in 'package'.

## module_has_submodule~1#try/except:AttributeError/return {lead}
package isn't a package.

## module_has_submodule~2 {doc}
See if 'module' is in 'package'.

## module_has_submodule~2#try~1/return {lead}
None indicates a cached miss; see mark_miss() in Python/import.c.

## module_has_submodule~2#try~2/assign:package_path {trail}
No __path__, then not a package.

## module_has_submodule~2#try~2/except:AttributeError/return {lead}
Since the remainder of this function assumes that we're dealing with
a package (module with a __path__), so if it's not, then bail here.

## module_has_submodule~2#for:entry in package_path/try/assign:finder {lead}
Try the cached finder.

## module_has_submodule~2#for:entry in package_path/try/if:finder is None/try {lead}
Implicit import machinery should be used.

## module_has_submodule~2#for:entry in package_path/try/if:finder is None/elif:finder.find_module(name) {lead}
Else see if the finder knows of a loader.

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks {lead}
No cached finder, so try and make one.

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks/try/if:finder.find_module(name) {lead}
XXX Could cache in sys.path_importer_cache

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks/try/if:finder.find_module(name)/else/break {lead}
Once a finder is found, stop the search.

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks/try/except:ImportError/continue {lead}
Continue the search for a finder.

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks/else/if:os.path.isdir(entry) {lead}
No finder found.
Try the implicit import machinery if searching a directory.

## module_has_submodule~2#for:entry in package_path/try/except:KeyError/for:hook in sys.path_hooks/else/if:os.path.isdir(entry) {post}
XXX Could insert None or NullImporter

## module_has_submodule~2#for:entry in package_path/else/return {lead}
Exhausted the search, so the module cannot be found.

## module_dir {doc}

    Find the name of the directory that contains a module, if possible.

    Raise ValueError otherwise, e.g. for namespace packages that are split
    over several directories.
    

## module_dir#assign:paths {lead}
Convert to list because _NamespacePath does not support indexing on 3.3.
