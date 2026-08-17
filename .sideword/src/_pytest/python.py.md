---
style: sphinx
---

## <module> {doc}
Python test discovery, setup and run of test functions.

## pytest_addoption#call:parser.addini~1/arg:default {lead}
NOTE: default is also used in AssertionRewritingHook.

## path_matches_patterns {doc}
Return whether path matches any of the patterns in the list of globs given.

## pytest_pycollect_makeitem#if:safe_isclass(obj) {lead}
Nothing was collected elsewhere, let's do it here.

## pytest_pycollect_makeitem#if:safe_isclass(obj)/elif:collector.istestfunction(obj, name)/assign:obj {lead}
mock seems to store unbound methods (issue473), normalize it.

## pytest_pycollect_makeitem#if:safe_isclass(obj)/elif:collector.istestfunction(obj, name)/if:not (inspect.isfunction(obj) or inspect.isfunction(get_real_func(obj))) {lead}
We need to try and unwrap the function if it's a functools.partial
or a functools.wrapped.
We mustn't if it's been wrapped with mock.patch (python 2 only).

## PyobjMixin {doc}
this mix-in inherits from Node to carry over the typing information

    as its intended to always mix in before a node
    its position in the mro is unaffected

## PyobjMixin.module {doc}
Python module object this node was collected from (can be None).

## PyobjMixin.cls {doc}
Python class object this node was collected from (can be None).

## PyobjMixin.instance {doc}
Python instance object the function is bound to.

        Returns None if not a test method, e.g. for a standalone test function,
        a staticmethod, a class or a module.
        

## PyobjMixin.obj~1 {doc}
Underlying Python object.

## PyobjMixin.obj~1#if:obj is None/if:self._ALLOW_MARKERS {lead}
XXX evil hack
used to avoid Function marker duplication

## PyobjMixin.obj~1#if:obj is None/if:self._ALLOW_MARKERS/call:self.keywords.update {lead}
This assumes that `obj` is called before there is a chance
to add custom keys to `self.keywords`, so no fear of overriding.

## PyobjMixin._getobj {doc}
Get the underlying Python object. May be overwritten by subclasses.

## PyobjMixin._getobj#assert:self.parent is not None {lead}
TODO: Improve the type of `parent` such that assert/ignore aren't needed.

## PyobjMixin.getmodpath {doc}
Return Python path relative to the containing module.

## PyobjMixin.reportinfo#assign:obj {lead}
XXX caching?

## PyobjMixin.reportinfo#if:isinstance(compat_co_firstlineno, int)/assign:file_path {lead}
nose compatibility

## _EmptyClass {lead}
As an optimization, these builtin attribute names are pre-ignored when
iterating over an object during collection -- the pytest_pycollect_makeitem
hook is not called for them.

## IGNORED_ATTRIBUTES#arg:dir(types.ModuleType("empty_module")) {lead}
Module.

## IGNORED_ATTRIBUTES#arg:{"__builtins__", "__file__", "__cached__"} {lead}
Some extra module attributes the above doesn't catch.

## IGNORED_ATTRIBUTES#arg:dir(_EmptyClass) {lead}
Class.

## IGNORED_ATTRIBUTES#arg:dir(_EmptyClass()) {lead}
Instance.

## PyCollector.isnosetest {doc}
Look for the __test__ attribute, which is applied by the
        @nose.tools.istest decorator.
        

## PyCollector.isnosetest#return {lead}
We explicitly check for "is True" here to not mistakenly treat
classes with a custom __getattr__ returning something truthy (like a
function) as test classes.

## PyCollector.istestfunction#if:self.funcnamefilter(name) or self.isnosetest(obj)/if:isinstance(obj, staticmethod)/assign:obj {lead}
staticmethods need to be unwrapped.

## PyCollector._matches_prefix_or_glob_option {doc}
Check if the given name matches the prefix or glob-pattern defined
        in ini configuration.

## PyCollector._matches_prefix_or_glob_option#for:option in self.config.getini(option_name)/if:name.startswith(option)/elif:("*" in option or "?" in option or "[" in option) and fnmatch.fnmatch( name, option ) {lead}
Check that name looks like a glob-string before calling fnmatch
because this is called for every name in each collected module,
and fnmatch is somewhat expensive to call.

## PyCollector.collect#assign:dicts {lead}
Avoid random getattrs and peek in the __dict__ instead.

## PyCollector.collect#assign:seen {lead}
In each class, nodes should be definition ordered.
__dict__ is definition ordered.

