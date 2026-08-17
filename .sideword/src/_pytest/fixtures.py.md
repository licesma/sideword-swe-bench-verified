---
style: sphinx
---

## FixtureValue {lead}
The value of the fixture -- return/yield of the fixture function (type variable).

## FixtureFunction {lead}
The type of the fixture function (type variable).

## _FixtureFunc {lead}
The type of a fixture function (type alias generic in fixture value).

## _FixtureCachedResult {lead}
The type of FixtureDef.cached_result (type alias generic in fixture value).

## _FixtureCachedResult#item:Tuple[ FixtureValue, object, None, ]/item:FixtureValue {lead}
The result.

## _FixtureCachedResult#item:Tuple[ FixtureValue, object, None, ]/item:object {lead}
Cache key.

## _FixtureCachedResult#item:Tuple[ None, object, Tuple[Type[BaseException], BaseException, TracebackType], ]/item:object {lead}
Cache key.

## _FixtureCachedResult#item:Tuple[ None, object, Tuple[Type[BaseException], BaseException, TracebackType], ]/item:Tuple[Type[BaseException], BaseException, TracebackType] {lead}
Exc info if raised.

## name2pseudofixturedef_key {lead}
Used for storing artificial fixturedefs for direct parametrization.

## add_funcarg_pseudo_fixture_def#if:not metafunc._calls[0].funcargs {lead}
This function will transform all collected calls to functions
if they use direct funcargs (i.e. direct parametrization)
because we want later test execution to be able to rely on
an existing FixtureDef structure for all arguments.
XXX we can probably avoid this algorithm  if we modify CallSpec2
to directly care for creating the fixturedefs within its methods.

## add_funcarg_pseudo_fixture_def#if:not metafunc._calls[0].funcargs/return {lead}
This function call does not have direct parametrization.

## add_funcarg_pseudo_fixture_def#assign:arg2params {lead}
Collect funcargs of all callspecs into a list of values.

## add_funcarg_pseudo_fixture_def#assign:arg2fixturedefs {lead}
Register artificial FixtureDef's so that later at test execution
time we can rely on a proper FixtureDef to exist for fixture setup.

## add_funcarg_pseudo_fixture_def#for:argname, valuelist in arg2params.items()/assign:scope {lead}
If we have a scope that is higher than function, we need
to make sure we only ever create an according fixturedef on
a per-scope basis. We thus store and cache the fixturedef on the
node related to the scope.

## add_funcarg_pseudo_fixture_def#for:argname, valuelist in arg2params.items()/if:scope is not Scope.Function/if:node is None/assign:node {lead}
Use module-level collector for class-scope (for now).

## getfixturemarker {doc}
Return fixturemarker or None if it doesn't exist or raised
    exceptions.

## _Key {lead}
Parametrized fixture key, helper alias for code below.

## get_parametrized_fixture_keys {doc}
Return list of keys for all parametrized arguments which match
    the specified scope.

## get_parametrized_fixture_keys#try/else/for:argname, param_index in sorted(cs.indices.items()) {lead}
cs.indices.items() is random order of argnames.  Need to
sort this so that different calls to
get_parametrized_fixture_keys will be deterministic.

## reorder_items {lead}
Algorithm for sorting on a per-parametrized resource setup basis.
It is called for Session scope first and performs sorting
down to the lower scopes such as to minimize number of "high scope"
setups and teardowns.

## reorder_items_atscope#while:items_deque/while:items_deque/if:not argkeys/else/assign:matching_items {lead}
We don't have to remove relevant items from later in the
deque because they'll just be ignored.

## FuncFixtureInfo.argnames {lead}
Original function argument names.

## FuncFixtureInfo.initialnames {lead}
Argnames that function immediately requires. These include argnames +
fixture names specified via usefixtures and via autouse=True in fixture
definitions.

## FuncFixtureInfo.prune_dependency_tree {doc}
Recompute names_closure from initialnames and name2fixturedefs.

        Can only reduce names_closure, which means that the new closure will
        always be a subset of the old one. The order is preserved.

        This method is needed because direct parametrization may shadow some
        of the fixtures that were included in the originally built dependency
        tree. In this way the dependency tree can get pruned, and the closure
        of argnames may get reduced.
        

## FuncFixtureInfo.prune_dependency_tree#while:working_set/if:argname not in closure and argname in self.names_closure {lead}
Argname may be smth not included in the original names_closure,
in which case we ignore it. This currently happens with pseudo
FixtureDefs which wrap 'get_direct_param_fixture_func(request)'.
So they introduce the new dependency 'request' which might have
been missing in the original tree (closure).

