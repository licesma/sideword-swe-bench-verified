---
style: plain
---

## <module> {doc}
 monkeypatching and mocking functionality.  

## monkeypatch {doc}
The returned ``monkeypatch`` fixture provides these
    helper methods to modify objects, dictionaries or os.environ::

        monkeypatch.setattr(obj, name, value, raising=True)
        monkeypatch.delattr(obj, name, raising=True)
        monkeypatch.setitem(mapping, name, value)
        monkeypatch.delitem(obj, name, raising=True)
        monkeypatch.setenv(name, value, prepend=False)
        monkeypatch.delenv(name, raising=True)
        monkeypatch.syspath_prepend(path)
        monkeypatch.chdir(path)

    All modifications will be undone after the requesting
    test function or fixture has finished. The ``raising``
    parameter determines if a KeyError or AttributeError
    will be raised if the set/deletion operation has no target.
    

## resolve#assign:parts {lead}
simplified from zope.dottedname

## resolve#for:part in parts/try~2 {lead}
we use explicit un-nesting of the handling block in order
to avoid nested exceptions on python 3

## resolve#for:part in parts/try~2/except:ImportError/assign:expected {lead}
str is used for py2 vs py3

## MonkeyPatch {doc}
 Object returned by the ``monkeypatch`` fixture keeping a record of setattr/item/env/syspath changes.
    

## MonkeyPatch.context {doc}

        Context manager that returns a new :class:`MonkeyPatch` object which
        undoes any patching done inside the ``with`` block upon exit:

        .. code-block:: python

            import functools
            def test_partial(monkeypatch):
                with monkeypatch.context() as m:
                    m.setattr(functools, "partial", 3)

        Useful in situations where it is desired to undo some patches before the test ends,
        such as mocking ``stdlib`` functions that might break pytest itself if mocked (for examples
        of this see `#3290 <https://github.com/pytest-dev/pytest/issues/3290>`_.
        

## MonkeyPatch.setattr {doc}
 Set attribute value on target, memorizing the old value.
        By default raise AttributeError if the attribute did not exist.

        For convenience you can specify a string as ``target`` which
        will be interpreted as a dotted import path, with the last part
        being the attribute name.  Example:
        ``monkeypatch.setattr("os.getcwd", lambda: "/")``
        would set the ``getcwd`` function of the ``os`` module.

        The ``raising`` value determines if the setattr should fail
        if the attribute is not already present (defaults to True
        which means it will raise).
        

## MonkeyPatch.setattr#if:inspect.isclass(target) {lead}
avoid class descriptors like staticmethod/classmethod

## MonkeyPatch.delattr {doc}
 Delete attribute ``name`` from ``target``, by default raise
        AttributeError it the attribute did not previously exist.

        If no ``name`` is specified and ``target`` is a string
        it will be interpreted as a dotted import path with the
        last part being the attribute name.

        If ``raising`` is set to False, no exception will be raised if the
        attribute is missing.
        

## MonkeyPatch.delattr#if:not hasattr(target, name)/else/if:inspect.isclass(target) {lead}
Avoid class descriptors like staticmethod/classmethod.

## MonkeyPatch.setitem {doc}
 Set dictionary entry ``name`` to value. 

## MonkeyPatch.delitem {doc}
 Delete ``name`` from dict. Raise KeyError if it doesn't exist.

        If ``raising`` is set to False, no exception will be raised if the
        key is missing.
        

## MonkeyPatch._warn_if_env_name_is_not_str {doc}
On Python 2, warn if the given environment variable name is not a native str (#4056)

## MonkeyPatch.setenv {doc}
 Set environment variable ``name`` to ``value``.  If ``prepend``
        is a character, read the current environment variable value
        and prepend the ``value`` adjoined with the ``prepend`` character.

## MonkeyPatch.delenv {doc}
 Delete ``name`` from the environment. Raise KeyError if it does
        not exist.

        If ``raising`` is set to False, no exception will be raised if the
        environment variable is missing.
        

## MonkeyPatch.syspath_prepend {doc}
 Prepend ``path`` to ``sys.path`` list of import locations. 

## MonkeyPatch.syspath_prepend#call:fixup_namespace_packages {lead}
https://github.com/pypa/setuptools/blob/d8b901bc/docs/pkg_resources.txt#L162-L171

## MonkeyPatch.syspath_prepend#if:sys.version_info >= (3, 3) {lead}
A call to syspathinsert() usually means that the caller wants to
import some dynamically created files, thus with python3 we
invalidate its import caches.
This is especially important when any namespace package is in used,
since then the mtime based FileFinder cache (that gets created in
this case already) gets not invalidated when writing the new files
quickly afterwards.

## MonkeyPatch.chdir {doc}
 Change the current working directory to the specified path.
        Path can be a string or a py.path.local object.
        

## MonkeyPatch.chdir#if:hasattr(path, "chdir")/elif:isinstance(path, Path)/call:os.chdir {lead}
modern python uses the fspath protocol here LEGACY

## MonkeyPatch.undo {doc}
 Undo previous changes.  This call consumes the
        undo stack. Calling it a second time has no effect unless
        you do more monkeypatching after the undo call.

        There is generally no need to call `undo()`, since it is
        called automatically during tear-down.

        Note that the same `monkeypatch` fixture is used across a
        single test function invocation. If `monkeypatch` is used both by
        the test function itself and one of the test fixtures,
        calling `undo()` will undo all of the changes made in
        both functions.
        

## MonkeyPatch.undo#for:dictionary, name, value in reversed(self._setitem)/if:value is notset/try/except:KeyError/pass {trail}
was already deleted, so we have the desired state
