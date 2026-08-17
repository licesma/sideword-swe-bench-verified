---
style: plain
---

## <module> {doc}
mock for autodoc

## _MockObject {doc}
Used by autodoc_mock_imports.

## _MockObject.__new__#if:len(args) == 3 and isinstance(args[1], tuple)/if:superclass is cls/return {lead}
subclassing MockObject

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
    

## ismockmodule {doc}
Check if the object is a mocked module.

## ismock {doc}
Check if the object is mocked.

## ismock#try~1 {lead}
check the object has '__sphinx_mock__' attribute

## ismock#if:isinstance(subject, _MockModule) {lead}
check the object is mocked module

## ismock#if:isinstance(subject, MethodType) and isboundmethod(subject) {lead}
check the object is bound method

## ismock#try~2/assign:__mro__ {lead}
check the object is mocked object

## ismock#try~2/if:len(__mro__) > 2 and __mro__[-2] is _MockObject/return {lead}
A mocked object has a MRO that ends with (..., _MockObject, object).

## undecorate {doc}
Unwrap mock if *subject* is decorated by mocked object.

    If not decorated, returns given *subject* itself.
    