## FixtureRequest {doc}
A request for a fixture from a test or fixture function.

    A request object gives access to the requesting test context and has
    an optional ``param`` attribute in case the fixture is parametrized
    indirectly.
    

## FixtureRequest.fixturename {lead}
: Fixture for which this request is being performed.

## FixtureRequest.scope {doc}
Scope string, one of "function", "class", "module", "package", "session".

## FixtureRequest.fixturenames {doc}
Names of all active fixtures in this request.

## FixtureRequest.node {doc}
Underlying collection node (depends on current request scope).

## FixtureRequest._getnextfixturedef#if:fixturedefs is None/assert:self._pyfuncitem.parent is not None {lead}
We arrive here because of a dynamic call to
getfixturevalue(argname) usage which was naturally
not known at parsing/collection time.

## FixtureRequest._getnextfixturedef#if:fixturedefs is None/assign:self._arg2fixturedefs[argname] {lead}
TODO: Fix this type ignore. Either add assert or adjust types.
      Can this be None here?

## FixtureRequest._getnextfixturedef#assign:index {lead}
fixturedefs list is immutable so we maintain a decreasing index.

## FixtureRequest.config {doc}
The pytest config object associated with this request.

## FixtureRequest.function {doc}
Test function object if the request has a per-function scope.

## FixtureRequest.cls {doc}
Class (can be None) where the test function was collected.

## FixtureRequest.instance {doc}
Instance (can be None) on which test function was collected.

## FixtureRequest.instance#try {lead}
unittest support hack, see _pytest.unittest.TestCaseFunction.

## FixtureRequest.module {doc}
Python module object where the test function was collected.

## FixtureRequest.path#return {lead}
TODO: Remove ignore once _pyfuncitem is properly typed.

## FixtureRequest.keywords {doc}
Keywords/markers dictionary for the underlying node.

## FixtureRequest.session {doc}
Pytest session object.

## FixtureRequest.addfinalizer {doc}
Add finalizer/teardown function to be called after the last test
        within the requesting test context finished execution.

## FixtureRequest.addfinalizer#call:self._addfinalizer {lead}
XXX usually this method is shadowed by fixturedef specific ones.

## FixtureRequest.applymarker {doc}
Apply a marker to a single test function invocation.

        This method is useful if you don't want to have a keyword/marker
        on all function invocations.

        :param marker:
            A :class:`pytest.MarkDecorator` object created by a call
            to ``pytest.mark.NAME(...)``.
        

## FixtureRequest.raiseerror {doc}
Raise a FixtureLookupError with the given message.

## FixtureRequest.getfixturevalue {doc}
Dynamically run a named fixture function.

        Declaring fixtures via function argument is recommended where possible.
        But if you can only decide whether to use another fixture at test
        setup time, you may use this function to retrieve it inside a fixture
        or test function body.

        This method can be used during the test setup phase or the test run
        phase, but during the test teardown phase a fixture's value may not
        be available.

        :raises pytest.FixtureLookupError:
            If the given fixture could not be found.
        

## FixtureRequest._get_active_fixturedef#call:self._compute_fixture_value {lead}
Remove indent to prevent the python3 exception
from leaking into the call.

## FixtureRequest._compute_fixture_value {doc}
Create a SubRequest based on "self" and call the execute method
        of the given FixtureDef object.

        This will force the FixtureDef object to throw away any previous
        results and compute a new fixture value, which will be stored into
        the FixtureDef object itself.
        

## FixtureRequest._compute_fixture_value#assign:argname {lead}
prepare a subrequest object before calling fixture function
(latter managed by fixturedef)

## FixtureRequest._compute_fixture_value#if:callspec is not None and argname in callspec.params/with:suppress(KeyError) {lead}
If a parametrize invocation set a scope it will override
the static scope defined with the fixture function.

## FixtureRequest._compute_fixture_value#call:subrequest._check_scope {lead}
Check if a higher-level scoped fixture accesses a lower level one.

## FixtureRequest._compute_fixture_value#try~2/call:fixturedef.execute {lead}
Call the fixture function.

## FixtureRequest._schedule_finalizers#call:subrequest.node.addfinalizer {lead}
If fixture function failed it might have registered finalizers.

## FixtureRequest._check_scope#if:invoking_scope > requested_scope/assign:text {lead}
Try to report something helpful.

