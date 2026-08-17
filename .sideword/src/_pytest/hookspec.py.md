---
style: sphinx
---

## <module> {doc}
Hook specifications for pytest plugins which are invoked by pytest itself
and by builtin plugins.

## pytest_addhooks#decorator:hookspec {lead}
-------------------------------------------------------------------------
Initialization hooks called for every plugin
-------------------------------------------------------------------------

## pytest_addhooks {doc}
Called at plugin registration time to allow adding new hooks via a call to
    ``pluginmanager.add_hookspecs(module_or_class, prefix)``.

    :param pytest.PytestPluginManager pluginmanager: The pytest plugin manager.

    .. note::
        This hook is incompatible with ``hookwrapper=True``.
    

## pytest_plugin_registered {doc}
A new pytest plugin got registered.

    :param plugin: The plugin module or instance.
    :param pytest.PytestPluginManager manager: pytest plugin manager.

    .. note::
        This hook is incompatible with ``hookwrapper=True``.
    

## pytest_addoption {doc}
Register argparse-style options and ini-style config values,
    called once at the beginning of a test run.

    .. note::

        This function should be implemented only in plugins or ``conftest.py``
        files situated at the tests root directory due to how pytest
        :ref:`discovers plugins during startup <pluginorder>`.

    :param pytest.Parser parser:
        To add command line options, call
        :py:func:`parser.addoption(...) <pytest.Parser.addoption>`.
        To add ini-file values call :py:func:`parser.addini(...)
        <pytest.Parser.addini>`.

    :param pytest.PytestPluginManager pluginmanager:
        The pytest plugin manager, which can be used to install :py:func:`hookspec`'s
        or :py:func:`hookimpl`'s and allow one plugin to call another plugin's hooks
        to change how command line options are added.

    Options can later be accessed through the
    :py:class:`config <pytest.Config>` object, respectively:

    - :py:func:`config.getoption(name) <pytest.Config.getoption>` to
      retrieve the value of a command line option.

    - :py:func:`config.getini(name) <pytest.Config.getini>` to retrieve
      a value read from an ini-style file.

    The config object is passed around on many internal objects via the ``.config``
    attribute or can be retrieved as the ``pytestconfig`` fixture.

    .. note::
        This hook is incompatible with ``hookwrapper=True``.
    

## pytest_configure {doc}
Allow plugins and conftest files to perform initial configuration.

    This hook is called for every plugin and initial conftest file
    after command line options have been parsed.

    After that, the hook is called for other conftest files as they are
    imported.

    .. note::
        This hook is incompatible with ``hookwrapper=True``.

    :param pytest.Config config: The pytest config object.
    

## pytest_cmdline_parse#decorator:hookspec {lead}
-------------------------------------------------------------------------
Bootstrapping hooks called for plugins registered early enough:
internal and 3rd party plugins.
-------------------------------------------------------------------------

## pytest_cmdline_parse {doc}
Return an initialized config object, parsing the specified args.

    Stops at first non-None result, see :ref:`firstresult`.

    .. note::
        This hook will only be called for plugin classes passed to the
        ``plugins`` arg when using `pytest.main`_ to perform an in-process
        test run.

    :param pytest.PytestPluginManager pluginmanager: The pytest plugin manager.
    :param List[str] args: List of arguments passed on the command line.
    

## pytest_cmdline_preparse {doc}
(**Deprecated**) modify command line arguments before option parsing.

    This hook is considered deprecated and will be removed in a future pytest version. Consider
    using :hook:`pytest_load_initial_conftests` instead.

    .. note::
        This hook will not be called for ``conftest.py`` files, only for setuptools plugins.

    :param pytest.Config config: The pytest config object.
    :param List[str] args: Arguments passed on the command line.
    

## pytest_cmdline_main {doc}
Called for performing the main command line action. The default
    implementation will invoke the configure hooks and runtest_mainloop.

    Stops at first non-None result, see :ref:`firstresult`.

    :param pytest.Config config: The pytest config object.
    

## pytest_load_initial_conftests {doc}
Called to implement the loading of initial conftest files ahead
    of command line option parsing.

    .. note::
        This hook will not be called for ``conftest.py`` files, only for setuptools plugins.

    :param pytest.Config early_config: The pytest config object.
    :param List[str] args: Arguments passed on the command line.
    :param pytest.Parser parser: To add command line options.
    

## pytest_collection#decorator:hookspec {lead}
-------------------------------------------------------------------------
collection hooks
-------------------------------------------------------------------------

