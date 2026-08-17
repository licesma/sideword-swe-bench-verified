---
style: sphinx
---

## <module> {doc}
Command line options, ini-file and conftest.py processing.

## ExitCode {doc}
Encodes the valid exit codes by pytest.

    Currently users and plugins may supply other exit codes as well.

    .. versionadded:: 5.0
    

## ExitCode.OK {lead}
: Tests passed.

## ExitCode.TESTS_FAILED {lead}
: Tests failed.

## ExitCode.INTERRUPTED {lead}
: pytest was interrupted.

## ExitCode.INTERNAL_ERROR {lead}
: An internal error got in the way.

## ExitCode.USAGE_ERROR {lead}
: pytest was misused.

## ExitCode.NO_TESTS_COLLECTED {lead}
: pytest couldn't find tests.

## filter_traceback_for_conftest_import_failure {doc}
Filter tracebacks entries which point to pytest internals or importlib.

    Make a special case for importlib because we use it to import test modules and conftest files
    in _pytest.pathlib.import_path.
    

## main {doc}
Perform an in-process test run.

    :param args: List of command line arguments.
    :param plugins: List of plugin objects to be auto-registered during initialization.

    :returns: An exit code.
    

## console_main {doc}
The CLI entry point of pytest.

    This function is not meant for programmable use; use `main()` instead.
    

## console_main#try {lead}
https://docs.python.org/3/library/signal.html#note-on-sigpipe

## console_main#try/except:BrokenPipeError/assign:devnull {lead}
Python flushes standard streams on exit; redirect remaining output
to devnull to avoid another BrokenPipeError at shutdown

## console_main#try/except:BrokenPipeError/return {trail}
Python exits with error code 1 on EPIPE

## cmdline {trail}
compatibility namespace

## filename_arg {doc}
Argparse type validator for filename arguments.

    :path: Path of filename.
    :optname: Name of the option.
    

## directory_arg {doc}
Argparse type validator for directory arguments.

    :path: Path of directory.
    :optname: Name of the option.
    

## essential_plugins {lead}
Plugins that cannot be disabled via "-p no:X" currently.

## essential_plugins#item:"helpconfig" {trail}
Provides -p.

## get_config#assign:pluginmanager {lead}
subsequent calls to main will create a fresh instance

## get_config#if:args is not None/call:pluginmanager.consider_preparse {lead}
Handle any "-p no:plugin" args.

## get_plugin_manager {doc}
Obtain a new instance of the
    :py:class:`pytest.PytestPluginManager`, with default plugins
    already loaded.

    This function can be used by integration with other tools, like hooking
    into pytest to run tests into an IDE.
    

## _get_directory {doc}
Get the directory of a path - itself if already a directory.

## PytestPluginManager {doc}
A :py:class:`pluggy.PluginManager <pluggy.PluginManager>` with
    additional pytest-specific functionality:

    * Loading plugins from the command line, ``PYTEST_PLUGINS`` env variable and
      ``pytest_plugins`` global variables found in plugins being loaded.
    * ``conftest.py`` loading during start-up.
    

## PytestPluginManager._conftest_plugins {lead}
-- State related to local conftest plugins.
All loaded conftest modules.

## PytestPluginManager._dirpath2confmods {lead}
All conftest modules applicable for a directory.
This includes the directory's own conftest modules as well
as those of its parent directories.

## PytestPluginManager._confcutdir {lead}
Cutoff directory above which conftests are no longer discovered.

## PytestPluginManager._noconftest {lead}
If set, conftest loading is skipped.

