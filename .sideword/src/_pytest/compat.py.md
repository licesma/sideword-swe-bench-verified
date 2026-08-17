---
style: plain
---

## <module> {doc}
Python version compatibility code.

## LEGACY_PATH {lead~1}
: constant to prepare valuing pylib path replacements/lazy proxies later on
 intended for removal in pytest 8.0 or 9.0

## LEGACY_PATH {lead~2}
intentional space to create a fake difference for the verification

## legacy_path {doc}
Internal wrapper to prepare lazy proxies for legacy_path instances

## NotSetType {lead}
Singleton type for NOTSET, as described in:
https://www.python.org/dev/peps/pep-0484/#support-for-singleton-types-in-unions

## iscoroutinefunction {doc}
Return True if func is a coroutine function (a function defined with async
    def syntax, and doesn't contain yield), or a function decorated with
    @asyncio.coroutine.

    Note: copied and modified from Python 3.5's builtin couroutines.py to avoid
    importing asyncio directly, which in turns also initializes the "logging"
    module as a side-effect (see issue #8).
    

## is_async_function {doc}
Return True if the given function seems to be an async function or
    an async generator.

## num_mock_patch_args {doc}
Return number of arguments used up by mock arguments (if any).

## getfuncargnames {doc}
Return the names of a function's mandatory arguments.

    Should return the names of all function arguments that:
    * Aren't bound to an instance or type as in instance or class methods.
    * Don't have default values.
    * Aren't bound with functools.partial.
    * Aren't replaced with mocks.

    The is_method and cls arguments indicate that the function should
    be treated as a bound method even though it's not unless, only in
    the case of cls, the function is a static method.

    The name parameter should be the original name in which the function was collected.
    

## getfuncargnames#returns {post}
TODO(RonnyPfannschmidt): This function should be refactored when we
revisit fixtures. The fixture mechanism should ask the node for
the fixture names, and not try to obtain directly from the
function object well after collection has occurred.

## getfuncargnames#try {lead}
The parameters attribute of a Signature object contains an
ordered mapping of parameter names to Parameter instances.  This
creates a tuple of the names of the parameters that don't have
defaults.

## getfuncargnames#if:is_method or ( cls and not isinstance( inspect.getattr_static(cls, name, default=None), staticmethod ) ) {lead}
If this function should be treated as a bound method even though
it's passed as an unbound method or function, remove the first
parameter name.

## getfuncargnames#if:is_method or ( cls and not isinstance( inspect.getattr_static(cls, name, default=None), staticmethod ) )/assign:arg_names {lead}
Not using `getattr` because we don't want to resolve the staticmethod.
Not using `cls.__dict__` because we want to check the entire MRO.

## getfuncargnames#if:hasattr(function, "__wrapped__") {lead}
Remove any names that will be replaced with mocks.

## get_default_arg_names#return {lead}
Note: this code intentionally mirrors the code at the beginning of
getfuncargnames, to get the arguments which were excluded from its result
because they had default values.

## ascii_escaped {doc}
If val is pure ASCII, return it as an str, otherwise, escape
    bytes objects into a sequence of escaped bytes:

    b'\xc3\xb4\xc5\xd6' -> r'\xc3\xb4\xc5\xd6'

    and escapes unicode objects into a sequence of escaped unicode
    ids, e.g.:

    r'4\nV\U00043efa\x0eMXWB\x1e\u3028\u15fd\xcd\U0007d944'

    Note:
       The obvious "v.decode('unicode-escape')" will return
       valid UTF-8 unicode if it finds them in bytes, but we
       want to return escaped bytes for any byte, even if they match
       a UTF-8 string.
    

## _PytestWrapper {doc}
Dummy wrapper around a function object for internal use only.

    Used to correctly unwrap the underlying function object when we are
    creating fixtures, because we wrap the function object ourselves with a
    decorator to issue warnings when the fixture function is called directly.
    

## get_real_func {doc}
Get the real function object of the (possibly) wrapped object by
    functools.wraps or functools.partial.

## get_real_func#for:i in range(100)/assign:new_obj~1 {lead}
__pytest_wrapped__ is set by @pytest.fixture when wrapping the fixture function
to trigger a warning if it gets called directly instead of by pytest: we don't
want to unwrap further than this otherwise we lose useful wrappings like @mock.patch (#3774)

## get_real_method {doc}
Attempt to obtain the real function object that might be wrapping
    ``obj``, while at the same time returning a bound method to ``holder`` if
    the original object was a bound method.

## safe_getattr {doc}
Like getattr but return default upon any Exception or any OutcomeException.

    Attribute access can potentially fail for 'evil' Python objects.
    See issue #214.
    It catches OutcomeException because of #2490 (issue #580), new outcomes
    are derived from BaseException instead of Exception (for more details
    check #2707).
    

## safe_isclass {doc}
Ignore any exception via isinstance on Python 3.

## assert_never {lead}
Perform exhaustiveness checking.

Consider this example:

    MyUnion = Union[int, str]

    def handle(x: MyUnion) -> int {
        if isinstance(x, int):
            return 1
        elif isinstance(x, str):
            return 2
        else:
            raise Exception('unreachable')

Now suppose we add a new variant:

    MyUnion = Union[int, str, bytes]

After doing this, we must remember ourselves to go and update the handle
function to handle the new variant.

With `assert_never` we can do better:

    // raise Exception('unreachable')
    return assert_never(x)

Now, if we forget to handle the new variant, the type-checker will emit a
compile-time error, instead of the runtime error we would have gotten
previously.

This also work for Enums (if you use `is` to compare) and Literals.
