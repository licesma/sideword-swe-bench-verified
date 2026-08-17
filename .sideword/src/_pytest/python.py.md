---
style: sphinx
---

## <module> {doc}
 Python test discovery, setup and run of test functions. 

## pytest_generate_tests#assign:alt_spellings {lead}
those alternative spellings are common - raise a specific error to alert
the user

## path_matches_patterns {doc}
Returns True if the given py.path.local matches one of the patterns in the list of globs given

## pytest_pycollect_makeitem#if:safe_isclass(obj) {lead}
nothing was collected elsewhere, let's do it here

## pytest_pycollect_makeitem#if:safe_isclass(obj)/elif:collector.istestfunction(obj, name)/assign:obj {lead}
mock seems to store unbound methods (issue473), normalize it

## pytest_pycollect_makeitem#if:safe_isclass(obj)/elif:collector.istestfunction(obj, name)/if:not (isfunction(obj) or isfunction(get_real_func(obj))) {lead}
We need to try and unwrap the function if it's a functools.partial
or a funtools.wrapped.
We musn't if it's been wrapped with mock.patch (python 2 only)

## PyobjMixin.obj~1 {doc}
Underlying Python object.

## PyobjMixin.obj~1#if:obj is None/if:self._ALLOW_MARKERS {lead}
XXX evil hack
used to avoid Instance collector marker duplication

## PyobjMixin._getobj {doc}
Gets the underlying Python object. May be overwritten by subclasses.

## PyobjMixin.getmodpath {doc}
 return python path relative to the containing module. 

## PyobjMixin.reportinfo#assign:obj {lead}
XXX caching?

## PyobjMixin.reportinfo#if:isinstance(compat_co_firstlineno, int)/assign:fspath {lead}
nose compatibility

## PyCollector.isnosetest {doc}
 Look for the __test__ attribute, which is applied by the
        @nose.tools.istest decorator
        

## PyCollector.isnosetest#return {lead}
We explicitly check for "is True" here to not mistakenly treat
classes with a custom __getattr__ returning something truthy (like a
function) as test classes.

## PyCollector.istestfunction#if:self.funcnamefilter(name) or self.isnosetest(obj)/if:isinstance(obj, staticmethod)/assign:obj {lead}
static methods need to be unwrapped

## PyCollector._matches_prefix_or_glob_option {doc}

        checks if the given name matches the prefix or glob-pattern defined
        in ini configuration.
        

## PyCollector._matches_prefix_or_glob_option#for:option in self.config.getini(option_name)/if:name.startswith(option)/elif:("*" in option or "?" in option or "[" in option) and fnmatch.fnmatch( name, option ) {lead}
check that name looks like a glob-string before calling fnmatch
because this is called for every name in each collected module,
and fnmatch is somewhat expensive to call

## PyCollector.collect#assign:dicts {lead}
NB. we avoid random getattrs and peek in the __dict__ instead
(XXX originally introduced from a PyPy need, still true?)

## PyCollector._makeitem#return {lead}
assert self.ihook.fspath == self.fspath, self

## PyCollector._genfunctions#if:not metafunc._calls/else/call:fixtures.add_funcarg_pseudo_fixture_def {lead}
add funcargs() as fixturedefs to fixtureinfo.arg2fixturedefs

## PyCollector._genfunctions#if:not metafunc._calls/else/call:fixtureinfo.prune_dependency_tree {lead}
add_funcarg_pseudo_fixture_def may have shadowed some fixtures
with direct parametrization, so make sure we update what the
function really needs.

## Module {doc}
 Collector for test classes and functions. 

## Module._inject_setup_module_fixture {doc}
Injects a hidden autouse, module scoped fixture into the collected module object
        that invokes setUpModule/tearDownModule if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Module._inject_setup_function_fixture {doc}
Injects a hidden autouse, function scoped fixture into the collected module object
        that invokes setup_function/teardown_function if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Module._inject_setup_function_fixture.xunit_setup_function_fixture#if:request.instance is not None/yield {lead}
in this case we are bound to an instance, so we need to let
setup_method handle this

## Module._importtestmodule#assign:importmode {lead}
we assume we are only called once per module

