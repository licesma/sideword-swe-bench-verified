---
style: sphinx
---

## <module> {doc}
Support for providing temporary directories to test functions.

## TempPathFactory {doc}
Factory for temporary directories under the common base temp directory.

    The base directory can be configured using the ``--basetemp`` option.
    

## TempPathFactory.__init__#if:given_basetemp is None/else/assign:self._given_basetemp {lead}
Use os.path.abspath() to get absolute path instead of resolve() as it
does not work the same in all platforms (see #4427).
Path.absolute() exists, but it is not public (see https://bugs.python.org/issue25012).

## TempPathFactory.from_config {doc}
Create a factory according to pytest configuration.

        :meta private:
        

## TempPathFactory.mktemp {doc}
Create a new temporary directory managed by the factory.

        :param basename:
            Directory base name, must be a relative path.

        :param numbered:
            If ``True``, ensure the directory is unique by adding a numbered
            suffix greater than any existing one: ``basename="foo-"`` and ``numbered=True``
            means that this function will create directories named ``"foo-0"``,
            ``"foo-1"``, ``"foo-2"`` and so on.

        :returns:
            The path to the new directory.
        

## TempPathFactory.getbasetemp {doc}
Return the base temporary directory, creating it if needed.

## TempPathFactory.getbasetemp#if:self._given_basetemp is not None/else/assign:rootdir {lead}
use a sub-directory in the temproot to speed-up
make_numbered_dir() call

## TempPathFactory.getbasetemp#if:self._given_basetemp is not None/else/try/except:OSError/assign:rootdir {lead}
getuser() likely returned illegal characters for the platform, use unknown back off mechanism

## TempPathFactory.getbasetemp#if:self._given_basetemp is not None/else/if:sys.platform != "win32" {lead}
Because we use exist_ok=True with a predictable name, make sure
we are the owners, to prevent any funny business (on unix, where
temproot is usually shared).
Also, to keep things private, fixup any world-readable temp
rootdir's permissions. Historically 0o755 was used, so we can't
just error out on this, at least for a while.

## TempPathFactory.getbasetemp#if:self._given_basetemp is not None/else/if:sys.platform != "win32"/if:uid != -1 {lead}
getuid shouldn't fail, but cpython defines such a case.
Let's hope for the best.

## get_user {doc}
Return the current user name, or None if getuser() does not work
    in the current environment (see #1010).

## get_user#try/import:getpass {lead}
In some exotic environments, getpass may not be importable.

## pytest_configure {doc}
Create a TempPathFactory and attach it to the config object.

    This is to comply with existing plugins which expect the handler to be
    available at pytest_configure time, but ideally should be moved entirely
    to the tmp_path_factory session fixture.
    

## tmp_path_factory {doc}
Return a :class:`pytest.TempPathFactory` instance for the test session.

## tmp_path_factory#return {lead}
Set dynamically by pytest_configure() above.

## tmp_path {doc}
Return a temporary directory path object which is unique to each test
    function invocation, created as a sub directory of the base temporary
    directory.

    By default, a new base temporary directory is created each test session,
    and old bases are removed after 3 sessions, to aid in debugging. If
    ``--basetemp`` is used then it is cleared each session. See :ref:`base
    temporary directory`.

    The returned object is a :class:`pathlib.Path` object.
    
