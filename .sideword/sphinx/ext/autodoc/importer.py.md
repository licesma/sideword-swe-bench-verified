---
style: plain
---

## <module> {doc}
Importer utilities for autodoc

## mangle {doc}
Mangle the given name.

## unmangle {doc}
Unmangle the given name.

## unmangle#try/if:isclass(subject) and not name.endswith('__')/if:name.startswith(prefix)/else/for:cls in subject.__mro__/if:name.startswith(prefix)/return {lead}
mangled attribute defined in parent class

## import_module {doc}

    Call importlib.import_module(modname), convert exceptions to ImportError
    

## import_module#try/except:BaseException/raise:ImportError {lead}
Importing modules may cause any side effects, including
SystemExit, so we need to catch all errors.

## import_object#try/while:module is None/try/except:ImportError/if:'.' in modname/assign:modname, name {lead}
retry with parent module

## import_object#try/for:attrname in objpath/try/except:TypeError/call:logger.debug {lead}
fallback of failure on logging for broken object
refs: https://github.com/sphinx-doc/sphinx/issues/9095

## import_object#try/except:(AttributeError, ImportError)/if:isinstance(exc, AttributeError) and exc_on_importing/assign:exc {lead}
restore ImportError

## import_object#try/except:(AttributeError, ImportError)/if:isinstance(exc, ImportError)/assign:real_exc, traceback_msg {lead}
import_module() raises ImportError having real exception obj and
traceback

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

## get_object_members#for:i, cls in enumerate(getmro(subject)) {lead}
annotation only member (ex. attr: int)

## get_object_members#if:analyzer/assign:namespace {lead}
append instance attributes (cf. self.attr1) if analyzer knows

## get_class_members {doc}
Get members and attributes of target class.

## get_class_members#assign:obj_dict {lead}
the members directly defined in the class

## get_class_members#if:isenumclass(subject) {lead}
enum members

## get_class_members#try~1 {lead}
members in __slots__

## get_class_members#for:name in dir(subject) {lead}
other members

## get_class_members#try~2/for:cls in getmro(subject)/for:name in getannotations(cls) {lead}
annotation only member (ex. attr: int)

## get_class_members#try~2/for:cls in getmro(subject)/if:analyzer {lead}
append or complete instance attributes (cf. self.attr1) if analyzer knows

## get_class_members#try~2/for:cls in getmro(subject)/if:analyzer/for:(ns, name), docstring in analyzer.attr_docs.items()/if:ns == qualname and name not in members/assign:members[name] {lead}
otherwise unknown instance attribute

## get_class_members#try~2/for:cls in getmro(subject)/if:analyzer/for:(ns, name), docstring in analyzer.attr_docs.items()/if:ns == qualname and name not in members/elif:ns == qualname and docstring and isinstance(members[name], ObjectMember) and not members[name].docstring/if:cls != subject and not inherit_docstrings/continue {lead}
If we are in the MRO of the class and not the class itself,
and we do not want to inherit docstrings, then skip setting
the docstring below

## get_class_members#try~2/for:cls in getmro(subject)/if:analyzer/for:(ns, name), docstring in analyzer.attr_docs.items()/if:ns == qualname and name not in members/elif:ns == qualname and docstring and isinstance(members[name], ObjectMember) and not members[name].docstring/assign:members[name].docstring {lead}
attribute is already known, because dir(subject) enumerates it.
But it has no docstring yet
