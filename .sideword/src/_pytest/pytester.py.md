---
style: sphinx
---

## IGNORE_PAM {lead}
filenames added when obtaining details about the current user

## _pytest#decorator:fixture {lead}
used at least by pytest-xdist plugin

## _pytest {doc}
Return a helper which offers a gethookrecorder(hook) method which
    returns a HookRecorder instance which helps to make assertions about called
    hooks.

## get_public_names {doc}
Only return names from iterator values without a leading underscore.

## RecordedHookCall {doc}
A recorded call to a hook.

    The arguments to the hook call are set as attributes.
    For example:

    .. code-block:: python

        calls = hook_recorder.getcalls("pytest_runtest_setup")
        # Suppose pytest_runtest_setup was called once with `item=an_item`.
        assert calls[0].item is an_item
    

## RecordedHookCall.__getattr__ {lead}
The class has undetermined attributes, this tells mypy about it.

## HookRecorder {doc}
Record all hooks called in a plugin manager.

    Hook recorders are created by :class:`Pytester`.

    This wraps all the hook calls in the plugin manager, recording each call
    before propagating the normal calls.
    

## HookRecorder.getcalls {doc}
Get all recorded calls to hooks with the given names (or name).

## HookRecorder.getreports~1#decorator:overload {lead}
functionality for test reports

## HookRecorder.matchreport {doc}
Return a testreport whose dotted import path matches.

## HookRecorder.matchreport#for:rep in self.getreports(names=names)/if:not when and rep.when != "call" and rep.passed/continue {lead}
setup/teardown passing reports - let's ignore those

## linecomp {doc}
A :class: `LineComp` instance for checking that an input linearly
    contains a sequence of strings.

## LineMatcher_fixture {doc}
A reference to the :class: `LineMatcher`.

    This is instantiable with a list of lines (without their trailing newlines).
    This is useful for testing large texts, such as the output of commands.
    

## pytester {doc}

    Facilities to write tests/configuration files, execute pytest in isolation, and match
    against expected output, perfect for black-box testing of pytest plugins.

    It attempts to isolate the test run from external factors as much as possible, modifying
    the current working directory to ``path`` and environment variables during initialization.

    It is particularly useful for testing plugins. It is similar to the :fixture:`tmp_path`
    fixture but provides methods which aid in testing pytest itself.
    

## _config_for_test#call:config._ensure_unconfigure {trail}
cleanup, e.g. capman closing tmpfiles.

## rex_session_duration {lead}
Regex to match the session duration string in the summary: "74.34s".

## rex_outcome {lead}
Regex to match all the counts and phrases in the summary line: "34 passed, 111 skipped".

## RunResult {doc}
The result of running a command from :class:`~pytest.Pytester`.

## RunResult.parseoutcomes {doc}
Return a dictionary of outcome noun -> count from parsing the terminal
        output that the test process produced.

        The returned nouns will always be in plural form::

            ======= 1 failed, 1 passed, 1 warning, 1 error in 0.13s ====

        Will return ``{"failed": 1, "passed": 1, "warnings": 1, "errors": 1}``.
        

## RunResult.parse_summary_nouns {doc}
Extract the nouns from a pytest terminal summary line.

        It always returns the plural noun for consistency::

            ======= 1 failed, 1 passed, 1 warning, 1 error in 0.13s ====

        Will return ``{"failed": 1, "passed": 1, "warnings": 1, "errors": 1}``.
        