## PytestPluginManager._get_directory {lead}
_getconftestmodules()'s call to _get_directory() causes a stat
storm when it's called potentially thousands of times in a test
session (#9478), often with the same path, so cache it.

## PytestPluginManager.skipped_plugins {lead}
plugins that were explicitly skipped with pytest.skip
list of (module name, skip reason)
previously we would issue a warning when a plugin was skipped, but
since we refactored warnings as first citizens of Config, they are
just stored here to be used later.

## PytestPluginManager.rewrite_hook {lead}
Config._consider_importhook will set a real object if required.

## PytestPluginManager._configured {lead}
Used to know when we are importing conftests after the pytest_configure stage.

## PytestPluginManager.parse_hookimpl_opts#if:not name.startswith("pytest_") {lead}
pytest hooks are always prefixed with "pytest_",
so we avoid accessing possibly non-readable attributes
(see issue #1073).

## PytestPluginManager.parse_hookimpl_opts#if:name == "pytest_plugins" {lead}
Ignore names which can not be hooks.

## PytestPluginManager.parse_hookimpl_opts#if:not inspect.isroutine(method) {lead}
Consider only actual functions for hooks (#3775).

## PytestPluginManager.parse_hookimpl_opts#if:opts is None and name.startswith("pytest_") {lead}
Collect unmarked hooks as long as they have the `pytest_' prefix.

## PytestPluginManager.parse_hookimpl_opts#if:opts is not None/assign:known_marks {lead}
TODO: DeprecationWarning, people should use hookimpl
https://github.com/pytest-dev/pytest/issues/4562

## PytestPluginManager.parse_hookspec_opts#if:opts is None/if:name.startswith("pytest_")/assign:known_marks {lead}
todo: deprecate hookspec hacks
https://github.com/pytest-dev/pytest/issues/4562

## PytestPluginManager.getplugin#assign:plugin {lead}
Support deprecated naming because plugins (xdist e.g.) use it.

## PytestPluginManager.hasplugin {doc}
Return whether a plugin with the given name is registered.

## PytestPluginManager.pytest_configure {doc}
:meta private:

## PytestPluginManager.pytest_configure#call:config.addinivalue_line~1 {lead}
XXX now that the pluginmanager exposes hookimpl(tryfirst...)
we should remove tryfirst/trylast as markers.

## PytestPluginManager._set_initial_conftests {lead}

Internal API for local conftest plugin handling.


## PytestPluginManager._set_initial_conftests {doc}
Load initial conftest files given a preparsed "namespace".

        As conftest files may add their own command line options which have
        arguments ('--my-opt somepath') we might get some false positives.
        All builtin and 3rd party plugins will have been loaded, however, so
        common options will not confuse our logic here.
        

## PytestPluginManager._set_initial_conftests#for:testpath in testpaths/assign:i {lead}
remove node-id syntax

## PytestPluginManager._set_initial_conftests#for:testpath in testpaths/if:anchor.exists() {trail}
we found some file object

## PytestPluginManager._is_in_confcutdir {doc}
Whether a path is within the confcutdir.

        When false, should not load conftest.
        

## PytestPluginManager._try_load_conftest#if:anchor.is_dir() {lead}
let's also consider test* subdirs

## PytestPluginManager._getconftestmodules#assign:existing_clist {lead}
Optimization: avoid repeated searches in the same directory.
Assumes always called with same importmode and rootpath.

## PytestPluginManager._getconftestmodules#assign:clist {lead}
XXX these days we may rather want to use config.rootpath
and allow users to opt into looking into the rootdir parent
directories instead of requiring to specify confcutdir.

## PytestPluginManager.consider_preparse {lead}

API for bootstrapping plugin loading



## PytestPluginManager.consider_preparse {doc}
:meta private:

## PytestPluginManager.consider_pluginarg {doc}
:meta private:

## PytestPluginManager.consider_pluginarg#if:arg.startswith("no:")/if:name == "cacheprovider" {lead}
PR #4304: remove stepwise if cacheprovider is blocked.

## PytestPluginManager.consider_pluginarg#if:arg.startswith("no:")/else/if:self._name2plugin.get(name, -1) is None {lead}
Unblock the plugin.  None indicates that it has been blocked.
There is no interface with pluggy for this.

## PytestPluginManager.consider_conftest {doc}
:meta private:

## PytestPluginManager.consider_env {doc}
:meta private:

## PytestPluginManager.consider_module {doc}
:meta private:

## PytestPluginManager.import_plugin {doc}
Import a plugin with ``modname``.

        If ``consider_entry_points`` is True, entry point names are also
        considered to find a plugin.
        

## PytestPluginManager.import_plugin#assert:isinstance(modname, str) {lead}
Most often modname refers to builtin modules, e.g. "pytester",
"terminal" or "capture".  Those plugins are registered under their
basename for historic purposes but must be imported with the
_pytest prefix.

## _get_plugin_specs_as_list {doc}
Parse a plugins specification into a list of plugin names.

## _get_plugin_specs_as_list#if:specs is None {lead}
None means empty.

## _get_plugin_specs_as_list#if:isinstance(specs, types.ModuleType) {lead}
Workaround for #3899 - a submodule which happens to be called "pytest_plugins".

## _get_plugin_specs_as_list#if:isinstance(specs, str) {lead}
Comma-separated list.

## _get_plugin_specs_as_list#if:isinstance(specs, collections.abc.Sequence) {lead}
Direct specification.

## _iter_rewritable_modules {doc}
Given an iterable of file names in a source distribution, return the "names" that should
    be marked for assertion rewrite.

    For example the package "pytest_mock/__init__.py" should be added as "pytest_mock" in
    the assertion rewrite mechanism.

    This function has to deal with dist-info based distributions and egg based distributions
    (which are still very much in use for "editable" installs).

    Here are the file names as seen in a dist-info based distribution:

        pytest_mock/__init__.py
        pytest_mock/_version.py
        pytest_mock/plugin.py
        pytest_mock.egg-info/PKG-INFO

    Here are the file names as seen in an egg based distribution:

        src/pytest_mock/__init__.py
        src/pytest_mock/_version.py
        src/pytest_mock/plugin.py
        src/pytest_mock.egg-info/PKG-INFO
        LICENSE
        setup.py

    We have to take in account those two distribution flavors in order to determine which
    names should be considered for assertion rewriting.

    More information:
        https://github.com/pytest-dev/pytest-mock/issues/167
    

## _iter_rewritable_modules#for:fn in package_files/if:is_simple_module/if:module_name != "setup" {lead}
we ignore "setup.py" at the root of the distribution

## _iter_rewritable_modules#if:not seen_some/assign:new_package_files {lead}
At this point we did not find any packages or modules suitable for assertion
rewriting, so we try again by stripping the first path component (to account for
"src" based source trees for example).
This approach lets us have the common case continue to be fast, as egg-distributions
are rarer.

## Config {doc}
Access to configuration values, pluginmanager and plugin hooks.

    :param PytestPluginManager pluginmanager:
        A pytest PluginManager.

    :param InvocationParams invocation_params:
        Object containing parameters regarding the :func:`pytest.main`
        invocation.
    

## Config.InvocationParams {doc}
Holds parameters passed during :func:`pytest.main`.

        The object attributes are read-only.

        .. versionadded:: 5.1

        .. note::

            Note that the environment variable ``PYTEST_ADDOPTS`` and the ``addopts``
            ini option are handled by pytest, not being included in the ``args`` attribute.

            Plugins accessing ``InvocationParams`` must be aware of that.
        

## Config.ArgsSource {doc}
Indicates the source of the test arguments.

        .. versionadded:: 7.2
        

## Config.ArgsSource.ARGS {lead}
: Command line arguments.

## Config.ArgsSource.INCOVATION_DIR {lead}
: Invocation directory.

## Config.ArgsSource.TESTPATHS {lead}
: 'testpaths' configuration value.

## Config._store {lead}
Deprecated alias. Was never public. Can be removed in a few releases.

## Config.rootpath {doc}
The path to the :ref:`rootdir <rootdir>`.

        :type: pathlib.Path

        .. versionadded:: 6.1
        

## Config.inipath {doc}
The path to the :ref:`configfile <configfiles>`.

        :type: Optional[pathlib.Path]

        .. versionadded:: 6.1
        

## Config.add_cleanup {doc}
Add a function to be called when the config object gets out of
        use (usually coinciding with pytest_unconfigure).

## Config.pytest_cmdline_parse#try/except:UsageError/if:getattr(self.option, "version", False) or "--version" in args {lead}
Handle --version and --help here in a minimal fashion.
This gets done via helpconfig normally, but its
pytest_cmdline_main is not called in case of errors.

## Config.cwd_relative_nodeid#if:self.invocation_params.dir != self.rootpath {lead}
nodeid's are relative to the rootpath, compute relative to cwd.

## Config.fromdictargs {doc}
Constructor usable for subprocesses.

## Config._consider_importhook {doc}
Install the PEP 302 import hook if using assertion rewriting.

        Needs to parse the --assert=<mode> option from the commandline
        and find all the installed plugins to mark them for rewriting
        by the importhook.
        

## Config._mark_plugins_for_rewrite {doc}
Given an importhook, mark for rewrite any top-level
        modules or packages in the distribution package for
        all pytest plugins.

## Config._mark_plugins_for_rewrite#if:os.environ.get("PYTEST_DISABLE_PLUGIN_AUTOLOAD")/return {lead}
We don't autoload from setuptools entry points, no need to continue.

## Config._validate_args {doc}
Validate known args.

## Config._preparse#if:not os.environ.get("PYTEST_DISABLE_PLUGIN_AUTOLOAD")/call:self.pluginmanager.load_setuptools_entrypoints {lead}
Don't autoload from setuptools entry point. Only explicitly specified
plugins are going to be loaded.

## Config._preparse#try/except:ConftestImportFailure/if:self.known_args_namespace.help or self.known_args_namespace.version/call:self.issue_config_time_warning {lead}
we don't want to prevent --help/--version to work
so just let is pass and print a warning at the end

## Config.pytest_collection#yield {lead}
Validate invalid ini keys after collection is done so we take in account
options added by late-loading conftest files.

## Config._checkversion#if:minver/import:packaging.version {lead}
Imported lazily to improve start-up time.

## Config._validate_plugins#import:packaging.version {lead}
Imported lazily to improve start-up time.

## Config.parse#assert:not hasattr( self, "args" ) {lead}
Parse given cmdline arguments into this config object.

## Config.parse#call:self.hook.pytest_cmdline_preparse {lead}
XXX deprecated hook:

## Config.issue_config_time_warning {doc}
Issue and handle a warning during the "configure" stage.

        During ``pytest_configure`` we can't capture warnings using the ``catch_warnings_for_item``
        function because it is not possible to have hookwrappers around ``pytest_configure``.

        This function is mainly intended for plugins that need to issue warnings during
        ``pytest_configure`` (or similar stages).

        :param warning: The warning instance.
        :param stacklevel: stacklevel forwarded to warnings.warn.
        

## Config.addinivalue_line {doc}
Add a line to an ini-file option. The option must have been
        declared but might not yet be set in which case the line becomes
        the first line in its value.

## Config.addinivalue_line#call:x.append/arg:line {trail}
modifies the cached list inline

## Config.getini {doc}
Return configuration value from an :ref:`ini file <configfiles>`.

        If the specified name hasn't been registered through a prior
        :func:`parser.addini <pytest.Parser.addini>` call (usually from a
        plugin), a ValueError is raised.
        

## Config._getini_unknown_type {lead}
Meant for easy monkeypatching by legacypath plugin.
Can be inlined back (with no cover removed) once legacypath is gone.

## Config._getini#if:type == "paths" {lead}
Coerce the values based on types.

Note: some coercions are only required if we are reading from .ini files, because
the file format doesn't contain type information, but when reading from toml we will
get either str or list of str values (see _parse_ini_config_from_pyproject_toml).
For example:

  ini:
    a_line_list = "tests acceptance"
  in this case, we need to split the string to obtain a list of strings.

  toml:
    a_line_list = ["tests", "acceptance"]
  in this case, we already have a list ready to use.


## Config._getini#if:type == "paths"/assert:self.inipath is not None {lead}
TODO: This assert is probably not valid in all cases.

## Config._get_override_ini_value#for:ini_config in self._override_ini {lead}
override_ini is a list of "ini=value" options.
Always use the last item if multiple values are set for same ini-name,
e.g. -o foo=bar1 -o foo=bar2 will set foo to bar2.

## Config.getoption {doc}
Return command line option value.

        :param name: Name of the option.  You may also specify
            the literal ``--OPT`` option instead of the "dest" option name.
        :param default: Default value if no option of that name exists.
        :param skip: If True, raise pytest.skip if option does not exists
            or has a None value.
        

## Config.getvalue {doc}
Deprecated, use getoption() instead.

## Config.getvalueorskip {doc}
Deprecated, use getoption(skip=True) instead.

## create_terminal_writer {doc}
Create a TerminalWriter instance configured according to the options
    in the config object.

    Every code which requires a TerminalWriter object and has access to a
    config object should use this function.
    

## _strtobool {doc}
Convert a string representation of truth to True or False.

    True values are 'y', 'yes', 't', 'true', 'on', and '1'; false values
    are 'n', 'no', 'f', 'false', 'off', and '0'.  Raises ValueError if
    'val' is anything else.

    .. note:: Copied from distutils.util.
    

## parse_warning_filter {doc}
Parse a warnings filter string.

    This is copied from warnings._setoption with the following changes:

    * Does not apply the filter.
    * Escaping is optional.
    * Raises UsageError so we get nice error messages on failure.
    

## _resolve_warning_category {doc}

    Copied from warnings._getcategory, but changed so it lets exceptions (specially ImportErrors)
    propagate so we can get access to their tracebacks (#9218).
    

## apply_warning_filters {doc}
Applies pytest-configured filters to the warnings module

## apply_warning_filters#for:arg in config_filters {lead}
Filters should have this precedence: cmdline options, config.
Filters should be applied in the inverse order of precedence.