## Package.setup#assign:setup_module {lead}
not using fixtures to call setup_module here because autouse fixtures
from packages are not called automatically (#4085)

## Package.gethookproxy#assign:pm {lead}
check if we have the common case of running
hooks with all conftest.py filesall conftest.py

## Package.gethookproxy#if:remove_mods/assign:proxy {lead}
one or more conftests are not in use at this fspath

## Package.gethookproxy#if:remove_mods/else/assign:proxy {lead}
all plugis are active for this fspath

## Package._collectfile#if:self.fspath == path {trail}
__init__.py

## Package.collect#for:path in this_path.visit(rec=self._recurse, bf=True, sort=True)/assign:is_file {lead}
We will visit our own __init__.py file, in which case we skip it.

## Package.collect#for:path in this_path.visit(rec=self._recurse, bf=True, sort=True)/if:is_file~2/elif:not path.isdir()/continue {lead}
Broken symlink or invalid/missing file.

## _get_xunit_setup_teardown {doc}

    Return a callable to perform xunit-style setup or teardown if
    the function exists in the ``holder`` object.
    The ``param_obj`` parameter is the parameter which will be passed to the function
    when the callable is called without arguments, defaults to the ``holder`` object.
    Return ``None`` if a suitable callable is not found.
    

## _get_xunit_setup_teardown#assign:param_obj {lead}
TODO: only needed because of Package!

## _call_with_optional_argument {doc}
Call the given function with the given argument if func accepts one argument, otherwise
    calls func without arguments

## _get_non_fixture_func {doc}
Return the attribute from the given object to be used as a setup/teardown
    xunit-style function, but only if not marked as a fixture to
    avoid calling it twice.
    

## Class {doc}
 Collector for test methods. 

## Class._inject_setup_class_fixture {doc}
Injects a hidden autouse, class scoped fixture into the collected class object
        that invokes setup_class/teardown_class if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Class._inject_setup_method_fixture {doc}
Injects a hidden autouse, function scoped fixture into the collected class object
        that invokes setup_method/teardown_method if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Instance._ALLOW_MARKERS {trail}
hack, destroy later

## Instance._ALLOW_MARKERS {post}
instances share the object with their parents in a way
that duplicates markers instances if not taken out
can be removed at node structure reorganization time

## FunctionMixin {doc}
 mixin for the code common to Function and Generator.
    

## FunctionMixin.setup {doc}
 perform setup for this test function. 

## FunctionMixin._prunetraceback#if:hasattr(self, "_obj") and not self.config.getoption("fulltrace", False)/if:self.config.getoption("tbstyle", "auto") == "auto" {lead}
issue364: mark all but first and last frames to
only show a single-line message for each frame

## CallSpec2._arg2scopenum {trail}
used for sorting parametrized resources

## Metafunc {doc}

    Metafunc objects are passed to the :func:`pytest_generate_tests <_pytest.hookspec.pytest_generate_tests>` hook.
    They help to inspect a test function and to generate tests according to
    test configuration or values specified in the class or module where a
    test function is defined.
    

## Metafunc.config {lead}
: access to the :class:`_pytest.config.Config` object for the test session

## Metafunc.module {lead}
: the module object where the test function is defined in.

## Metafunc.function {lead}
: underlying python test function

## Metafunc.fixturenames {lead}
: set of fixture names required by the test function

## Metafunc.cls {lead}
: class object where the test function is defined in or ``None``.

## Metafunc.parametrize {doc}
 Add new invocations to the underlying test function using the list
        of argvalues for the given argnames.  Parametrization is performed
        during the collection phase.  If you need to setup expensive resources
        see about setting indirect to do it rather at test setup time.

        :arg argnames: a comma-separated string denoting one or more argument
                       names, or a list/tuple of argument strings.

        :arg argvalues: The list of argvalues determines how often a
            test is invoked with different argument values.  If only one
            argname was specified argvalues is a list of values.  If N
            argnames were specified, argvalues must be a list of N-tuples,
            where each tuple-element specifies a value for its respective
            argname.

        :arg indirect: The list of argnames or boolean. A list of arguments'
            names (subset of argnames). If True the list contains all names from
            the argnames. Each argvalue corresponding to an argname in this list will
            be passed as request.param to its respective argname fixture
            function so that it can perform more expensive setups during the
            setup phase of a test rather than at collection time.

        :arg ids: list of string ids, or a callable.
            If strings, each is corresponding to the argvalues so that they are
            part of the test id. If None is given as id of specific test, the
            automatically generated id for that argument will be used.
            If callable, it should take one argument (a single argvalue) and return
            a string or return None. If None, the automatically generated id for that
            argument will be used.
            If no ids are provided they will be generated automatically from
            the argvalues.

        :arg scope: if specified it denotes the scope of the parameters.
            The scope is used for grouping tests by parameter instances.
            It will also override any fixture-function defined scope, allowing
            to set a dynamic scope using test context or configuration.
        

## Metafunc.parametrize#assign:newcalls {lead}
create the new calls: if we are parametrize() multiple times (by applying the decorator
more than once) then we accumulate those calls generating the cartesian product
of all calls

## Metafunc._resolve_arg_ids {doc}
Resolves the actual ids for the given argnames, based on the ``ids`` parameter given
        to ``parametrize``.

        :param List[str] argnames: list of argument names passed to ``parametrize()``.
        :param ids: the ids parameter of the parametrized call (see docs).
        :param List[ParameterSet] parameters: the list of parameter values, same size as ``argnames``.
        :param Item item: the item that generated this parametrized call.
        :rtype: List[str]
        :return: the list of ids for each argname given
        

## Metafunc._resolve_arg_value_types {doc}
Resolves if each parametrized argument must be considered a parameter to a fixture or a "funcarg"
        to the function, based on the ``indirect`` parameter of the parametrized() call.

        :param List[str] argnames: list of argument names passed to ``parametrize()``.
        :param indirect: same ``indirect`` parameter of ``parametrize()``.
        :rtype: Dict[str, str]
            A dict mapping each arg name to either:
            * "params" if the argname should be the parameter of a fixture of the same name.
            * "funcargs" if the argname should be a parameter to the parametrized test function.
        

## Metafunc._validate_if_using_arg_names {doc}

        Check if all argnames are being used, by default values, or directly/indirectly.

        :param List[str] argnames: list of argument names passed to ``parametrize()``.
        :param indirect: same ``indirect`` parameter of ``parametrize()``.
        :raise ValueError: if validation fails.
        

## _find_parametrized_scope {doc}
Find the most appropriate scope for a parametrized call based on its arguments.

    When there's at least one direct argument, always use "function" scope.

    When a test function is parametrized and all its arguments are indirect
    (e.g. fixtures), return the most narrow scope based on the fixtures used.

    Related to issue #1832, based on code posted by @Kingdread.
    

## _find_parametrized_scope#if:all_arguments_are_fixtures/if:used_scopes/for:scope in reversed(scopes) {lead}
Takes the most narrow scope from used fixtures

## _idval#if:idfn/try/except:Exception/assign:msg~1 {lead}
See issue https://github.com/pytest-dev/pytest/issues/2169

## _idval#if:idfn/try/except:Exception/assign:msg~3 {lead}
we only append the exception type and message because on Python 2 reraise does nothing

## idmaker#if:len(set(ids)) != len(ids)/assign:duplicates {lead}
The ids are not unique

## _show_fixtures_per_test.write_item#try/except:AttributeError/return {lead}
doctests items have no _fixtureinfo attribute

## _show_fixtures_per_test.write_item#if:not info.name2fixturedefs/return {lead}
this test item does not use any fixtures

## _show_fixtures_per_test.write_item#for:_, fixturedefs in sorted(info.name2fixturedefs.items()) {lead}
dict key not used in loop but needed for sorting

## _show_fixtures_per_test.write_item#for:_, fixturedefs in sorted(info.name2fixturedefs.items())/call:write_fixture {lead}
last item is expected to be the one used by the test item

## Function {doc}
 a Function Item is responsible for setting up and executing a
    Python test function.
    

## Function._ALLOW_MARKERS {lead}
disable since functions handle it themselves

## Function.__init__#if:callspec/for:mark in callspec.marks {lead}
this is total hostile and a mess
keywords are broken by design by now
this will be redeemed later

## Function.__init__#if:callspec/for:mark in callspec.marks/assign:self.keywords[mark.name] {lead}
feel free to cry, this was broken for years before
and keywords cant fix it per design

## Function.__init__#call:self.keywords.update~2 {lead}
todo: this is a hell of a hack
https://github.com/pytest-dev/pytest/issues/4569

## Function.originalname {lead}
: original function name, without any decorations (for example
: parametrization adds a ``"[...]"`` suffix to function names).
:
: .. versionadded:: 3.0

## Function.function {doc}
underlying python 'function' object

## Function._getobj#assign:i/arg:"[" {trail}
parametrization

## Function._pyfuncitem {doc}
(compatonly) for code expecting pytest-2.2 style request objects

## Function.runtest {doc}
 execute the underlying test function. 

## FunctionDefinition {doc}

    internal hack until we get actual definition nodes instead of the
    crappy metafunc hack
    
