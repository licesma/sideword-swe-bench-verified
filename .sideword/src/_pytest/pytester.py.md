---
style: sphinx
---

## <module> {doc}
(disabled by default) support for testing pytest and pytest plugins.

## IGNORE_PAM {lead}
filenames added when obtaining details about the current user

## LsofFdLeakChecker._exec_lsof#with:open(os.devnull, "wb") {lead}
py3: use subprocess.DEVNULL directly.

## winpymap {lead}
XXX copied from execnet's conftest.py - needs to be merged

## _pytest#decorator:pytest.fixture {lead}
used at least by pytest-xdist plugin

## _pytest {doc}
Return a helper which offers a gethookrecorder(hook) method which
    returns a HookRecorder instance which helps to make assertions about called
    hooks.

    

## get_public_names {doc}
Only return names from iterator values without a leading underscore.

## HookRecorder {doc}
Record all hooks called in a plugin manager.

    This wraps all the hook calls in the plugin manager, recording each call
    before propagating the normal calls.

    

## HookRecorder.getreports {lead}
functionality for test reports

## HookRecorder.matchreport {doc}
return a testreport whose dotted import path matches

## HookRecorder.matchreport#for:rep in self.getreports(names=names)/if:not when and rep.when != "call" and rep.passed/continue {lead}
setup/teardown passing reports - let's ignore those

## _config_for_test#call:config._ensure_unconfigure {trail}
cleanup, e.g. capman closing tmpfiles.

## RunResult {doc}
The result of running a command.

    Attributes:

    :ret: the return value
    :outlines: list of lines captured from stdout
    :errlines: list of lines captures from stderr
    :stdout: :py:class:`LineMatcher` of stdout, use ``stdout.str()`` to
       reconstruct stdout or the commonly used ``stdout.fnmatch_lines()``
       method
    :stderr: :py:class:`LineMatcher` of stderr
    :duration: duration in seconds

    

## RunResult.parseoutcomes {doc}
Return a dictionary of outcomestring->num from parsing the terminal
        output that the test process produced.

        

