---
style: plain
---

## <module> {doc}

    sphinx.ext.autodoc.importer
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Importer utilities for autodoc

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## mangle {doc}
mangle the given name.

## unmangle {doc}
unmangle the given name.

## unmangle#try/if:isclass(subject) and not name.endswith('__')/if:name.startswith(prefix)/else/for:cls in subject.__mro__/if:name.startswith(prefix)/return {lead}
mangled attribute defined in parent class

## import_module {doc}

    Call importlib.import_module(modname), convert exceptions to ImportError
    

## import_module#try/except:BaseException/raise:ImportError {lead}
Importing modules may cause any side effects, including
SystemExit, so we need to catch all errors.

## import_object#try/while:module is None/try/except:ImportError/if:'.' in modname/assign:modname, name {lead}
retry with parent module

## import_object#try/except:(AttributeError, ImportError)/if:isinstance(exc, AttributeError) and exc_on_importing/assign:exc {lead}
restore ImportError

## import_object#try/except:(AttributeError, ImportError)/if:isinstance(exc, ImportError)/assign:real_exc, traceback_msg {lead}
import_module() raises ImportError having real exception obj and
traceback

## get_module_members {doc}
Get members of target module.

## get_module_members#try {lead}
annotation only member (ex. attr: int)

## _getmro {doc}
Get __mro__ from given *obj* safely.

## get_object_members {doc}
Get members and attributes of target object.

## get_object_members#assign:obj_dict {lead}
the members directly defined in the class

## get_object_members#if:isenumclass(subject) {lead}
enum members

## get_object_members#try {lead}
members in __slots__

## get_object_members#for:name in dir(subject) {lead}
other members

## get_object_members#for:i, cls in enumerate(_getmro(subject)) {lead}
annotation only member (ex. attr: int)

## get_object_members#if:analyzer/assign:namespace {lead}
append instance attributes (cf. self.attr1) if analyzer knows