## PyCollector.collect#for:dic in dicts/for:name, obj in list(dic.items()) {lead}
Note: seems like the dict can change during iteration -
be careful not to remove the list() without consideration.

## PyCollector.collect#assign:result {lead}
Between classes in the class hierarchy, reverse-MRO order -- nodes
inherited from base classes should come before subclasses.

## PyCollector._genfunctions#assign:metafunc {lead}
pytest_generate_tests impls call metafunc.parametrize() which fills
metafunc._calls, the outcome of the hook.

## PyCollector._genfunctions#if:not metafunc._calls/else/assign:fm {lead}
Add funcargs() as fixturedefs to fixtureinfo.arg2fixturedefs.

## PyCollector._genfunctions#if:not metafunc._calls/else/call:fixtureinfo.prune_dependency_tree {lead}
Add_funcarg_pseudo_fixture_def may have shadowed some fixtures
with direct parametrization, so make sure we update what the
function really needs.

## Module {doc}
Collector for test classes and functions.

## Module._inject_setup_module_fixture {doc}
Inject a hidden autouse, module scoped fixture into the collected module object
        that invokes setUpModule/tearDownModule if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Module._inject_setup_module_fixture#if:setup_module is None and has_nose/assign:setup_module {lead}
The name "setup" is too common - only treat as fixture if callable.

## Module._inject_setup_module_fixture#if:teardown_module is None and has_nose/if:not callable(teardown_module) {lead}
Same as "setup" above - only treat as fixture if callable.

## Module._inject_setup_module_fixture#if:setup_module is None and teardown_module is None/return {post}
Use a unique name to speed up lookup.

## Module._inject_setup_function_fixture {doc}
Inject a hidden autouse, function scoped fixture into the collected module object
        that invokes setup_function/teardown_function if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Module._inject_setup_function_fixture#if:setup_function is None and teardown_function is None/return {post}
Use a unique name to speed up lookup.

## Module._inject_setup_function_fixture.xunit_setup_function_fixture#if:request.instance is not None/yield {lead}
in this case we are bound to an instance, so we need to let
setup_method handle this

## Module._importtestmodule#assign:importmode {lead}
We assume we are only called once per module.

## Package.__init__#param:config {lead}
NOTE: following args are unused:

## Package.__init__#assign:session {lead}
NOTE: Could be just the following, but kept as-is for compat.
nodes.FSCollector.__init__(self, fspath, parent=parent)