## RunResult.assert_outcomes {doc}

        Assert that the specified outcomes appear with the respective
        numbers (0 means it didn't occur) in the text output from a test run.

        ``warnings`` and ``deselected`` are only checked if not None.
        

## Pytester {doc}

    Facilities to write tests/configuration files, execute pytest in isolation, and match
    against expected output, perfect for black-box testing of pytest plugins.

    It attempts to isolate the test run from external factors as much as possible, modifying
    the current working directory to ``path`` and environment variables during initialization.

    Attributes:

    :ivar Path path: temporary directory path used to create files/run tests from, etc.

    :ivar plugins:
       A list of plugins to use with :py:meth:`parseconfig` and
       :py:meth:`runpytest`.  Initially this is an empty list but plugins can
       be added to the list.  The type of items to add to the list depends on
       the method using them so refer to them for details.
    

## Pytester.__init__#call:mp.delenv~1 {lead}
Ensure no unexpected caching via tox.

## Pytester.__init__#call:mp.delenv~2 {lead}
Discard outer pytest options.

## Pytester.__init__#assign:tmphome {lead}
Ensure no user config is used.

## Pytester.__init__#call:mp.setenv~4 {lead}
Do not use colors for inner runs by default.

## Pytester.path {doc}
Temporary directory where files are created and pytest is executed.

## Pytester._finalize {doc}

        Clean up global state artifacts.

        Some methods modify the global interpreter state and this tries to
        clean this up. It does not remove the temporary directory however so
        it can be looked at after the test run has finished.
        

## Pytester.__take_sys_modules_snapshot.preserve_module {lead}
Some zope modules used by twisted-related tests keep internal state
and can't be deleted; we had some trouble in the past with
`zope.interface` for example.

Preserve readline due to https://bugs.python.org/issue41033.
pexpect issues a SIGWINCH.

## Pytester.make_hook_recorder {doc}
Create a new :py:class:`HookRecorder` for a PluginManager.

## Pytester.chdir {doc}
Cd into the temporary directory.

        This is done automatically upon instantiation.
        

## Pytester.makefile {doc}
Create new text file(s) in the test directory.

        :param str ext:
            The extension the file(s) should use, including the dot, e.g. `.py`.
        :param args:
            All args are treated as strings and joined using newlines.
            The result is written as contents to the file.  The name of the
            file is based on the test function requesting this fixture.
        :param kwargs:
            Each keyword is the name of a file, while the value of it will
            be written as contents of the file.

        Examples:

        .. code-block:: python

            pytester.makefile(".txt", "line1", "line2")

            pytester.makefile(".ini", pytest="[pytest]\naddopts=-rs\n")

        To create binary files, use :meth:`pathlib.Path.write_bytes` directly:

        .. code-block:: python

            filename = pytester.path.joinpath("foo.bin")
            filename.write_bytes(b"...")
        

## Pytester.makeconftest {doc}
Write a conftest.py file with 'source' as contents.

## Pytester.makeini {doc}
Write a tox.ini file with 'source' as contents.

## Pytester.getinicfg {doc}
Return the pytest section from the tox.ini config file.

## Pytester.makepyprojecttoml {doc}
Write a pyproject.toml file with 'source' as contents.

        .. versionadded:: 6.0
        

## Pytester.makepyfile {doc}
Shortcut for .makefile() with a .py extension.

        Defaults to the test name with a '.py' extension, e.g test_foobar.py, overwriting
        existing files.

        Examples:

        .. code-block:: python

            def test_something(pytester):
                # Initial file is created test_something.py.
                pytester.makepyfile("foobar")
                # To create multiple files, pass kwargs accordingly.
                pytester.makepyfile(custom="foobar")
                # At this point, both 'test_something.py' & 'custom.py' exist in the test directory.

        

## Pytester.maketxtfile {doc}
Shortcut for .makefile() with a .txt extension.

        Defaults to the test name with a '.txt' extension, e.g test_foobar.txt, overwriting
        existing files.

        Examples:

        .. code-block:: python

            def test_something(pytester):
                # Initial file is created test_something.txt.
                pytester.maketxtfile("foobar")
                # To create multiple files, pass kwargs accordingly.
                pytester.maketxtfile(custom="foobar")
                # At this point, both 'test_something.txt' & 'custom.txt' exist in the test directory.

        

## Pytester.syspathinsert {doc}
Prepend a directory to sys.path, defaults to :attr:`path`.

        This is undone automatically when this object dies at the end of each
        test.
        

## Pytester.mkdir {doc}
Create a new (sub)directory.

## Pytester.mkpydir {doc}
Create a new python package.

        This creates a (sub)directory with an empty ``__init__.py`` file so it
        gets recognised as a Python package.
        

## Pytester.copy_example {doc}
Copy file from project's directory into the testdir.

        :param str name: The name of the file to copy.
        :return: path to the copied directory (inside ``self.path``).

        

## Pytester.getnode {doc}
Return the collection node of a file.

        :param pytest.Config config:
           A pytest config.
           See :py:meth:`parseconfig` and :py:meth:`parseconfigure` for creating it.
        :param os.PathLike[str] arg:
            Path to the file.
        

## Pytester.getpathnode {doc}
Return the collection node of a file.

        This is like :py:meth:`getnode` but uses :py:meth:`parseconfigure` to
        create the (configured) pytest Config instance.

        :param os.PathLike[str] path: Path to the file.
        

## Pytester.genitems {doc}
Generate all test items from a collection node.

        This recurses into the collection node and returns a list of all the
        test items contained within.
        

## Pytester.runitem {doc}
Run the "test_func" Item.

        The calling test instance (class containing the test method) must
        provide a ``.getrunner()`` method which should return a runner which
        can run the test protocol for a single item, e.g.
        :py:func:`_pytest.runner.runtestprotocol`.
        

## Pytester.runitem#assign:item {lead}
used from runner functional tests

## Pytester.runitem#assign:testclassinstance {lead}
the test class where we are called from wants to provide the runner

## Pytester.inline_runsource {doc}
Run a test module in process using ``pytest.main()``.

        This run writes "source" into a temporary file and runs
        ``pytest.main()`` on it, returning a :py:class:`HookRecorder` instance
        for the result.

        :param source: The source code of the test module.
        :param cmdlineargs: Any extra command line arguments to use.
        

## Pytester.inline_genitems {doc}
Run ``pytest.main(['--collectonly'])`` in-process.

        Runs the :py:func:`pytest.main` function to run all of pytest inside
        the test process itself like :py:meth:`inline_run`, but returns a
        tuple of the collected items and a :py:class:`HookRecorder` instance.
        

## Pytester.inline_run {doc}
Run ``pytest.main()`` in-process, returning a HookRecorder.

        Runs the :py:func:`pytest.main` function to run all of pytest inside
        the test process itself.  This means it can return a
        :py:class:`HookRecorder` instance which gives more detailed results
        from that run than can be done by matching stdout/stderr from
        :py:meth:`runpytest`.

        :param args:
            Command line arguments to pass to :py:func:`pytest.main`.
        :param plugins:
            Extra plugin instances the ``pytest.main()`` instance should use.
        :param no_reraise_ctrlc:
            Typically we reraise keyboard interrupts from the child run. If
            True, the KeyboardInterrupt exception is captured.
        

## Pytester.inline_run#call:importlib.invalidate_caches {lead}
(maybe a cpython bug?) the importlib cache sometimes isn't updated
properly between file creation and inline_run (especially if imports
are interspersed with file creation)

## Pytester.inline_run#try/call:finalizers.append~1 {lead}
Any sys.module or sys.path changes done while running pytest
inline should be reverted after the test run completes to avoid
clashing with later inline tests run within the same pytest test,
e.g. just because they use matching test module names.

## Pytester.inline_run#try/assign:rec {lead}
Important note:
- our tests should not leave any other references/registrations
  laying around other than possibly loaded test modules
  referenced from sys.modules, as nothing will clean those up
  automatically

## Pytester.inline_run#try/if:ret == ExitCode.INTERRUPTED and not no_reraise_ctrlc {lead}
Typically we reraise keyboard interrupts from the child run
because it's our user requesting interruption of the testing.

## Pytester.runpytest_inprocess {doc}
Return result of running pytest in-process, providing a similar
        interface to what self.runpytest() provides.

## Pytester.runpytest {doc}
Run pytest inline or in a subprocess, depending on the command line
        option "--runpytest" and return a :py:class:`~pytest.RunResult`.

## Pytester.parseconfig {doc}
Return a new pytest Config instance from given commandline args.

        This invokes the pytest bootstrapping code in _pytest.config to create
        a new :py:class:`_pytest.core.PluginManager` and call the
        pytest_cmdline_parse hook to create a new
        :py:class:`pytest.Config` instance.

        If :py:attr:`plugins` has been populated they should be plugin modules
        to be registered with the PluginManager.
        

## Pytester.parseconfig#call:self._request.addfinalizer {lead}
we don't know what the test will do with this half-setup config
object and thus we make sure it gets unconfigured properly in any
case (otherwise capturing could still be active, for example)

## Pytester.parseconfigure {doc}
Return a new pytest configured Config instance.

        Returns a new :py:class:`pytest.Config` instance like
        :py:meth:`parseconfig`, but also calls the pytest_configure hook.
        

## Pytester.getitem {doc}
Return the test item for a test function.

        Writes the source to a python file and runs pytest's collection on
        the resulting module, returning the test item for the requested
        function name.

        :param source:
            The module source.
        :param funcname:
            The name of the test function for which to return a test item.
        

## Pytester.getitems {doc}
Return all test items collected from the module.

        Writes the source to a Python file and runs pytest's collection on
        the resulting module, returning all test items contained within.
        

## Pytester.getmodulecol {doc}
Return the module collection node for ``source``.

        Writes ``source`` to a file using :py:meth:`makepyfile` and then
        runs the pytest collection on it, returning the collection node for the
        test module.

        :param source:
            The source code of the module to collect.

        :param configargs:
            Any extra arguments to pass to :py:meth:`parseconfigure`.

        :param withinit:
            Whether to also write an ``__init__.py`` file to the same
            directory to ensure it is a package.
        

## Pytester.collect_by_name {doc}
Return the collection node for name from the module collection.

        Searches a module collection node for a collection node matching the
        given name.

        :param modcol: A module collection node; see :py:meth:`getmodulecol`.
        :param name: The name of the node to return.
        

## Pytester.popen {doc}
Invoke :py:class:`subprocess.Popen`.

        Calls :py:class:`subprocess.Popen` making sure the current working
        directory is in ``PYTHONPATH``.

        You probably want to use :py:meth:`run` instead.
        

## Pytester.run {doc}
Run a command with arguments.

        Run a process using :py:class:`subprocess.Popen` saving the stdout and
        stderr.

        :param cmdargs:
            The sequence of arguments to pass to :py:class:`subprocess.Popen`,
            with path-like objects being converted to :py:class:`str`
            automatically.
        :param timeout:
            The period in seconds after which to timeout and raise
            :py:class:`Pytester.TimeoutExpired`.
        :param stdin:
            Optional standard input.

            - If it is :py:attr:`CLOSE_STDIN` (Default), then this method calls
              :py:class:`subprocess.Popen` with ``stdin=subprocess.PIPE``, and
              the standard input is closed immediately after the new command is
              started.

            - If it is of type :py:class:`bytes`, these bytes are sent to the
              standard input of the command.

            - Otherwise, it is passed through to :py:class:`subprocess.Popen`.
              For further information in this case, consult the document of the
              ``stdin`` parameter in :py:class:`subprocess.Popen`.
        

## Pytester.runpython {doc}
Run a python script using sys.executable as interpreter.

## Pytester.runpython_c {doc}
Run ``python -c "command"``.

## Pytester.runpytest_subprocess {doc}
Run pytest as a subprocess with given arguments.

        Any plugins added to the :py:attr:`plugins` list will be added using the
        ``-p`` command line option.  Additionally ``--basetemp`` is used to put
        any temporary files and directories in a numbered directory prefixed
        with "runpytest-" to not conflict with the normal numbered pytest
        location for temporary files and directories.

        :param args:
            The sequence of arguments to pass to the pytest subprocess.
        :param timeout:
            The period in seconds after which to timeout and raise
            :py:class:`Pytester.TimeoutExpired`.
        

## Pytester.spawn_pytest {doc}
Run pytest using pexpect.

        This makes sure to use the right pytest and sets up the temporary
        directory locations.

        The pexpect child is returned.
        

## Pytester.spawn {doc}
Run a command using pexpect.

        The pexpect child is returned.
        

## LineComp.assert_contains_lines {doc}
Assert that ``lines2`` are contained (linearly) in :attr:`stringio`'s value.

        Lines are matched using :func:`LineMatcher.fnmatch_lines <pytest.LineMatcher.fnmatch_lines>`.
        

## LineMatcher {doc}
Flexible matching of text.

    This is a convenience class to test large texts like the output of
    commands.

    The constructor takes a list of lines without their trailing newlines, i.e.
    ``text.splitlines()``.
    

## LineMatcher.__str__ {doc}
Return the entire original text.

        .. versionadded:: 6.2
            You can use :meth:`str` in older versions.
        

## LineMatcher.fnmatch_lines_random {doc}
Check lines exist in the output in any order (using :func:`python:fnmatch.fnmatch`).

## LineMatcher.re_match_lines_random {doc}
Check lines exist in the output in any order (using :func:`python:re.match`).

## LineMatcher.get_lines_after {doc}
Return all lines following the given line in the text.

        The given line can contain glob wildcards.
        

## LineMatcher.fnmatch_lines {doc}
Check lines exist in the output (using :func:`python:fnmatch.fnmatch`).

        The argument is a list of lines which have to match and can use glob
        wildcards.  If they do not match a pytest.fail() is called.  The
        matches and non-matches are also shown as part of the error message.

        :param lines2: String patterns to match.
        :param consecutive: Match lines consecutively?
        

## LineMatcher.re_match_lines {doc}
Check lines exist in the output (using :func:`python:re.match`).

        The argument is a list of lines which have to match using ``re.match``.
        If they do not match a pytest.fail() is called.

        The matches and non-matches are also shown as part of the error message.

        :param lines2: string patterns to match.
        :param consecutive: match lines consecutively?
        

## LineMatcher._match_lines {doc}
Underlying implementation of ``fnmatch_lines`` and ``re_match_lines``.

        :param Sequence[str] lines2:
            List of string patterns to match. The actual format depends on
            ``match_func``.
        :param match_func:
            A callable ``match_func(line, pattern)`` where line is the
            captured line from stdout/stderr and pattern is the matching
            pattern.
        :param str match_nickname:
            The nickname for the match function that will be logged to stdout
            when a match occurs.
        :param consecutive:
            Match lines consecutively?
        

## LineMatcher.no_fnmatch_line {doc}
Ensure captured lines do not match the given pattern, using ``fnmatch.fnmatch``.

        :param str pat: The pattern to match lines.
        

## LineMatcher.no_re_match_line {doc}
Ensure captured lines do not match the given pattern, using ``re.match``.

        :param str pat: The regular expression to match lines.
        

## LineMatcher._no_match_line {doc}
Ensure captured lines does not have a the given pattern, using ``fnmatch.fnmatch``.

        :param str pat: The pattern to match lines.
        

## LineMatcher.str {doc}
Return the entire original text.
