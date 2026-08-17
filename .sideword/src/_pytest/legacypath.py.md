---
style: plain
---

## <module> {doc}
Add backward compatibility support for the legacy py path type.

## Testdir {doc}

    Similar to :class:`Pytester`, but this class works with legacy legacy_path objects instead.

    All methods just forward to an internal :class:`Pytester` instance, converting results
    to `legacy_path` objects as necessary.
    

## Testdir.tmpdir {doc}
Temporary directory where tests are executed.

## Testdir.make_hook_recorder {doc}
See :meth:`Pytester.make_hook_recorder`.

## Testdir.chdir {doc}
See :meth:`Pytester.chdir`.

## Testdir.finalize {doc}
See :meth:`Pytester._finalize`.

## Testdir.makefile {doc}
See :meth:`Pytester.makefile`.

## Testdir.makefile#if:ext and not ext.startswith(".")/assign:ext {lead}
pytester.makefile is going to throw a ValueError in a way that
testdir.makefile did not, because
pathlib.Path is stricter suffixes than py.path
This ext arguments is likely user error, but since testdir has
allowed this, we will prepend "." as a workaround to avoid breaking
testdir usage that worked before

## Testdir.makeconftest {doc}
See :meth:`Pytester.makeconftest`.

## Testdir.makeini {doc}
See :meth:`Pytester.makeini`.

## Testdir.getinicfg {doc}
See :meth:`Pytester.getinicfg`.

## Testdir.makepyprojecttoml {doc}
See :meth:`Pytester.makepyprojecttoml`.

## Testdir.makepyfile {doc}
See :meth:`Pytester.makepyfile`.

## Testdir.maketxtfile {doc}
See :meth:`Pytester.maketxtfile`.

## Testdir.syspathinsert {doc}
See :meth:`Pytester.syspathinsert`.

## Testdir.mkdir {doc}
See :meth:`Pytester.mkdir`.

## Testdir.mkpydir {doc}
See :meth:`Pytester.mkpydir`.

## Testdir.copy_example {doc}
See :meth:`Pytester.copy_example`.

## Testdir.getnode {doc}
See :meth:`Pytester.getnode`.

## Testdir.getpathnode {doc}
See :meth:`Pytester.getpathnode`.

## Testdir.genitems {doc}
See :meth:`Pytester.genitems`.

## Testdir.runitem {doc}
See :meth:`Pytester.runitem`.

## Testdir.inline_runsource {doc}
See :meth:`Pytester.inline_runsource`.

## Testdir.inline_genitems {doc}
See :meth:`Pytester.inline_genitems`.

## Testdir.inline_run {doc}
See :meth:`Pytester.inline_run`.

## Testdir.runpytest_inprocess {doc}
See :meth:`Pytester.runpytest_inprocess`.

## Testdir.runpytest {doc}
See :meth:`Pytester.runpytest`.

## Testdir.parseconfig {doc}
See :meth:`Pytester.parseconfig`.

## Testdir.parseconfigure {doc}
See :meth:`Pytester.parseconfigure`.

## Testdir.getitem {doc}
See :meth:`Pytester.getitem`.

## Testdir.getitems {doc}
See :meth:`Pytester.getitems`.

## Testdir.getmodulecol {doc}
See :meth:`Pytester.getmodulecol`.

## Testdir.collect_by_name {doc}
See :meth:`Pytester.collect_by_name`.

## Testdir.popen {doc}
See :meth:`Pytester.popen`.

## Testdir.run {doc}
See :meth:`Pytester.run`.

## Testdir.runpython {doc}
See :meth:`Pytester.runpython`.

## Testdir.runpython_c {doc}
See :meth:`Pytester.runpython_c`.

## Testdir.runpytest_subprocess {doc}
See :meth:`Pytester.runpytest_subprocess`.

## Testdir.spawn_pytest {doc}
See :meth:`Pytester.spawn_pytest`.

## Testdir.spawn {doc}
See :meth:`Pytester.spawn`.

## LegacyTestdirPlugin.testdir {doc}

        Identical to :fixture:`pytester`, and provides an instance whose methods return
        legacy ``LEGACY_PATH`` objects instead when applicable.

        New code should avoid using :fixture:`testdir` in favor of :fixture:`pytester`.
        