## pytest_collection {doc}
Perform the collection phase for the given session.

    Stops at first non-None result, see :ref:`firstresult`.
    The return value is not used, but only stops further processing.

    The default collection phase is this (see individual hooks for full details):

    1. Starting from ``session`` as the initial collector:

      1. ``pytest_collectstart(collector)``
      2. ``report = pytest_make_collect_report(collector)``
      3. ``pytest_exception_interact(collector, call, report)`` if an interactive exception occurred
      4. For each collected node:

        1. If an item, ``pytest_itemcollected(item)``
        2. If a collector, recurse into it.

      5. ``pytest_collectreport(report)``

    2. ``pytest_collection_modifyitems(session, config, items)``

      1. ``pytest_deselected(items)`` for any deselected items (may be called multiple times)

    3. ``pytest_collection_finish(session)``
    4. Set ``session.items`` to the list of collected items
    5. Set ``session.testscollected`` to the number of collected items

    You can implement this hook to only perform some action before collection,
    for example the terminal plugin uses it to start displaying the collection
    counter (and returns `None`).

    :param pytest.Session session: The pytest session object.
    

## pytest_collection_modifyitems {doc}
Called after collection has been performed. May filter or re-order
    the items in-place.

    :param pytest.Session session: The pytest session object.
    :param pytest.Config config: The pytest config object.
    :param List[pytest.Item] items: List of item objects.
    

## pytest_collection_finish {doc}
Called after collection has been performed and modified.

    :param pytest.Session session: The pytest session object.
    

## pytest_ignore_collect {doc}
Return True to prevent considering this path for collection.

    This hook is consulted for all files and directories prior to calling
    more specific hooks.

    Stops at first non-None result, see :ref:`firstresult`.

    :param pathlib.Path collection_path : The path to analyze.
    :param LEGACY_PATH path: The path to analyze (deprecated).
    :param pytest.Config config: The pytest config object.

    .. versionchanged:: 7.0.0
        The ``collection_path`` parameter was added as a :class:`pathlib.Path`
        equivalent of the ``path`` parameter. The ``path`` parameter
        has been deprecated.
    

## pytest_collect_file {doc}
Create a Collector for the given path, or None if not relevant.

    The new node needs to have the specified ``parent`` as a parent.

    :param pathlib.Path file_path: The path to analyze.
    :param LEGACY_PATH path: The path to collect (deprecated).

    .. versionchanged:: 7.0.0
        The ``file_path`` parameter was added as a :class:`pathlib.Path`
        equivalent of the ``path`` parameter. The ``path`` parameter
        has been deprecated.
    

## pytest_collectstart {lead}
logging hooks for collection

## pytest_collectstart {doc}
Collector starts collecting.

## pytest_itemcollected {doc}
We just collected a test item.

## pytest_collectreport {doc}
Collector finished collecting.

## pytest_deselected {doc}
Called for deselected test items, e.g. by keyword.

    May be called multiple times.
    

## pytest_make_collect_report {doc}
Perform :func:`collector.collect() <pytest.Collector.collect>` and return
    a :class:`~pytest.CollectReport`.

    Stops at first non-None result, see :ref:`firstresult`.
    

## pytest_pycollect_makemodule#decorator:hookspec {lead}
-------------------------------------------------------------------------
Python test function related hooks
-------------------------------------------------------------------------

## pytest_pycollect_makemodule {doc}
Return a Module collector or None for the given path.

    This hook will be called for each matching test module path.
    The pytest_collect_file hook needs to be used if you want to
    create test modules for files that do not match as a test module.

    Stops at first non-None result, see :ref:`firstresult`.

    :param pathlib.Path module_path: The path of the module to collect.
    :param LEGACY_PATH path: The path of the module to collect (deprecated).

    .. versionchanged:: 7.0.0
        The ``module_path`` parameter was added as a :class:`pathlib.Path`
        equivalent of the ``path`` parameter.

        The ``path`` parameter has been deprecated in favor of ``fspath``.
    

## pytest_pycollect_makeitem {doc}
Return a custom item/collector for a Python object in a module, or None.

    Stops at first non-None result, see :ref:`firstresult`.
    

## pytest_pyfunc_call {doc}
Call underlying test function.

    Stops at first non-None result, see :ref:`firstresult`.
    

## pytest_generate_tests {doc}
Generate (multiple) parametrized calls to a test function.

