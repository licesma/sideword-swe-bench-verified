---
style: plain
---

## <module> {doc}
 command line options, ini-file and conftest.py processing. 

## <module>#import:_pytest.hookspec {trail}
the extension point definitions

## main {doc}
 return exit code, after performing an in-process test run.

    :arg args: list of command line arguments.

    :arg plugins: list of plugin objects to be auto-registered during
                  initialization.
    

## cmdline {trail}
compatibility namespace

## filename_arg {doc}
 Argparse type validator for filename arguments.

    :path: path of filename
    :optname: name of the option
    

## directory_arg {doc}
Argparse type validator for directory arguments.

    :path: path of directory
    :optname: name of the option
    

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
    :py:class:`_pytest.config.PytestPluginManager`, with default plugins
    already loaded.

    This function can be used by integration with other tools, like hooking
    into pytest to run tests into an IDE.
    

## PytestPluginManager {doc}

    Overwrites :py:class:`pluggy.PluginManager <pluggy.PluginManager>` to add pytest-specific
    functionality:

    * loading plugins from the command line, ``PYTEST_PLUGINS`` env variable and
      ``pytest_plugins`` global variables found in plugins being loaded;
    * ``conftest.py`` loading during start-up;
    

## PytestPluginManager._dirpath2confmods {lead}
state related to local conftest plugins

## PytestPluginManager.rewrite_hook {lead}
Config._consider_importhook will set a real object if required.

## PytestPluginManager._configured {lead}
Used to know when we are importing conftests after the pytest_configure stage

## PytestPluginManager.addhooks {doc}

        .. deprecated:: 2.8

        Use :py:meth:`pluggy.PluginManager.add_hookspecs <PluginManager.add_hookspecs>`
        instead.
        

