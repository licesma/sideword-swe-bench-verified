---
style: plain
---

## <module> {doc}

    sphinx.ext.coverage
    ~~~~~~~~~~~~~~~~~~~

    Check Python modules and C API for coverage.  Mostly written by Josip
    Dzolonga for the Google Highly Open Participation contest.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## write_header {lead}
utility

## CoverageBuilder {doc}

    Evaluates coverage of code in the documentation.
    

## CoverageBuilder.build_c_coverage#assign:c_objects {lead}
Fetch all the info from the header files

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:name[0] == '_' {lead}
diverse module attributes are ignored:

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:name[0] == '_'/continue {lead}
begins in an underscore

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:not hasattr(obj, '__module__')/continue {lead}
cannot be attributed to a module

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:obj.__module__ != mod_name/continue {lead}
is not defined in this module

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:inspect.isfunction(obj)/elif:inspect.isclass(obj)/for:exp in self.cls_ignorexps/else/if:full_name not in objects/assign:classes[name] {lead}
not documented at all

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:inspect.isfunction(obj)/elif:inspect.isclass(obj)/for:exp in self.cls_ignorexps/else/for:attr_name in dir(obj)/if:attr_name[0] == '_'/continue {lead}
starts with an underscore, ignore it

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:inspect.isfunction(obj)/elif:inspect.isclass(obj)/for:exp in self.cls_ignorexps/else/for:attr_name in dir(obj)/if:skip_undoc and not attr.__doc__/continue {lead}
skip methods without docstring if wished

## CoverageBuilder.build_py_coverage#for:mod_name in modules/for:name, obj in inspect.getmembers(mod)/if:inspect.isfunction(obj)/elif:inspect.isclass(obj)/for:exp in self.cls_ignorexps/else/if:attrs/assign:classes[name] {lead}
some attributes are undocumented

## CoverageBuilder.finish#assign:picklepath {lead}
dump the coverage data to a pickle file too