## pytest_make_parametrize_id {doc}
Return a user-friendly string representation of the given ``val``
    that will be used by @pytest.mark.parametrize calls, or None if the hook
    doesn't know about ``val``.

    The parameter name is available as ``argname``, if required.

    Stops at first non-None result, see :ref:`firstresult`.

    :param pytest.Config config: The pytest config object.
    :param val: The parametrized value.
    :param str argname: The automatic parameter name produced by pytest.
    

## pytest_runtestloop#decorator:hookspec {lead}
-------------------------------------------------------------------------
runtest related hooks
-------------------------------------------------------------------------

## pytest_runtestloop {doc}
Perform the main runtest loop (after collection finished).

    The default hook implementation performs the runtest protocol for all items
    collected in the session (``session.items``), unless the collection failed
    or the ``collectonly`` pytest option is set.

    If at any point :py:func:`pytest.exit` is called, the loop is
    terminated immediately.

    If at any point ``session.shouldfail`` or ``session.shouldstop`` are set, the
    loop is terminated after the runtest protocol for the current item is finished.

    :param pytest.Session session: The pytest session object.

    Stops at first non-None result, see :ref:`firstresult`.
    The return value is not used, but only stops further processing.
    

## pytest_runtest_protocol {doc}
Perform the runtest protocol for a single test item.

    The default runtest protocol is this (see individual hooks for full details):

    - ``pytest_runtest_logstart(nodeid, location)``

    - Setup phase:
        - ``call = pytest_runtest_setup(item)`` (wrapped in ``CallInfo(when="setup")``)
        - ``report = pytest_runtest_makereport(item, call)``
        - ``pytest_runtest_logreport(report)``
        - ``pytest_exception_interact(call, report)`` if an interactive exception occurred

    - Call phase, if the the setup passed and the ``setuponly`` pytest option is not set:
        - ``call = pytest_runtest_call(item)`` (wrapped in ``CallInfo(when="call")``)
        - ``report = pytest_runtest_makereport(item, call)``
        - ``pytest_runtest_logreport(report)``
        - ``pytest_exception_interact(call, report)`` if an interactive exception occurred

    - Teardown phase:
        - ``call = pytest_runtest_teardown(item, nextitem)`` (wrapped in ``CallInfo(when="teardown")``)
        - ``report = pytest_runtest_makereport(item, call)``
        - ``pytest_runtest_logreport(report)``
        - ``pytest_exception_interact(call, report)`` if an interactive exception occurred

    - ``pytest_runtest_logfinish(nodeid, location)``

    :param item: Test item for which the runtest protocol is performed.
    :param nextitem: The scheduled-to-be-next test item (or None if this is the end my friend).

    Stops at first non-None result, see :ref:`firstresult`.
    The return value is not used, but only stops further processing.
    

## pytest_runtest_logstart {doc}
Called at the start of running the runtest protocol for a single item.

    See :hook:`pytest_runtest_protocol` for a description of the runtest protocol.

    :param str nodeid: Full node ID of the item.
    :param location: A tuple of ``(filename, lineno, testname)``.
    

## pytest_runtest_logfinish {doc}
Called at the end of running the runtest protocol for a single item.

    See :hook:`pytest_runtest_protocol` for a description of the runtest protocol.

    :param str nodeid: Full node ID of the item.
    :param location: A tuple of ``(filename, lineno, testname)``.
    

