---
style: plain
---

## <module> {doc}
Generates reST source files for autosummary.

Usable as a library or script to generate automatic RST source files for
items referred to in autosummary:: directives.

Each generated RST file contains a single auto*:: directive which
extracts the docstring of the referred item.

Example Makefile rule::

   generate:
           sphinx-autogen -o source/generated source/*.rst


## DummyApplication {doc}
Dummy Application class for sphinx-autogen command.

## AutosummaryRenderer {doc}
A helper class for rendering.

## AutosummaryRenderer.render {doc}
Render a template file.

## AutosummaryRenderer.render#try/except:TemplateNotFound/try/assign:template {lead}
objtype is given as template_name

## AutosummaryRenderer.render#try/except:TemplateNotFound/try/except:TemplateNotFound/assign:template {lead}
fallback to base.rst

## ModuleScanner {lead}
-- Generating output ---------------------------------------------------------

## ModuleScanner.scan#for:name in members_of(self.object, self.app.config)/if:imported_members or imported is False or (respect_module_all and '__all__' in dir(self.object))/call:members.append {lead~1}
list all members up

## ModuleScanner.scan#for:name in members_of(self.object, self.app.config)/if:imported_members or imported is False or (respect_module_all and '__all__' in dir(self.object))/call:members.append {lead~2}
list not-imported members

## ModuleScanner.scan#for:name in members_of(self.object, self.app.config)/if:imported_members or imported is False or (respect_module_all and '__all__' in dir(self.object))/call:members.append {lead~3}
list members that have __all__ set

## members_of {doc}
Get the members of ``obj``, possibly ignoring the ``__all__`` module attribute

    Follows the ``conf.autosummary_ignore_module_all`` setting.

## generate_autosummary_content.get_members#for:name, value in all_members.items()/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__ {lead}
skip imported members if expected

## generate_autosummary_content.get_members#for:name, value in all_members.items()/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__/if:skipped is True/elif:skipped is False/call:items.append {lead}
show the member forcedly

## generate_autosummary_content.get_members#for:name, value in all_members.items()/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__/if:skipped is True/else/if:name in include_public or not name.startswith('_')/call:public.append {lead}
considers member as public

## generate_autosummary_content.get_module_attrs {doc}
Find module attributes with docstrings.

## generate_autosummary_content.get_module_attrs#try/except:PycodeError/pass {trail}
give up if ModuleAnalyzer fails to parse code

## generate_autosummary_content.get_modules#for:_, modname, _ispkg in pkgutil.iter_modules(obj.__path__)/if:modname in skip/continue {lead}
module was overwritten in __init__.py, so not accessible

## generate_autosummary_content#if:doc.objtype == 'module'/if:ispackage and recursive/assign:skip {lead}
Use members that are not modules as skip list, because it would then mean
that module was overwritten in the package namespace

## generate_autosummary_content#if:doc.objtype == 'module'/if:ispackage and recursive/if:respect_module_all and '__all__' in dir(obj) {lead}
If respect_module_all and module has a __all__ attribute, first get
modules that were explicitly imported. Next, find the rest with the
get_modules method, but only put in "public" modules that are in the
__all__ list

Otherwise, use get_modules method normally

## generate_autosummary_docs#assign:items {lead}
read

## generate_autosummary_docs#assign:new_files {lead}
keep track of new files

## generate_autosummary_docs#for:entry in sorted(set(items), key=str) {lead}
write

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/if:entry.path is None/continue {lead}
The corresponding autosummary:: directive did not have
a :toctree: option

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/try/except:ImportExceptionGroup/try/assign:name, obj, parent, modname {lead}
try to import as an instance attribute

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/if:os.path.isfile(filename)/if:overwrite {trail}
content has changed

## generate_autosummary_docs#if:new_files {lead}
descend recursively to new files

## find_autosummary_in_files {lead}
-- Finding documented entries in files ---------------------------------------

## find_autosummary_in_files {doc}
Find out what items are documented in source/*.rst.

    See `find_autosummary_in_lines`.
    

## find_autosummary_in_docstring {doc}
Find out what items are documented in the given object's docstring.

    See `find_autosummary_in_lines`.
    

## find_autosummary_in_lines {doc}
Find out what items appear in autosummary:: directives in the
    given lines.

    Returns a list of (name, toctree, template) where *name* is a name
    of an object and *toctree* the :toctree: path of the corresponding
    autosummary directive (relative to the root of the file name), and
    *template* the value of the :template: option. *toctree* and
    *template* ``None`` if the directive does not have the
    corresponding options set.
    

## find_autosummary_in_lines#for:line in lines/if:in_autosummary/if:line.strip().startswith(':')/continue {trail}
skip options

## find_autosummary_in_lines#for:line in lines/if:m~2/call:documented.extend {lead}
recurse into the automodule docstring