## TempdirFactory {doc}
Backward compatibility wrapper that implements :class:`py.path.local`
    for :class:`TempPathFactory`.

## TempdirFactory.mktemp {doc}
Same as :meth:`TempPathFactory.mktemp`, but returns a :class:`py.path.local` object.

## TempdirFactory.getbasetemp {doc}
Same as :meth:`TempPathFactory.getbasetemp`, but returns a :class:`py.path.local` object.

## LegacyTmpdirPlugin.tmpdir_factory {doc}
Return a :class:`pytest.TempdirFactory` instance for the test session.

## LegacyTmpdirPlugin.tmpdir_factory#return {lead}
Set dynamically by pytest_configure().

## LegacyTmpdirPlugin.tmpdir {doc}
Return a temporary directory path object which is unique to each test
        function invocation, created as a sub directory of the base temporary
        directory.

        By default, a new base temporary directory is created each test session,
        and old bases are removed after 3 sessions, to aid in debugging. If
        ``--basetemp`` is used then it is cleared each session. See :ref:`base
        temporary directory`.

        The returned object is a `legacy_path`_ object.

        .. _legacy_path: https://py.readthedocs.io/en/latest/path.html
        

## Cache_makedir {doc}
Return a directory path object with the given name.

    Same as :func:`mkdir`, but returns a legacy py path instance.
    

## FixtureRequest_fspath {doc}
(deprecated) The file system path of the test module which collected this test.

## TerminalReporter_startdir {doc}
The directory from which pytest was invoked.

    Prefer to use ``startpath`` which is a :class:`pathlib.Path`.

    :type: LEGACY_PATH
    

## Config_invocation_dir {doc}
The directory from which pytest was invoked.

    Prefer to use :attr:`invocation_params.dir <InvocationParams.dir>`,
    which is a :class:`pathlib.Path`.

    :type: LEGACY_PATH
    

## Config_rootdir {doc}
The path to the :ref:`rootdir <rootdir>`.

    Prefer to use :attr:`rootpath`, which is a :class:`pathlib.Path`.

    :type: LEGACY_PATH
    

## Config_inifile {doc}
The path to the :ref:`configfile <configfiles>`.

    Prefer to use :attr:`inipath`, which is a :class:`pathlib.Path`.

    :type: Optional[LEGACY_PATH]
    

## Session_stardir {doc}
The path from which pytest was invoked.

    Prefer to use ``startpath`` which is a :class:`pathlib.Path`.

    :type: LEGACY_PATH
    

## Config__getini_unknown_type#if:type == "pathlist"/assert:self.inipath is not None {lead}
TODO: This assert is probably not valid in all cases.

## Node_fspath {doc}
(deprecated) returns a legacy_path copy of self.path

## pytest_load_initial_conftests {doc}
Monkeypatch legacy path attributes in several classes, as early as possible.

## pytest_load_initial_conftests#call:mp.setattr~1 {lead}
Add Cache.makedir().

## pytest_load_initial_conftests#call:mp.setattr~2 {lead}
Add FixtureRequest.fspath property.

## pytest_load_initial_conftests#call:mp.setattr~3 {lead}
Add TerminalReporter.startdir property.

## pytest_load_initial_conftests#call:mp.setattr~4 {lead}
Add Config.{invocation_dir,rootdir,inifile} properties.

## pytest_load_initial_conftests#call:mp.setattr~7 {lead}
Add Session.startdir property.

## pytest_load_initial_conftests#call:mp.setattr~8 {lead}
Add pathlist configuration type.

## pytest_load_initial_conftests#call:mp.setattr~9 {lead}
Add Node.fspath property.

## pytest_configure {doc}
Installs the LegacyTmpdirPlugin if the ``tmpdir`` plugin is also installed.

## pytest_configure#if:config.pluginmanager.has_plugin("tmpdir")/try {lead}
Create TmpdirFactory and attach it to the config object.

This is to comply with existing plugins which expect the handler to be
available at pytest_configure time, but ideally should be moved entirely
to the tmpdir_factory session fixture.

## pytest_configure#if:config.pluginmanager.has_plugin("tmpdir")/try/except:AttributeError/pass {lead}
tmpdir plugin is blocked.

## pytest_plugin_registered#assign:is_pytester {lead}
pytester is not loaded by default and is commonly loaded from a conftest,
so checking for it in `pytest_configure` is not enough.
