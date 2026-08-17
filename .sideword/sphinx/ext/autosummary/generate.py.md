---
style: plain
---

## <module> {doc}

    sphinx.ext.autosummary.generate
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Usable as a library or script to generate automatic RST source files for
    items referred to in autosummary:: directives.

    Each generated RST file contains a single auto*:: directive which
    extracts the docstring of the referred item.

    Example Makefile rule::

       generate:
               sphinx-autogen -o source/generated source/*.rst

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## DummyApplication {doc}
Dummy Application class for sphinx-autogen command.

## AutosummaryRenderer {doc}
A helper class for rendering.

## AutosummaryRenderer.exists {doc}
Check if template file exists.

## AutosummaryRenderer.render {doc}
Render a template file.

## AutosummaryRenderer.render#try/except:TemplateNotFound/try/assign:template {lead}
objtype is given as template_name

## AutosummaryRenderer.render#try/except:TemplateNotFound/try/except:TemplateNotFound/assign:template {lead}
fallback to base.rst

## ModuleScanner {lead}
-- Generating output ---------------------------------------------------------

## ModuleScanner.scan#for:name in dir(self.object)/if:imported_members/call:members.append {lead}
list all members up

## ModuleScanner.scan#for:name in dir(self.object)/if:imported_members/elif:imported is False/call:members.append {lead}
list not-imported members up

## generate_autosummary_content.get_members#for:name in dir(obj)/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__ {lead}
skip imported members if expected

## generate_autosummary_content.get_members#for:name in dir(obj)/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__/if:skipped is True/elif:skipped is False/call:items.append {lead}
show the member forcedly

## generate_autosummary_content.get_members#for:name in dir(obj)/if:documenter.objtype in types/if:imported or getattr(value, '__module__', None) == obj.__name__/if:skipped is True/else/if:name in include_public or not name.startswith('_')/call:public.append {lead}
considers member as public

## generate_autosummary_content.get_module_attrs {doc}
Find module attributes with docstrings.

## generate_autosummary_content.get_module_attrs#try/except:PycodeError/pass {trail}
give up if ModuleAnalyzer fails to parse code

## generate_autosummary_docs#assign:items {lead}
read

## generate_autosummary_docs#assign:new_files {lead}
keep track of new files

## generate_autosummary_docs#for:entry in sorted(set(items), key=str) {lead}
write

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/if:entry.path is None/continue {lead}
The corresponding autosummary:: directive did not have
a :toctree: option

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/try/except:ImportError/try/assign:name, obj, parent, modname {lead}
try to importl as an instance attribute

## generate_autosummary_docs#for:entry in sorted(set(items), key=str)/if:os.path.isfile(filename)/if:content == old_content/elif:overwrite {trail}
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