## FixtureRequest._getscopeitem#if:scope is Scope.Function/assign:node {lead}
This might also be a non-function Item despite its attribute name.

## FixtureRequest._getscopeitem#if:scope is Scope.Function/elif:scope is Scope.Package/assign:node {lead}
FIXME: _fixturedef is not defined on FixtureRequest (this class),
but on FixtureRequest (a subclass).

## FixtureRequest._getscopeitem#if:node is None and scope is Scope.Class/assign:node {lead}
Fallback to function item itself.

## SubRequest {doc}
A sub request for handling getting a fixture from a test function/fixture.

## SubRequest.addfinalizer {doc}
Add finalizer/teardown function to be called after the last test
        within the requesting test context finished execution.

## SubRequest._schedule_finalizers#if:fixturedef.argname not in self.fixturenames {lead}
If the executing fixturedef was not explicitly requested in the argument list (via
getfixturevalue inside the fixture call) then ensure this fixture def will be finished
first.

## FixtureLookupError {doc}
Could not return a requested fixture (missing or invalid).

## FixtureLookupError.formatrepr#if:msg is not None/assign:stack {lead}
The last fixture raise an error, let's present
it at the requesting side.

## FixtureLookupErrorRepr.toterminal#for:tbline in self.tblines {lead}
tw.line("FixtureLookupError: %s" %(self.argname), red=True)

## _teardown_yield_fixture {doc}
Execute the teardown of a fixture function by advancing the iterator
    after the yield and ensure the iteration ends (if not it means there is
    more than one yield in the function).

## _eval_scope_callable#try/assign:result {lead}
Type ignored because there is no typing mechanism to specify
keyword arguments, currently.

## FixtureDef {doc}
A container for a fixture definition.

## FixtureDef.baseid {lead}
The "base" node ID for the fixture.

This is a node ID prefix. A fixture is only available to a node (e.g.
a `Function` item) if the fixture's baseid is a parent of the node's
nodeid (see the `iterparentnodeids` function for what constitutes a
"parent" and a "prefix" in this context).

For a fixture found in a Collector's object (e.g. a `Module`s module,
a `Class`'s class), the baseid is the Collector's nodeid.

For a fixture found in a conftest plugin, the baseid is the conftest's
directory path relative to the rootdir.

For other plugins, the baseid is the empty string (always matches).

## FixtureDef.has_location {lead}
Whether the fixture was found from a node or a conftest in the
collection tree. Will be false for fixtures defined in non-conftest
plugins.

## FixtureDef.func {lead}
The fixture factory function.

## FixtureDef.argname {lead}
The name by which the fixture may be requested.

## FixtureDef.params {lead}
If the fixture is directly parametrized, the parameter values.

## FixtureDef.ids {lead}
If the fixture is directly parametrized, a tuple of explicit IDs to
assign to the parameter values, or a callable to generate an ID given
a parameter value.

## FixtureDef.argnames {lead}
The names requested by the fixtures.

## FixtureDef.unittest {lead}
Whether the fixture was collected from a unittest TestCase class.
Note that it really only makes sense to define autouse fixtures in
unittest TestCases.

## FixtureDef.cached_result {lead}
If the fixture was executed, the current value of the fixture.
Can change if the fixture is executed with different parameters.

## FixtureDef.scope {doc}
Scope string, one of "function", "class", "module", "package", "session".

## FixtureDef.finish#try/while:self._finalizers/try/except:BaseException/if:exc is None {lead}
XXX Only first exception will be seen by user,
    ideally all should be reported.

## FixtureDef.finish#try/finally/assign:self.cached_result {lead}
Even if finalization fails, we invalidate the cached fixture
value and remove all finalizers because they may be bound methods
which will keep instances alive.

## FixtureDef.execute#for:argname in self.argnames {lead}
Get required arguments and register our own finish()
with their finalization.

## FixtureDef.execute#for:argname in self.argnames/if:argname != "request"/assert:isinstance(fixturedef, FixtureDef) {lead}
PseudoFixtureDef is only for "request".