## RunResult.assert_outcomes {doc}
Assert that the specified outcomes appear with the respective
        numbers (0 means it didn't occur) in the text output from a test run.

        

## Testdir {doc}
Temporary test directory with tools to test/run pytest itself.

    This is based on the ``tmpdir`` fixture but provides a number of methods
    which aid with testing pytest itself.  Unless :py:meth:`chdir` is used all
    methods will use :py:attr:`tmpdir` as their current working directory.

    Attributes:

    :tmpdir: The :py:class:`py.path.local` instance of the temporary directory.

    :plugins: A list of plugins to use with :py:meth:`parseconfig` and
       :py:meth:`runpytest`.  Initially this is an empty list but plugins can
       be added to the list.  The type of items to add to the list depends on
       the method using them so refer to them for details.

    

## Testdir.__init__#call:mp.delenv~1 {lead}
Ensure no unexpected caching via tox.

## Testdir.__init__#call:mp.delenv~2 {lead}
Discard outer pytest options.

## Testdir.finalize {doc}
Clean up global state artifacts.

        Some methods modify the global interpreter state and this tries to
        clean this up.  It does not remove the temporary directory however so
        it can be looked at after the test run has finished.

        

## Testdir.__take_sys_modules_snapshot.preserve_module {lead}
some zope modules used by twisted-related tests keep internal state
and can't be deleted; we had some trouble in the past with
`zope.interface` for example

## Testdir.make_hook_recorder {doc}
Create a new :py:class:`HookRecorder` for a PluginManager.

## Testdir.chdir {doc}
Cd into the temporary directory.

        This is done automatically upon instantiation.

        

## Testdir.makefile {doc}
Create new file(s) in the testdir.

        :param str ext: The extension the file(s) should use, including the dot, e.g. `.py`.
        :param list[str] args: All args will be treated as strings and joined using newlines.
           The result will be written as contents to the file.  The name of the
           file will be based on the test function requesting this fixture.
        :param kwargs: Each keyword is the name of a file, while the value of it will
           be written as contents of the file.

        Examples:

        .. code-block:: python

            testdir.makefile(".txt", "line1", "line2")

            testdir.makefile(".ini", pytest="[pytest]\naddopts=-rs\n")

        

## Testdir.makeconftest {doc}
Write a contest.py file with 'source' as contents.

## Testdir.makeini {doc}
Write a tox.ini file with 'source' as contents.

## Testdir.getinicfg {doc}
Return the pytest section from the tox.ini config file.

## Testdir.makepyfile {doc}
Shortcut for .makefile() with a .py extension.

## Testdir.maketxtfile {doc}
Shortcut for .makefile() with a .txt extension.

## Testdir.syspathinsert {doc}
Prepend a directory to sys.path, defaults to :py:attr:`tmpdir`.

        This is undone automatically when this object dies at the end of each
        test.
        

## Testdir.mkdir {doc}
Create a new (sub)directory.

## Testdir.mkpydir {doc}
Create a new python package.

        This creates a (sub)directory with an empty ``__init__.py`` file so it
        gets recognised as a python package.

        

## Testdir.getnode {doc}
Return the collection node of a file.

        :param config: :py:class:`_pytest.config.Config` instance, see
           :py:meth:`parseconfig` and :py:meth:`parseconfigure` to create the
           configuration

        :param arg: a :py:class:`py.path.local` instance of the file

        

## Testdir.getpathnode {doc}
Return the collection node of a file.

        This is like :py:meth:`getnode` but uses :py:meth:`parseconfigure` to
        create the (configured) pytest Config instance.

        :param path: a :py:class:`py.path.local` instance of the file

        

## Testdir.genitems {doc}
Generate all test items from a collection node.

        This recurses into the collection node and returns a list of all the
        test items contained within.

        

## Testdir.runitem {doc}
Run the "test_func" Item.

        The calling test instance (class containing the test method) must
        provide a ``.getrunner()`` method which should return a runner which
        can run the test protocol for a single item, e.g.
        :py:func:`_pytest.runner.runtestprotocol`.

        

## Testdir.runitem#assign:item {lead}
used from runner functional tests

## Testdir.runitem#assign:testclassinstance {lead}
the test class where we are called from wants to provide the runner

## Testdir.inline_runsource {doc}
Run a test module in process using ``pytest.main()``.

        This run writes "source" into a temporary file and runs
        ``pytest.main()`` on it, returning a :py:class:`HookRecorder` instance
        for the result.

        :param source: the source code of the test module

        :param cmdlineargs: any extra command line arguments to use

        :return: :py:class:`HookRecorder` instance of the result

        

## Testdir.inline_genitems {doc}
Run ``pytest.main(['--collectonly'])`` in-process.

        Runs the :py:func:`pytest.main` function to run all of pytest inside
        the test process itself like :py:meth:`inline_run`, but returns a
        tuple of the collected items and a :py:class:`HookRecorder` instance.

        

## Testdir.inline_run {doc}
Run ``pytest.main()`` in-process, returning a HookRecorder.

        Runs the :py:func:`pytest.main` function to run all of pytest inside
        the test process itself.  This means it can return a
        :py:class:`HookRecorder` instance which gives more detailed results
        from that run than can be done by matching stdout/stderr from
        :py:meth:`runpytest`.

        :param args: command line arguments to pass to :py:func:`pytest.main`

        :param plugins: (keyword-only) extra plugin instances the
           ``pytest.main()`` instance should use

        :return: a :py:class:`HookRecorder` instance
        

## Testdir.inline_run#try/assign:mp_run {lead}
Do not load user config (during runs only).

## Testdir.inline_run#try/assign:orig_warn {lead}
When running pytest inline any plugins active in the main test
process are already imported.  So this disables the warning which
will trigger to say they can no longer be rewritten, which is
fine as they have already been rewritten.

## Testdir.inline_run#try/call:finalizers.append~3 {lead}
Any sys.module or sys.path changes done while running pytest
inline should be reverted after the test run completes to avoid
clashing with later inline tests run within the same pytest test,
e.g. just because they use matching test module names.

## Testdir.inline_run#try/assign:rec {lead}
Important note:
- our tests should not leave any other references/registrations
  laying around other than possibly loaded test modules
  referenced from sys.modules, as nothing will clean those up
  automatically

## Testdir.inline_run#try/if:ret == EXIT_INTERRUPTED and not no_reraise_ctrlc {lead}
typically we reraise keyboard interrupts from the child run
because it's our user requesting interruption of the testing

## Testdir.runpytest_inprocess {doc}
Return result of running pytest in-process, providing a similar
        interface to what self.runpytest() provides.
        

## Testdir.runpytest {doc}
Run pytest inline or in a subprocess, depending on the command line
        option "--runpytest" and return a :py:class:`RunResult`.

        

## Testdir.parseconfig {doc}
Return a new pytest Config instance from given commandline args.

        This invokes the pytest bootstrapping code in _pytest.config to create
        a new :py:class:`_pytest.core.PluginManager` and call the
        pytest_cmdline_parse hook to create a new
        :py:class:`_pytest.config.Config` instance.

        If :py:attr:`plugins` has been populated they should be plugin modules
        to be registered with the PluginManager.

        

## Testdir.parseconfig#call:self.request.addfinalizer {lead}
we don't know what the test will do with this half-setup config
object and thus we make sure it gets unconfigured properly in any
case (otherwise capturing could still be active, for example)

## Testdir.parseconfigure {doc}
Return a new pytest configured Config instance.

        This returns a new :py:class:`_pytest.config.Config` instance like
        :py:meth:`parseconfig`, but also calls the pytest_configure hook.

        

## Testdir.getitem {doc}
Return the test item for a test function.

        This writes the source to a python file and runs pytest's collection on
        the resulting module, returning the test item for the requested
        function name.

        :param source: the module source

        :param funcname: the name of the test function for which to return a
            test item

        

## Testdir.getitems {doc}
Return all test items collected from the module.

        This writes the source to a python file and runs pytest's collection on
        the resulting module, returning all test items contained within.

        

## Testdir.getmodulecol {doc}
Return the module collection node for ``source``.

        This writes ``source`` to a file using :py:meth:`makepyfile` and then
        runs the pytest collection on it, returning the collection node for the
        test module.

        :param source: the source code of the module to collect

        :param configargs: any extra arguments to pass to
            :py:meth:`parseconfigure`

        :param withinit: whether to also write an ``__init__.py`` file to the
            same directory to ensure it is a package

        

## Testdir.collect_by_name {doc}
Return the collection node for name from the module collection.

        This will search a module collection node for a collection node
        matching the given name.

        :param modcol: a module collection node; see :py:meth:`getmodulecol`

        :param name: the name of the node to return

        

## Testdir.popen {doc}
Invoke subprocess.Popen.

        This calls subprocess.Popen making sure the current working directory
        is in the PYTHONPATH.

        You probably want to use :py:meth:`run` instead.

        

## Testdir.popen#assign:env["HOME"] {lead}
Do not load user config.

## Testdir.run {doc}
Run a command with arguments.

        Run a process using subprocess.Popen saving the stdout and stderr.

        :param args: the sequence of arguments to pass to `subprocess.Popen()`
        :param timeout: the period in seconds after which to timeout and raise
            :py:class:`Testdir.TimeoutExpired`
        :param stdin: optional standard input.  Bytes are being send, closing
            the pipe, otherwise it is passed through to ``popen``.
            Defaults to ``CLOSE_STDIN``, which translates to using a pipe
            (``subprocess.PIPE``) that gets closed.

        Returns a :py:class:`RunResult`.

        

## Testdir.runpython {doc}
Run a python script using sys.executable as interpreter.

        Returns a :py:class:`RunResult`.

        

## Testdir.runpython_c {doc}
Run python -c "command", return a :py:class:`RunResult`.

## Testdir.runpytest_subprocess {doc}
Run pytest as a subprocess with given arguments.

        Any plugins added to the :py:attr:`plugins` list will be added using the
        ``-p`` command line option.  Additionally ``--basetemp`` is used to put
        any temporary files and directories in a numbered directory prefixed
        with "runpytest-" to not conflict with the normal numbered pytest
        location for temporary files and directories.

        :param args: the sequence of arguments to pass to the pytest subprocess
        :param timeout: the period in seconds after which to timeout and raise
            :py:class:`Testdir.TimeoutExpired`

        Returns a :py:class:`RunResult`.
        

## Testdir.spawn_pytest {doc}
Run pytest using pexpect.

        This makes sure to use the right pytest and sets up the temporary
        directory locations.

        The pexpect child is returned.

        

## Testdir.spawn {doc}
Run a command using pexpect.

        The pexpect child is returned.

        

## LineComp.assert_contains_lines {doc}
Assert that lines2 are contained (linearly) in lines1.

        Return a list of extralines found.

        

## LineMatcher {doc}
Flexible matching of text.

    This is a convenience class to test large texts like the output of
    commands.

    The constructor takes a list of lines without their trailing newlines, i.e.
    ``text.splitlines()``.

    

## LineMatcher.str {doc}
Return the entire original text.

## LineMatcher.fnmatch_lines_random {doc}
Check lines exist in the output using in any order.

        Lines are checked using ``fnmatch.fnmatch``. The argument is a list of
        lines which have to occur in the output, in any order.

        

## LineMatcher.re_match_lines_random {doc}
Check lines exist in the output using ``re.match``, in any order.

        The argument is a list of lines which have to occur in the output, in
        any order.

        

## LineMatcher._match_lines_random {doc}
Check lines exist in the output.

        The argument is a list of lines which have to occur in the output, in
        any order.  Each line can contain glob whildcards.

        

## LineMatcher.get_lines_after {doc}
Return all lines following the given line in the text.

        The given line can contain glob wildcards.

        

## LineMatcher.fnmatch_lines {doc}
Search captured text for matching lines using ``fnmatch.fnmatch``.

        The argument is a list of lines which have to match and can use glob
        wildcards.  If they do not match a pytest.fail() is called.  The
        matches and non-matches are also printed on stdout.

        

## LineMatcher.re_match_lines {doc}
Search captured text for matching lines using ``re.match``.

        The argument is a list of lines which have to match using ``re.match``.
        If they do not match a pytest.fail() is called.

        The matches and non-matches are also printed on stdout.

        

## LineMatcher._match_lines {doc}
Underlying implementation of ``fnmatch_lines`` and ``re_match_lines``.

        :param list[str] lines2: list of string patterns to match. The actual
            format depends on ``match_func``
        :param match_func: a callable ``match_func(line, pattern)`` where line
            is the captured line from stdout/stderr and pattern is the matching
            pattern
        :param str match_nickname: the nickname for the match function that
            will be logged to stdout when a match occurs

        
