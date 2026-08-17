---
style: plain
---

## <module> {doc}
Provides a function to report all internal modules for using freezing
tools.

## freeze_includes {doc}
Return a list of module names used by pytest that should be
    included by cx_freeze.

## _iter_all_modules#if:isinstance(package, str)/else/assign:package_path {lead}
Type ignored because typeshed doesn't define ModuleType.__path__
(only defined on packages).