## Package.setup#assign:setup_module {lead}
Not using fixtures to call setup_module here because autouse fixtures
from packages are not called automatically (#4085).

## Package.collect#for:direntry in visit(str(this_path), recurse=self._recurse)/if:direntry.is_file()~1 {lead}
We will visit our own __init__.py file, in which case we skip it.

## Package.collect#for:direntry in visit(str(this_path), recurse=self._recurse)/if:direntry.is_file()~2/elif:not direntry.is_dir()/continue {lead}
Broken symlink or invalid/missing file.

## _call_with_optional_argument {doc}
Call the given function with the given argument if func accepts one argument, otherwise
    calls func without arguments.

## _get_first_non_fixture_func {doc}
Return the attribute from the given object to be used as a setup/teardown
    xunit-style function, but only if not marked as a fixture to avoid calling it twice.

## Class {doc}
Collector for test methods.

## Class.from_parent {doc}
The public constructor.

## Class._inject_setup_class_fixture {doc}
Inject a hidden autouse, class scoped fixture into the collected class object
        that invokes setup_class/teardown_class if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Class._inject_setup_class_fixture#if:setup_class is None and teardown_class is None/return {post}
Use a unique name to speed up lookup.

## Class._inject_setup_method_fixture {doc}
Inject a hidden autouse, function scoped fixture into the collected class object
        that invokes setup_method/teardown_method if either or both are available.

        Using a fixture to invoke this methods ensures we play nicely and unsurprisingly with
        other fixtures (#517).
        

## Class._inject_setup_method_fixture#if:setup_method is None and teardown_method is None/return {post}
Use a unique name to speed up lookup.

## InstanceDummy {doc}
Instance used to be a node type between Class and Function. It has been
    removed in pytest 7.0. Some plugins exist which reference `pytest.Instance`
    only to ignore it; this dummy class keeps them working. This will be removed
    in pytest 8.

## IdMaker {doc}
Make IDs for a parametrization.

## IdMaker.argnames {lead}
The argnames of the parametrization.

## IdMaker.parametersets {lead}
The ParameterSets of the parametrization.

## IdMaker.idfn {lead}
Optionally, a user-provided callable to make IDs for parameters in a
ParameterSet.

## IdMaker.ids {lead}
Optionally, explicit IDs for ParameterSets by index.

## IdMaker.config {lead}
Optionally, the pytest config.
Used for controlling ASCII escaping, and for calling the
:hook:`pytest_make_parametrize_id` hook.

## IdMaker.nodeid {lead}
Optionally, the ID of the node being parametrized.
Used only for clearer error messages.

## IdMaker.func_name {lead}
Optionally, the ID of the function being parametrized.
Used only for clearer error messages.

## IdMaker.make_unique_parameterset_ids {doc}
Make a unique identifier for each ParameterSet, that may be used to
        identify the parametrization in a node ID.

        Format is <prm_1_token>-...-<prm_n_token>[counter], where prm_x_token is
        - user-provided id, if given
        - else an id derived from the value, applicable for certain types
        - else <argname><parameterset index>
        The counter suffix is appended only in case a string wouldn't be unique
        otherwise.
        

## IdMaker.make_unique_parameterset_ids#if:len(resolved_ids) != len(set(resolved_ids)) {lead}
All IDs must be unique!

## IdMaker.make_unique_parameterset_ids#if:len(resolved_ids) != len(set(resolved_ids))/assign:id_counts {lead}
Record the number of occurrences of each ID.

## IdMaker.make_unique_parameterset_ids#if:len(resolved_ids) != len(set(resolved_ids))/assign:id_suffixes {lead}
Map the ID to its next suffix.

## IdMaker.make_unique_parameterset_ids#if:len(resolved_ids) != len(set(resolved_ids))/for:index, id in enumerate(resolved_ids) {lead}
Suffix non-unique IDs to make them unique.

## IdMaker._resolve_ids {doc}
Resolve IDs for all ParameterSets (may contain duplicates).

## IdMaker._resolve_ids#for:idx, parameterset in enumerate(self.parametersets)/if:parameterset.id is not None/yield {lead}
ID provided directly - pytest.param(..., id="...")

## IdMaker._resolve_ids#for:idx, parameterset in enumerate(self.parametersets)/if:parameterset.id is not None/elif:self.ids and idx < len(self.ids) and self.ids[idx] is not None/yield {lead}
ID provided in the IDs list - parametrize(..., ids=[...]).

## IdMaker._resolve_ids#for:idx, parameterset in enumerate(self.parametersets)/if:parameterset.id is not None/else/yield {lead}
ID not provided - generate it.

## IdMaker._idval {doc}
Make an ID for a parameter in a ParameterSet.

## IdMaker._idval_from_function {doc}
Try to make an ID for a parameter in a ParameterSet using the
        user-provided id callable, if given.

## IdMaker._idval_from_hook {doc}
Try to make an ID for a parameter in a ParameterSet by calling the
        :hook:`pytest_make_parametrize_id` hook.

## IdMaker._idval_from_value {doc}
Try to make an ID for a parameter in a ParameterSet from its value,
        if the value type is supported.

## IdMaker._idval_from_value#if:isinstance(val, STRING_TYPES)/elif:val is NOTSET/pass {lead}
Fallback to default. Note that NOTSET is an enum.Enum.

## IdMaker._idval_from_value#if:isinstance(val, STRING_TYPES)/elif:isinstance(getattr(val, "__name__", None), str)/assign:name {lead}
Name of a class, function, module, etc.

## IdMaker._idval_from_value_required {doc}
Like _idval_from_value(), but fails if the type is not supported.

## IdMaker._idval_from_value_required#if:self.func_name is not None {lead}
Fail.

## IdMaker._idval_from_argname {doc}
Make an ID for a parameter in a ParameterSet from the argument name
        and the index of the ParameterSet.

## CallSpec2 {doc}
A planned parameterized invocation of a test function.

    Calculated during collection for a given test function's Metafunc.
    Once collection is over, each callspec is turned into a single Item
    and stored in item.callspec.
    

## CallSpec2.funcargs {lead}
arg name -> arg value which will be passed to the parametrized test
function (direct parameterization).

## CallSpec2.params {lead}
arg name -> arg value which will be passed to a fixture of the same name
(indirect parametrization).

## CallSpec2.indices {lead}
arg name -> arg index.

## CallSpec2._arg2scope {lead}
Used for sorting parametrized resources.

## CallSpec2._idlist {lead}
Parts which will be added to the item's name in `[..]` separated by "-".

## CallSpec2.marks {lead}
Marks which will be applied to the item.

## Metafunc {doc}
Objects passed to the :hook:`pytest_generate_tests` hook.

    They help to inspect a test function and to generate tests according to
    test configuration or values specified in the class or module where a
    test function is defined.
    

## Metafunc.definition {lead}
: Access to the underlying :class:`_pytest.python.FunctionDefinition`.

## Metafunc.config {lead}
: Access to the :class:`pytest.Config` object for the test session.

## Metafunc.module {lead}
: The module object where the test function is defined in.

## Metafunc.function {lead}
: Underlying Python test function.

## Metafunc.fixturenames {lead}
: Set of fixture names required by the test function.

## Metafunc.cls {lead}
: Class object where the test function is defined in or ``None``.

## Metafunc._calls {lead}
Result of parametrize().

## Metafunc.parametrize {doc}
Add new invocations to the underlying test function using the list
        of argvalues for the given argnames. Parametrization is performed
        during the collection phase. If you need to setup expensive resources
        see about setting indirect to do it rather than at test setup time.

        Can be called multiple times, in which case each call parametrizes all
        previous parametrizations, e.g.

        ::

            unparametrized:         t
            parametrize ["x", "y"]: t[x], t[y]
            parametrize [1, 2]:     t[x-1], t[x-2], t[y-1], t[y-2]

        :param argnames:
            A comma-separated string denoting one or more argument names, or
            a list/tuple of argument strings.

        :param argvalues:
            The list of argvalues determines how often a test is invoked with
            different argument values.

            If only one argname was specified argvalues is a list of values.
            If N argnames were specified, argvalues must be a list of
            N-tuples, where each tuple-element specifies a value for its
            respective argname.

        :param indirect:
            A list of arguments' names (subset of argnames) or a boolean.
            If True the list contains all names from the argnames. Each
            argvalue corresponding to an argname in this list will
            be passed as request.param to its respective argname fixture
            function so that it can perform more expensive setups during the
            setup phase of a test rather than at collection time.

        :param ids:
            Sequence of (or generator for) ids for ``argvalues``,
            or a callable to return part of the id for each argvalue.

            With sequences (and generators like ``itertools.count()``) the
            returned ids should be of type ``string``, ``int``, ``float``,
            ``bool``, or ``None``.
            They are mapped to the corresponding index in ``argvalues``.
            ``None`` means to use the auto-generated id.

            If it is a callable it will be called for each entry in
            ``argvalues``, and the return value is used as part of the
            auto-generated id for the whole set (where parts are joined with
            dashes ("-")).
            This is useful to provide more specific ids for certain items, e.g.
            dates.  Returning ``None`` will use an auto-generated id.

            If no ids are provided they will be generated automatically from
            the argvalues.

        :param scope:
            If specified it denotes the scope of the parameters.
            The scope is used for grouping tests by parameter instances.
            It will also override any fixture-function defined scope, allowing
            to set a dynamic scope using test context or configuration.
        

## Metafunc.parametrize#if:_param_mark and _param_mark._param_ids_from {lead}
Use any already (possibly) generated ids with parametrize Marks.

## Metafunc.parametrize#if:_param_mark and _param_mark._param_ids_from and generated_ids is None {lead}
Store used (possibly generated) ids with parametrize Marks.

## Metafunc.parametrize#assign:newcalls {lead}
Create the new calls: if we are parametrize() multiple times (by applying the decorator
more than once) then we accumulate those calls generating the cartesian product
of all calls.

## Metafunc._resolve_parameter_set_ids {doc}
Resolve the actual ids for the given parameter sets.

        :param argnames:
            Argument names passed to ``parametrize()``.
        :param ids:
            The `ids` parameter of the ``parametrize()`` call (see docs).
        :param parametersets:
            The parameter sets, each containing a set of values corresponding
            to ``argnames``.
        :param nodeid str:
            The nodeid of the definition item that generated this
            parametrization.
        :returns:
            List with ids for each parameter set given.
        

## Metafunc._validate_ids#if:num_ids != len(parametersets) and num_ids != 0 {lead}
num_ids == 0 is a special case: https://github.com/pytest-dev/pytest/issues/1849

## Metafunc._resolve_arg_value_types {doc}
Resolve if each parametrized argument must be considered a
        parameter to a fixture or a "funcarg" to the function, based on the
        ``indirect`` parameter of the parametrized() call.

        :param List[str] argnames: List of argument names passed to ``parametrize()``.
        :param indirect: Same as the ``indirect`` parameter of ``parametrize()``.
        :rtype: Dict[str, str]
            A dict mapping each arg name to either:
            * "params" if the argname should be the parameter of a fixture of the same name.
            * "funcargs" if the argname should be a parameter to the parametrized test function.
        

## Metafunc._validate_if_using_arg_names {doc}
Check if all argnames are being used, by default values, or directly/indirectly.

        :param List[str] argnames: List of argument names passed to ``parametrize()``.
        :param indirect: Same as the ``indirect`` parameter of ``parametrize()``.
        :raises ValueError: If validation fails.
        

## _find_parametrized_scope {doc}
Find the most appropriate scope for a parametrized call based on its arguments.

    When there's at least one direct argument, always use "function" scope.

    When a test function is parametrized and all its arguments are indirect
    (e.g. fixtures), return the most narrow scope based on the fixtures used.

    Related to issue #1832, based on code posted by @Kingdread.
    

## _find_parametrized_scope#if:all_arguments_are_fixtures/return {lead}
Takes the most narrow scope from used fixtures.

## _ascii_escaped_by_config#return {lead}
TODO: If escaping is turned off and the user passes bytes,
      will return a bytes. For now we ignore this but the
      code *probably* doesn't handle this case.

## _show_fixtures_per_test.write_item#assign:info {lead}
Not all items have _fixtureinfo attribute.

## _show_fixtures_per_test.write_item#if:info is None or not info.name2fixturedefs/return {lead}
This test item does not use any fixtures.

## _show_fixtures_per_test.write_item#call:tw.sep~2 {lead}
TODO: Fix this type ignore.

## _show_fixtures_per_test.write_item#for:_, fixturedefs in sorted(info.name2fixturedefs.items()) {lead}
dict key not used in loop but needed for sorting.

## _show_fixtures_per_test.write_item#for:_, fixturedefs in sorted(info.name2fixturedefs.items())/call:write_fixture {lead}
Last item is expected to be the one used by the test item.

## Function {doc}
An Item responsible for setting up and executing a Python test function.

    :param name:
        The full function name, including any decorations like those
        added by parametrization (``my_func[my_param]``).
    :param parent:
        The parent Node.
    :param config:
        The pytest Config object.
    :param callspec:
        If given, this is function has been parametrized and the callspec contains
        meta information about the parametrization.
    :param callobj:
        If given, the object which will be called when the Function is invoked,
        otherwise the callobj will be obtained from ``parent`` using ``originalname``.
    :param keywords:
        Keywords bound to the function object for "-k" matching.
    :param session:
        The pytest Session object.
    :param fixtureinfo:
        Fixture information already resolved at this fixture node..
    :param originalname:
        The attribute name to use for accessing the underlying function object.
        Defaults to ``name``. Set this if name is different from the original name,
        for example when it contains decorations like those added by parametrization
        (``my_func[my_param]``).
    

## Function._ALLOW_MARKERS {lead}
Disable since functions handle it themselves.

## Function.originalname {lead}
: Original function name, without any decorations (for example
: parametrization adds a ``"[...]"`` suffix to function names), used to access
: the underlying function object from ``parent`` (in case ``callobj`` is not given
: explicitly).
:
: .. versionadded:: 3.0

## Function.__init__#call:self.own_markers.extend {lead}
Note: when FunctionDefinition is introduced, we should change ``originalname``
to a readonly property that returns FunctionDefinition.name.

## Function.__init__#call:self.keywords.update~1 {lead}
todo: this is a hell of a hack
https://github.com/pytest-dev/pytest/issues/4569
Note: the order of the updates is important here; indicates what
takes priority (ctor argument over function attributes over markers).
Take own_markers only; NodeKeywords handles parent traversal on its own.

## Function.from_parent {trail}
todo: determine sound type limitations

## Function.from_parent {doc}
The public constructor.

## Function.function {doc}
Underlying python 'function' object.

## Function._getobj#if:isinstance(self.parent, Class)/assign:parent_obj {lead}
Each Function gets a fresh class instance.

## Function._pyfuncitem {doc}
(compatonly) for code expecting pytest-2.2 style request objects.

## Function.runtest {doc}
Execute the underlying test function.

## Function._prunetraceback#if:hasattr(self, "_obj") and not self.config.getoption("fulltrace", False)/if:self.config.getoption("tbstyle", "auto") == "auto" {lead}
issue364: mark all but first and last frames to
only show a single-line message for each frame.

## Function.repr_failure {lead}
TODO: Type ignored -- breaks Liskov Substitution.

## FunctionDefinition {doc}

    This class is a step gap solution until we evolve to have actual function definition nodes
    and manage to get rid of ``metafunc``.
    
