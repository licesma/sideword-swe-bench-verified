---
style: plain
---

## <module> {doc}
Monkeypatching and mocking functionality.

## monkeypatch {doc}
A convenient fixture for monkey-patching.

    The fixture provides these methods to modify objects, dictionaries or
    os.environ::

        monkeypatch.setattr(obj, name, value, raising=True)
        monkeypatch.delattr(obj, name, raising=True)
        monkeypatch.setitem(mapping, name, value)
        monkeypatch.delitem(obj, name, raising=True)
        monkeypatch.setenv(name, value, prepend=None)
        monkeypatch.delenv(name, raising=True)
        monkeypatch.syspath_prepend(path)
        monkeypatch.chdir(path)

    All modifications will be undone after the requesting test function or
    fixture has finished. The ``raising`` parameter determines if a KeyError
    or AttributeError will be raised if the set/deletion operation has no target.
    

## resolve#assign:parts {lead}
Simplified from zope.dottedname.

## resolve#for:part in parts/try~2 {lead}
We use explicit un-nesting of the handling block in order
to avoid nested exceptions.

## MonkeyPatch {doc}
Helper to conveniently monkeypatch attributes/items/environment
    variables/syspath.

    Returned by the :fixture:`monkeypatch` fixture.

    :versionchanged:: 6.2
        Can now also be used directly as `pytest.MonkeyPatch()`, for when
        the fixture is not available. In this case, use
        :meth:`with MonkeyPatch.context() as mp: <context>` or remember to call
        :meth:`undo` explicitly.
    

## MonkeyPatch.context {doc}
Context manager that returns a new :class:`MonkeyPatch` object
        which undoes any patching done inside the ``with`` block upon exit.

        Example:

        .. code-block:: python

            import functools


            def test_partial(monkeypatch):
                with monkeypatch.context() as m:
                    m.setattr(functools, "partial", 3)

        Useful in situations where it is desired to undo some patches before the test ends,
        such as mocking ``stdlib`` functions that might break pytest itself if mocked (for examples
        of this see :issue:`3290`).
        

## MonkeyPatch.setattr~3 {doc}
Set attribute value on target, memorizing the old value.

        For convenience you can specify a string as ``target`` which
        will be interpreted as a dotted import path, with the last part
        being the attribute name. For example,
        ``monkeypatch.setattr("os.getcwd", lambda: "/")``
        would set the ``getcwd`` function of the ``os`` module.

        Raises AttributeError if the attribute does not exist, unless
        ``raising`` is set to False.
        

## MonkeyPatch.setattr~3#if:inspect.isclass(target) {lead}
avoid class descriptors like staticmethod/classmethod

## MonkeyPatch.delattr {doc}
Delete attribute ``name`` from ``target``.

        If no ``name`` is specified and ``target`` is a string
        it will be interpreted as a dotted import path with the
        last part being the attribute name.

        Raises AttributeError it the attribute does not exist, unless
        ``raising`` is set to False.
        

## MonkeyPatch.delattr#if:not hasattr(target, name)/else/if:inspect.isclass(target) {lead}
Avoid class descriptors like staticmethod/classmethod.

## MonkeyPatch.setitem {doc}
Set dictionary entry ``name`` to value.

## MonkeyPatch.delitem {doc}
Delete ``name`` from dict.

        Raises ``KeyError`` if it doesn't exist, unless ``raising`` is set to
        False.
        

## MonkeyPatch.setenv {doc}
Set environment variable ``name`` to ``value``.

        If ``prepend`` is a character, read the current environment variable
        value and prepend the ``value`` adjoined with the ``prepend``
        character.
        

## MonkeyPatch.delenv {doc}
Delete ``name`` from the environment.

        Raises ``KeyError`` if it does not exist, unless ``raising`` is set to
        False.
        

## MonkeyPatch.syspath_prepend {doc}
Prepend ``path`` to ``sys.path`` list of import locations.

## MonkeyPatch.syspath_prepend#if:"pkg_resources" in sys.modules {lead}
https://github.com/pypa/setuptools/blob/d8b901bc/docs/pkg_resources.txt#L162-L171
this is only needed when pkg_resources was already loaded by the namespace package

## MonkeyPatch.syspath_prepend#import:importlib {lead}
A call to syspathinsert() usually means that the caller wants to
import some dynamically created files, thus with python3 we
invalidate its import caches.
This is especially important when any namespace package is in use,
since then the mtime based FileFinder cache (that gets created in
this case already) gets not invalidated when writing the new files
quickly afterwards.

## MonkeyPatch.chdir {doc}
Change the current working directory to the specified path.

        Path can be a string or a path object.
        

## MonkeyPatch.undo {doc}
Undo previous changes.

        This call consumes the undo stack. Calling it a second time has no
        effect unless you do more monkeypatching after the undo call.

        There is generally no need to call `undo()`, since it is
        called automatically during tear-down.

        Note that the same `monkeypatch` fixture is used across a
        single test function invocation. If `monkeypatch` is used both by
        the test function itself and one of the test fixtures,
        calling `undo()` will undo all of the changes made in
        both functions.
        

## MonkeyPatch.undo#for:dictionary, key, value in reversed(self._setitem)/if:value is notset/try/except:KeyError/pass {trail}
Was already deleted, so we have the desired state.
