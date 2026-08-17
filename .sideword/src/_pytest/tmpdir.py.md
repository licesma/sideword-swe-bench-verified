---
style: sphinx
---

## <module> {doc}
 support for providing temporary directories to test functions.  

## TempPathFactory {doc}
Factory for temporary directories under the common base temp directory.

    The base directory can be configured using the ``--basetemp`` option.

## TempPathFactory._given_basetemp#arg:converter {lead}
using os.path.abspath() to get absolute path instead of resolve() as it
does not work the same in all platforms (see #4427)
Path.absolute() exists, but it is not public (see https://bugs.python.org/issue25012)

## TempPathFactory.from_config {doc}

        :param config: a pytest configuration
        

## TempPathFactory.mktemp {doc}
makes a temporary directory managed by the factory

## TempPathFactory.getbasetemp {doc}
 return base temporary directory. 

## TempPathFactory.getbasetemp#if:self._basetemp is None/if:self._given_basetemp is not None/else/assign:rootdir {lead}
use a sub-directory in the temproot to speed-up
make_numbered_dir() call

## TempdirFactory {doc}

    backward comptibility wrapper that implements
    :class:``py.path.local`` for :class:``TempPathFactory``
    

## TempdirFactory.ensuretemp {doc}
 (deprecated) return temporary directory path with
            the given string as the trailing part.  It is usually
            better to use the 'tmpdir' function argument which
            provides an empty unique-per-test-invocation directory
            and is guaranteed to be empty.
        

## TempdirFactory.ensuretemp#import:.deprecated {lead}
py.log._apiwarn(">1.1", "use tmpdir function argument")

## TempdirFactory.mktemp {doc}
Create a subdirectory of the base temporary directory and return it.
        If ``numbered``, ensure the directory is unique by adding a number
        prefix greater than any existing one.
        

## TempdirFactory.getbasetemp {doc}
backward compat wrapper for ``_tmppath_factory.getbasetemp``

## get_user {doc}
Return the current user name, or None if getuser() does not work
    in the current environment (see #1010).
    

## pytest_configure {doc}
Create a TempdirFactory and attach it to the config object.

    This is to comply with existing plugins which expect the handler to be
    available at pytest_configure time, but ideally should be moved entirely
    to the tmpdir_factory session fixture.
    

## tmpdir_factory {doc}
Return a :class:`_pytest.tmpdir.TempdirFactory` instance for the test session.
    

## tmp_path_factory {doc}
Return a :class:`_pytest.tmpdir.TempPathFactory` instance for the test session.
    

## tmpdir {doc}
Return a temporary directory path object
    which is unique to each test function invocation,
    created as a sub directory of the base temporary
    directory.  The returned object is a `py.path.local`_
    path object.

    .. _`py.path.local`: https://py.readthedocs.io/en/latest/path.html
    

## tmp_path {doc}
Return a temporary directory path object
    which is unique to each test function invocation,
    created as a sub directory of the base temporary
    directory.  The returned object is a :class:`pathlib.Path`
    object.

    .. note::

        in python < 3.6 this is a pathlib2.Path
    
