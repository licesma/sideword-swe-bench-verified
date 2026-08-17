---
style: plain
---

## <module> {doc}

    sphinx.ext.autodoc.mock
    ~~~~~~~~~~~~~~~~~~~~~~~

    mock for autodoc

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## _MockObject {doc}
Used by autodoc_mock_imports.

## _MockObject.__new__#if:len(args) == 3 and isinstance(args[1], tuple)/if:superclass is cls/return {lead}
subclassing MockObject

## _MockObject.__call__#if:args and type(args[0]) in [type, FunctionType, MethodType]/return {lead}
Appears to be a decorator, pass through unchanged

## _MockModule {doc}
Used by autodoc_mock_imports.

## MockLoader {doc}
A loader for mocking.

## MockLoader.exec_module#pass {trail}
nothing to do

## MockFinder {doc}
A finder for mocking.

## MockFinder.find_spec#for:modname in self.modnames/if:modname == fullname or fullname.startswith(modname + '.') {lead}
check if fullname is (or is a descendant of) one of our targets

## MockFinder.invalidate_caches {doc}
Invalidate mocked modules on sys.modules.

## mock {doc}
Insert mock modules during context::

        with mock(['target.module.name']):
            # mock modules are enabled here
            ...
    