## PytestPluginManager.parse_hookimpl_opts#if:not name.startswith("pytest_") {lead}
pytest hooks are always prefixed with pytest_
so we avoid accessing possibly non-readable attributes
(see issue #1073)

## PytestPluginManager.parse_hookimpl_opts#if:name == "pytest_plugins" {lead}
ignore names which can not be hooks

## PytestPluginManager.parse_hookimpl_opts#if:not inspect.isroutine(method) {lead}
consider only actual functions for hooks (#3775)

## PytestPluginManager.parse_hookimpl_opts#if:opts is None and name.startswith("pytest_") {lead}
collect unmarked hooks as long as they have the `pytest_' prefix

## PytestPluginManager.parse_hookimpl_opts#if:opts is not None/assign:known_marks {lead}
TODO: DeprecationWarning, people should use hookimpl
https://github.com/pytest-dev/pytest/issues/4562

## PytestPluginManager.parse_hookspec_opts#if:opts is None/if:name.startswith("pytest_")/assign:known_marks {lead}
todo: deprecate hookspec hacks
https://github.com/pytest-dev/pytest/issues/4562

## PytestPluginManager.getplugin#return {lead}
support deprecated naming because plugins (xdist e.g.) use it

## PytestPluginManager.hasplugin {doc}
Return True if the plugin with the given name is registered.

## PytestPluginManager.pytest_configure#call:config.addinivalue_line~1 {lead}
XXX now that the pluginmanager exposes hookimpl(tryfirst...)
we should remove tryfirst/trylast as markers

## PytestPluginManager._set_initial_conftests {lead}

internal API for local conftest plugin handling


## PytestPluginManager._set_initial_conftests {doc}
 load initial conftest files given a preparsed "namespace".
            As conftest files may add their own command line options
            which have arguments ('--my-opt somepath') we might get some
            false positives.  All builtin and 3rd party plugins will have
            been loaded, however, so common options will not confuse our logic
            here.
        

## PytestPluginManager._set_initial_conftests#for:path in testpaths/assign:i {lead}
remove node-id syntax

## PytestPluginManager._set_initial_conftests#for:path in testpaths/if:exists(anchor) {trail}
we found some file object

## PytestPluginManager._try_load_conftest#if:anchor.check(dir=1) {lead}
let's also consider test* subdirs

## PytestPluginManager._getconftestmodules#if:six.PY2 {trail}
py2 is not using lru_cache.

## PytestPluginManager._getconftestmodules#assign:clist {lead}
XXX these days we may rather want to use config.rootdir
and allow users to opt into looking into the rootdir parent
directories instead of requiring to specify confcutdir

## PytestPluginManager._getconftestmodules#for:parent in directory.realpath().parts()/if:conftestpath.isfile()/assign:mod {lead}
Use realpath to avoid loading the same conftest twice
with build systems that create build directories containing
symlinks to actual files.

## PytestPluginManager.consider_preparse {lead}

API for bootstrapping plugin loading



## PytestPluginManager.consider_pluginarg#if:arg.startswith("no:")/if:name == "cacheprovider" {lead}
PR #4304 : remove stepwise if cacheprovider is blocked

## PytestPluginManager.consider_pluginarg#if:arg.startswith("no:")/else/if:self._name2plugin.get(name, -1) is None {lead}
Unblock the plugin.  None indicates that it has been blocked.
There is no interface with pluggy for this.

## PytestPluginManager.import_plugin {doc}

        Imports a plugin with ``modname``. If ``consider_entry_points`` is True, entry point
        names are also considered to find a plugin.
        

## PytestPluginManager.import_plugin#assert:isinstance(modname, six.string_types) {lead}
most often modname refers to builtin modules, e.g. "pytester",
"terminal" or "capture".  Those plugins are registered under their
basename for historic purposes but must be imported with the
_pytest prefix.

## _get_plugin_specs_as_list {doc}

    Parses a list of "plugin specs" and returns a list of plugin names.

    Plugin specs can be given as a list of strings separated by "," or already as a list/tuple in
    which case it is returned as a list. Specs can also be `None` in which case an
    empty list is returned.
    

## Config {doc}
 access to configuration values, pluginmanager and plugin hooks.  

## Config.option {lead}
: access to command line option as attributes.
: (deprecated), use :py:func:`getoption() <_pytest.config.Config.getoption>` instead

## Config.pluginmanager {lead}
: a pluginmanager instance

## Config.add_cleanup {doc}
 Add a function to be called when the config object gets out of
        use (usually coninciding with pytest_unconfigure).

## Config.pytest_cmdline_parse#try/except:UsageError/if:getattr(self.option, "version", False) or "--version" in args {lead}
Handle --version and --help here in a minimal fashion.
This gets done via helpconfig normally, but its
pytest_cmdline_main is not called in case of errors.

## Config.cwd_relative_nodeid#if:self.invocation_dir != self.rootdir {lead}
nodeid's are relative to the rootpath, compute relative to cwd

## Config.fromdictargs {doc}
 constructor useable for subprocesses. 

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

## Config._mark_plugins_for_rewrite#assign:metadata_files {lead}
'RECORD' available for plugins installed normally (pip install)
'SOURCES.txt' available for plugins installed in dev mode (pip install -e)
for installed plugins 'SOURCES.txt' returns an empty list, and vice-versa
so it shouldn't be an issue

## Config._validate_args {doc}
Validate known args.

## Config._preparse#if:not os.environ.get("PYTEST_DISABLE_PLUGIN_AUTOLOAD")/call:self.pluginmanager.load_setuptools_entrypoints {lead}
Don't autoload from setuptools entry point. Only explicitly specified
plugins are going to be loaded.

## Config._preparse#try/except:ConftestImportFailure/if:ns.help or ns.version/import:_pytest.warnings {lead}
we don't want to prevent --help/--version to work
so just let is pass and print a warning at the end

## Config.parse#assert:not hasattr( self, "args" ) {lead}
parse given cmdline arguments into this config object.

## Config.parse#call:self.hook.pytest_cmdline_preparse {lead}
XXX deprecated hook:

## Config.addinivalue_line {doc}
 add a line to an ini-file option. The option must have been
        declared but might not yet be set in which case the line becomes the
        the first line in its value. 

## Config.addinivalue_line#call:x.append/arg:line {trail}
modifies the cached list inline

## Config.getini {doc}
 return configuration value from an :ref:`ini file <inifiles>`. If the
        specified name hasn't been registered through a prior
        :py:func:`parser.addini <_pytest.config.Parser.addini>`
        call (usually from a plugin), a ValueError is raised. 

## Config._get_override_ini_value#for:ini_config in self._override_ini {lead}
override_ini is a list of "ini=value" options
always use the last item if multiple values are set for same ini-name,
e.g. -o foo=bar1 -o foo=bar2 will set foo to bar2

## Config.getoption {doc}
 return command line option value.

        :arg name: name of the option.  You may also specify
            the literal ``--OPT`` option instead of the "dest" option name.
        :arg default: default value if no option of that name exists.
        :arg skip: if True raise pytest.skip if option does not exists
            or has a None value.
        

## Config.getvalue {doc}
 (deprecated, use getoption()) 

## Config.getvalueorskip {doc}
 (deprecated, use getoption(skip=True)) 

## setns#for:name, value in dic.items()/if:isinstance(value, dict)/else/call:setattr~2 {lead}
if obj != pytest:
   pytest.__all__.append(name)

## create_terminal_writer {doc}
Create a TerminalWriter instance configured according to the options
    in the config object. Every code which requires a TerminalWriter object
    and has access to a config object should use this function.
    

## _strtobool {doc}
Convert a string representation of truth to true (1) or false (0).

    True values are 'y', 'yes', 't', 'true', 'on', and '1'; false values
    are 'n', 'no', 'f', 'false', 'off', and '0'.  Raises ValueError if
    'val' is anything else.

    .. note:: copied from distutils.util
    