## FixtureDef.execute#if:self.cached_result is not None/assign:cache_key {lead}
note: comparison with `==` can fail (or be expensive) for e.g.
numpy arrays (#6497).

## FixtureDef.execute#if:self.cached_result is not None/call:self.finish {lead}
We have a previous but differently parametrized fixture instance
so we need to tear it down before creating a new one.

## resolve_fixture_function {doc}
Get the actual callable that can be called to obtain the fixture
    value, dealing with unittest-specific instances and bound methods.

## resolve_fixture_function#if:fixturedef.unittest/if:request.instance is not None/assign:fixturefunc {lead}
Bind the unbound method to the TestCase instance.

## resolve_fixture_function#if:fixturedef.unittest/else/if:request.instance is not None {lead}
The fixture function needs to be bound to the actual
request.instance so that code working with "fixturedef" behaves
as expected.

## resolve_fixture_function#if:fixturedef.unittest/else/if:request.instance is not None/if:hasattr(fixturefunc, "__self__") and not isinstance( request.instance, fixturefunc.__self__.__class__ ) {lead}
Handle the case where fixture is defined not in a test class, but some other class
(for example a plugin class with a fixture), see #2270.

## pytest_fixture_setup {doc}
Execution of fixture setup.

## wrap_function_to_error_out_if_called_directly {doc}
Wrap the given fixture function so we can raise an error about it being called directly,
    instead of used as an argument in a test function.

## wrap_function_to_error_out_if_called_directly#assign:result.__pytest_wrapped__ {lead}
Keep reference to the original function in our own custom attribute so we don't unwrap
further than this point and lose useful wrappings like @mock.patch (#3774).

## FixtureFunctionMarker.__call__#assign:function._pytestfixturefunction {lead}
Type ignored because https://github.com/python/mypy/issues/2087.

## fixture~3 {doc}
Decorator to mark a fixture factory function.

    This decorator can be used, with or without parameters, to define a
    fixture function.

    The name of the fixture function can later be referenced to cause its
    invocation ahead of running tests: test modules or classes can use the
    ``pytest.mark.usefixtures(fixturename)`` marker.

    Test functions can directly use fixture names as input arguments in which
    case the fixture instance returned from the fixture function will be
    injected.

    Fixtures can provide their values to test functions using ``return`` or
    ``yield`` statements. When using ``yield`` the code block after the
    ``yield`` statement is executed as teardown code regardless of the test
    outcome, and must yield exactly once.

    :param scope:
        The scope for which this fixture is shared; one of ``"function"``
        (default), ``"class"``, ``"module"``, ``"package"`` or ``"session"``.

        This parameter may also be a callable which receives ``(fixture_name, config)``
        as parameters, and must return a ``str`` with one of the values mentioned above.

        See :ref:`dynamic scope` in the docs for more information.

    :param params:
        An optional list of parameters which will cause multiple invocations
        of the fixture function and all of the tests using it. The current
        parameter is available in ``request.param``.

    :param autouse:
        If True, the fixture func is activated for all tests that can see it.
        If False (the default), an explicit reference is needed to activate
        the fixture.

    :param ids:
        Sequence of ids each corresponding to the params so that they are
        part of the test id. If no ids are provided they will be generated
        automatically from the params.

    :param name:
        The name of the fixture. This defaults to the name of the decorated
        function. If a fixture is used in the same module in which it is
        defined, the function name of the fixture will be shadowed by the
        function arg that requests the fixture; one way to resolve this is to
        name the decorated function ``fixture_<fixturename>`` and then use
        ``@pytest.fixture(name='<fixturename>')``.
    

## fixture~3#if:fixture_function {lead}
Direct decoration.

## yield_fixture {doc}
(Return a) decorator to mark a yield-fixture factory function.

    .. deprecated:: 3.0
        Use :py:func:`pytest.fixture` directly instead.
    

## pytestconfig {doc}
Session-scoped fixture that returns the session's :class:`pytest.Config`
    object.

    Example::

        def test_foo(pytestconfig):
            if pytestconfig.getoption("verbose") > 0:
                ...

    

## FixtureManager {doc}
pytest fixture definitions and information is stored and managed
    from this class.

    During collection fm.parsefactories() is called multiple times to parse
    fixture function definitions into FixtureDef objects and internal
    data structures.

    During collection of test functions, metafunc-mechanics instantiate
    a FuncFixtureInfo object which is cached per node/func-name.
    This FuncFixtureInfo object is later retrieved by Function nodes
    which themselves offer a fixturenames attribute.

    The FuncFixtureInfo object holds information about fixtures and FixtureDefs
    relevant for a particular function. An initial list of fixtures is
    assembled like this:

    - ini-defined usefixtures
    - autouse-marked fixtures along the collection chain up from the function
    - usefixtures markers at module/class/function level
    - test function funcargs

    Subsequently the funcfixtureinfo.fixturenames attribute is computed
    as the closure of the fixtures needed to setup the initial fixtures,
    i.e. fixtures needed by fixture functions themselves are appended
    to the fixturenames list.

    Upon the test-setup phases all fixturenames are instantiated, retrieved
    by a lookup of their FuncFixtureInfo.
    

## FixtureManager._nodeid_autousenames {lead}
A mapping from a nodeid to a list of autouse fixtures it defines.

## FixtureManager._get_direct_parametrize_args {doc}
Return all direct parametrization arguments of a node, so we don't
        mistake them for fixtures.

        Check https://github.com/pytest-dev/pytest/issues/5036.

        These things are done later as well when dealing with parametrization
        so this could be improved.
        

## FixtureManager.pytest_plugin_registered#try/else/if:p.name.startswith("conftest.py") {lead}
Construct the base nodeid which is later used to check
what fixtures are visible for particular tests (as denoted
by their test id).

## FixtureManager._getautousenames {doc}
Return the names of autouse fixtures applicable to nodeid.

## FixtureManager.getfixtureclosure#returns {post}
Collect the closure of all fixtures, starting with the given
fixturenames as the initial set.  As we have to visit all
factory definitions anyway, we also return an arg2fixturedefs
mapping so that the caller can reuse it and does not have
to re-discover fixturedefs again for each fixturename
(discovering matching fixtures for a given name/node is expensive).

## FixtureManager.getfixtureclosure#assign:initialnames {lead}
At this point, fixturenames_closure contains what we call "initialnames",
which is a set of fixturenames the function immediately requests. We
need to return it as well, so save this.

## FixtureManager.pytest_generate_tests {doc}
Generate new tests based on parametrized fixtures used by the given metafunc

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/assign:fixture_defs {lead}
Get the FixtureDefs for the argname.

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/if:not fixture_defs/continue {lead}
Will raise FixtureLookupError at setup time if not parametrized somewhere
else (e.g @pytest.mark.parametrize)

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/if:any( argname in get_parametrize_mark_argnames(mark) for mark in metafunc.definition.iter_markers("parametrize") ) {lead}
If the test itself parametrizes using this argname, give it
precedence.

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/for:fixturedef in reversed(fixture_defs) {lead}
In the common case we only look at the fixture def with the
closest scope (last in the list). But if the fixture overrides
another fixture, while requesting the super fixture, keep going
in case the super fixture is parametrized (#1953).

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/for:fixturedef in reversed(fixture_defs)/if:fixturedef.params is not None {lead}
Fixture is parametrized, apply it and stop.

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/for:fixturedef in reversed(fixture_defs)/if:argname not in fixturedef.argnames {lead}
Not requesting the overridden super fixture, stop.

## FixtureManager.pytest_generate_tests#for:argname in metafunc.fixturenames/for:fixturedef in reversed(fixture_defs)/if:argname not in fixturedef.argnames {post}
Try next super fixture, if any.

## FixtureManager.pytest_collection_modifyitems#assign:items[:] {lead}
Separate parametrized setups.

## FixtureManager.parsefactories#for:name in dir(holderobj)/if:isinstance(holderobj, nodes.Node) and name == "fspath" {lead}
ugly workaround for one of the fspath deprecated property of node
todo: safely generalize

## FixtureManager.parsefactories#for:name in dir(holderobj)/assign:obj~1 {lead}
The attribute can be an arbitrary descriptor, so the attribute
access below can raise. safe_getatt() ignores such exceptions.

## FixtureManager.parsefactories#for:name in dir(holderobj)/if:not isinstance(marker, FixtureFunctionMarker)/continue {lead}
Magic globals  with __getattr__ might have got us a wrong
fixture attribute.

## FixtureManager.parsefactories#for:name in dir(holderobj)/assign:obj~2 {lead}
During fixture definition we wrap the original fixture function
to issue a warning if called directly, so here we unwrap it in
order to not emit the warning when pytest itself calls the
fixture function.

## FixtureManager.parsefactories#for:name in dir(holderobj)/if:fixture_def.has_location/else/assign:i {lead}
fixturedefs with no location are at the front
so this inserts the current fixturedef after the
existing fixturedefs from external plugins but
before the fixturedefs provided in conftests.

## FixtureManager.getfixturedefs {doc}
Get a list of fixtures which are applicable to the given node id.

        :param str argname: Name of the fixture to search for.
        :param str nodeid: Full node id of the requesting test.
        :rtype: Sequence[FixtureDef]
        