## pytest_runtest_setup {doc}
Called to perform the setup phase for a test item.

    The default implementation runs ``setup()`` on ``item`` and all of its
    parents (which haven't been setup yet). This includes obtaining the
    values of fixtures required by the item (which haven't been obtained
    yet).
    

## pytest_runtest_call {doc}
Called to run the test for test item (the call phase).

    The default implementation calls ``item.runtest()``.
    

## pytest_runtest_teardown {doc}
Called to perform the teardown phase for a test item.

    The default implementation runs the finalizers and calls ``teardown()``
    on ``item`` and all of its parents (which need to be torn down). This
    includes running the teardown phase of fixtures required by the item (if
    they go out of scope).

    :param nextitem:
        The scheduled-to-be-next test item (None if no further test item is
        scheduled). This argument is used to perform exact teardowns, i.e.
        calling just enough finalizers so that nextitem only needs to call
        setup functions.
    

## pytest_runtest_makereport {doc}
Called to create a :class:`~pytest.TestReport` for each of
    the setup, call and teardown runtest phases of a test item.

    See :hook:`pytest_runtest_protocol` for a description of the runtest protocol.

    :param call: The :class:`~pytest.CallInfo` for the phase.

    Stops at first non-None result, see :ref:`firstresult`.
    

## pytest_runtest_logreport {doc}
Process the :class:`~pytest.TestReport` produced for each
    of the setup, call and teardown runtest phases of an item.

    See :hook:`pytest_runtest_protocol` for a description of the runtest protocol.
    

## pytest_report_to_serializable {doc}
Serialize the given report object into a data structure suitable for
    sending over the wire, e.g. converted to JSON.

## pytest_report_from_serializable {doc}
Restore a report object previously serialized with
    :hook:`pytest_report_to_serializable`.

## pytest_fixture_setup#decorator:hookspec {lead}
-------------------------------------------------------------------------
Fixture related hooks
-------------------------------------------------------------------------

## pytest_fixture_setup {doc}
Perform fixture setup execution.

    :returns: The return value of the call to the fixture function.

    Stops at first non-None result, see :ref:`firstresult`.

    .. note::
        If the fixture function returns None, other implementations of
        this hook function will continue to be called, according to the
        behavior of the :ref:`firstresult` option.
    

## pytest_fixture_post_finalizer {doc}
Called after fixture teardown, but before the cache is cleared, so
    the fixture result ``fixturedef.cached_result`` is still available (not
    ``None``).

## pytest_sessionstart {lead}
-------------------------------------------------------------------------
test session related hooks
-------------------------------------------------------------------------

## pytest_sessionstart {doc}
Called after the ``Session`` object has been created and before performing collection
    and entering the run test loop.

    :param pytest.Session session: The pytest session object.
    

## pytest_sessionfinish {doc}
Called after whole test run finished, right before returning the exit status to the system.

    :param pytest.Session session: The pytest session object.
    :param int exitstatus: The status which pytest will return to the system.
    

## pytest_unconfigure {doc}
Called before test process is exited.

    :param pytest.Config config: The pytest config object.
    

## pytest_assertrepr_compare {lead}
-------------------------------------------------------------------------
hooks for customizing the assert methods
-------------------------------------------------------------------------

## pytest_assertrepr_compare {doc}
Return explanation for comparisons in failing assert expressions.

    Return None for no custom explanation, otherwise return a list
    of strings. The strings will be joined by newlines but any newlines
    *in* a string will be escaped. Note that all but the first line will
    be indented slightly, the intention is for the first line to be a summary.

    :param pytest.Config config: The pytest config object.
    

## pytest_assertion_pass {doc}
Called whenever an assertion passes.

    .. versionadded:: 5.0

    Use this hook to do some processing after a passing assertion.
    The original assertion information is available in the `orig` string
    and the pytest introspected assertion information is available in the
    `expl` string.

    This hook must be explicitly enabled by the ``enable_assertion_pass_hook``
    ini-file option:

    .. code-block:: ini

        [pytest]
        enable_assertion_pass_hook=true

    You need to **clean the .pyc** files in your project directory and interpreter libraries
    when enabling this option, as assertions will require to be re-written.

    :param pytest.Item item: pytest item object of current test.
    :param int lineno: Line number of the assert statement.
    :param str orig: String with the original assertion.
    :param str expl: String with the assert explanation.
    

## pytest_report_header {lead}
-------------------------------------------------------------------------
Hooks for influencing reporting (invoked from _pytest_terminal).
-------------------------------------------------------------------------

## pytest_report_header {doc}
Return a string or list of strings to be displayed as header info for terminal reporting.

    :param pytest.Config config: The pytest config object.
    :param Path start_path: The starting dir.
    :param LEGACY_PATH startdir: The starting dir (deprecated).

    .. note::

        Lines returned by a plugin are displayed before those of plugins which
        ran before it.
        If you want to have your line(s) displayed first, use
        :ref:`trylast=True <plugin-hookorder>`.

    .. note::

        This function should be implemented only in plugins or ``conftest.py``
        files situated at the tests root directory due to how pytest
        :ref:`discovers plugins during startup <pluginorder>`.

    .. versionchanged:: 7.0.0
        The ``start_path`` parameter was added as a :class:`pathlib.Path`
        equivalent of the ``startdir`` parameter. The ``startdir`` parameter
        has been deprecated.
    

## pytest_report_collectionfinish {doc}
Return a string or list of strings to be displayed after collection
    has finished successfully.

    These strings will be displayed after the standard "collected X items" message.

    .. versionadded:: 3.2

    :param pytest.Config config: The pytest config object.
    :param Path start_path: The starting dir.
    :param LEGACY_PATH startdir: The starting dir (deprecated).
    :param items: List of pytest items that are going to be executed; this list should not be modified.

    .. note::

        Lines returned by a plugin are displayed before those of plugins which
        ran before it.
        If you want to have your line(s) displayed first, use
        :ref:`trylast=True <plugin-hookorder>`.

    .. versionchanged:: 7.0.0
        The ``start_path`` parameter was added as a :class:`pathlib.Path`
        equivalent of the ``startdir`` parameter. The ``startdir`` parameter
        has been deprecated.
    

## pytest_report_teststatus {doc}
Return result-category, shortletter and verbose word for status
    reporting.

    The result-category is a category in which to count the result, for
    example "passed", "skipped", "error" or the empty string.

    The shortletter is shown as testing progresses, for example ".", "s",
    "E" or the empty string.

    The verbose word is shown as testing progresses in verbose mode, for
    example "PASSED", "SKIPPED", "ERROR" or the empty string.

    pytest may style these implicitly according to the report outcome.
    To provide explicit styling, return a tuple for the verbose word,
    for example ``"rerun", "R", ("RERUN", {"yellow": True})``.

    :param report: The report object whose status is to be returned.
    :param config: The pytest config object.

    Stops at first non-None result, see :ref:`firstresult`.
    

## pytest_terminal_summary {doc}
Add a section to terminal summary reporting.

    :param _pytest.terminal.TerminalReporter terminalreporter: The internal terminal reporter object.
    :param int exitstatus: The exit status that will be reported back to the OS.
    :param pytest.Config config: The pytest config object.

    .. versionadded:: 4.2
        The ``config`` parameter.
    

## pytest_warning_recorded {doc}
Process a warning captured by the internal pytest warnings plugin.

    :param warnings.WarningMessage warning_message:
        The captured warning. This is the same object produced by :py:func:`warnings.catch_warnings`, and contains
        the same attributes as the parameters of :py:func:`warnings.showwarning`.

    :param str when:
        Indicates when the warning was captured. Possible values:

        * ``"config"``: during pytest configuration/initialization stage.
        * ``"collect"``: during test collection.
        * ``"runtest"``: during test execution.

    :param str nodeid:
        Full id of the item.

    :param tuple|None location:
        When available, holds information about the execution context of the captured
        warning (filename, linenumber, function). ``function`` evaluates to <module>
        when the execution context is at the module level.

    .. versionadded:: 6.0
    

## pytest_markeval_namespace {lead}
-------------------------------------------------------------------------
Hooks for influencing skipping
-------------------------------------------------------------------------

## pytest_markeval_namespace {doc}
Called when constructing the globals dictionary used for
    evaluating string conditions in xfail/skipif markers.

    This is useful when the condition for a marker requires
    objects that are expensive or impossible to obtain during
    collection time, which is required by normal boolean
    conditions.

    .. versionadded:: 6.2

    :param pytest.Config config: The pytest config object.
    :returns: A dictionary of additional globals to add.
    

## pytest_internalerror {lead}
-------------------------------------------------------------------------
error handling and internal debugging hooks
-------------------------------------------------------------------------

## pytest_internalerror {doc}
Called for internal errors.

    Return True to suppress the fallback handling of printing an
    INTERNALERROR message directly to sys.stderr.
    

## pytest_keyboard_interrupt {doc}
Called for keyboard interrupt.

## pytest_exception_interact {doc}
Called when an exception was raised which can potentially be
    interactively handled.

    May be called during collection (see :hook:`pytest_make_collect_report`),
    in which case ``report`` is a :class:`CollectReport`.

    May be called during runtest of an item (see :hook:`pytest_runtest_protocol`),
    in which case ``report`` is a :class:`TestReport`.

    This hook is not called if the exception that was raised is an internal
    exception like ``skip.Exception``.
    

## pytest_enter_pdb {doc}
Called upon pdb.set_trace().

    Can be used by plugins to take special action just before the python
    debugger enters interactive mode.

    :param pytest.Config config: The pytest config object.
    :param pdb.Pdb pdb: The Pdb instance.
    

## pytest_leave_pdb {doc}
Called when leaving pdb (e.g. with continue after pdb.set_trace()).

    Can be used by plugins to take special action just after the python
    debugger leaves interactive mode.

    :param pytest.Config config: The pytest config object.
    :param pdb.Pdb pdb: The Pdb instance.
    
