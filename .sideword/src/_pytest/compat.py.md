---
style: plain
---

## <module> {doc}

python version compatibility code


## enum {lead}
Only available in Python 3.4+ or as a backport

## <module>#if:_PY3~2/else/import:collections~1 {lead}
those raise DeprecationWarnings in Python >=3.7

## exc_clear {lead}
used to work around a python2 exception info leak

## REGEX_TYPE {lead}
The type of re.compile objects is not exposed in Python.

## iscoroutinefunction {doc}
Return True if func is a decorated coroutine function.

    Note: copied and modified from Python 3.5's builtin couroutines.py to avoid import asyncio directly,
    which in turns also initializes the "logging" module as side-effect (see issue #8).
    

## num_mock_patch_args {doc}
 return number of arguments used up by mock arguments (if any) 

## getfuncargnames {doc}
Returns the names of a function's mandatory arguments.

    This should return the names of all function arguments that:
        * Aren't bound to an instance or type as in instance or class methods.
        * Don't have default values.
        * Aren't bound with functools.partial.
        * Aren't replaced with mocks.

    The is_method and cls arguments indicate that the function should
    be treated as a bound method even though it's not unless, only in
    the case of cls, the function is a static method.

    @RonnyPfannschmidt: This function should be refactored when we
    revisit fixtures. The fixture mechanism should ask the node for
    the fixture names, and not try to obtain directly from the
    function object well after collection has occurred.

    

## getfuncargnames#try {lead}
The parameters attribute of a Signature object contains an
ordered mapping of parameter names to Parameter instances.  This
creates a tuple of the names of the parameters that don't have
defaults.

## getfuncargnames#if:is_method or ( cls and not isinstance(cls.__dict__.get(function.__name__, None), staticmethod) ) {lead}
If this function should be treated as a bound method even though
it's passed as an unbound method or function, remove the first
parameter name.

## getfuncargnames#if:hasattr(function, "__wrapped__") {lead}
Remove any names that will be replaced with mocks.

## dummy_context_manager {doc}
Context manager that does nothing, useful in situations where you might need an actual context manager or not
    depending on some condition. Using this allow to keep the same code

## get_default_arg_names#return {lead}
Note: this code intentionally mirrors the code at the beginning of getfuncargnames,
to get the arguments which were excluded from its result because they had default values

## _bytes_to_ascii~2#if:val/assign:encoded_bytes, _ {lead}
source: http://goo.gl/bGsnwC

## _bytes_to_ascii~2#if:val/else/return {lead}
empty bytes crashes codecs.escape_encode (#1087)

## ascii_escaped~1 {doc}
If val is pure ascii, returns it as a str().  Otherwise, escapes
        bytes objects into a sequence of escaped bytes:

        b'\xc3\xb4\xc5\xd6' -> u'\\xc3\\xb4\\xc5\\xd6'

        and escapes unicode objects into a sequence of escaped unicode
        ids, e.g.:

        '4\\nV\\U00043efa\\x0eMXWB\\x1e\\u3028\\u15fd\\xcd\\U0007d944'

        note:
           the obvious "v.decode('unicode-escape')" will return
           valid utf-8 unicode if it finds them in bytes, but we
           want to return escaped bytes for any byte, even if they match
           a utf-8 string.

        

## ascii_escaped~2 {doc}
In py2 bytes and str are the same type, so return if it's a bytes
        object, return it unchanged if it is a full ascii string,
        otherwise escape it into its binary form.

        If it's a unicode string, change the unicode characters into
        unicode escapes.

        

## _PytestWrapper {doc}
Dummy wrapper around a function object for internal use only.

    Used to correctly unwrap the underlying function object
    when we are creating fixtures, because we wrap the function object ourselves with a decorator
    to issue warnings when the fixture function is called directly.
    

## get_real_func {doc}
 gets the real function object of the (possibly) wrapped object by
    functools.wraps or functools.partial.
    

## get_real_func#for:i in range(100)/assign:new_obj~1 {lead}
__pytest_wrapped__ is set by @pytest.fixture when wrapping the fixture function
to trigger a warning if it gets called directly instead of by pytest: we don't
want to unwrap further than this otherwise we lose useful wrappings like @mock.patch (#3774)

## get_real_method {doc}

    Attempts to obtain the real function object that might be wrapping ``obj``, while at the same time
    returning a bound method to ``holder`` if the original object was a bound method.
    

## getfslineno#assign:obj {lead}
xxx let decorators etc specify a sane ordering

## safe_getattr {doc}
 Like getattr but return default upon any Exception or any OutcomeException.

    Attribute access can potentially fail for 'evil' Python objects.
    See issue #214.
    It catches OutcomeException because of #2490 (issue #580), new outcomes are derived from BaseException
    instead of Exception (for more details check #2707)
    

## safe_isclass {doc}
Ignore any exception via isinstance on Python 3.

## _is_unittest_unexpected_success_a_failure {doc}
Return if the test suite should fail if an @expectedFailure unittest test PASSES.

    From https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestResult.wasSuccessful:
        Changed in version 3.4: Returns False if there were any
        unexpectedSuccesses from tests marked with the expectedFailure() decorator.
    

## safe_str~1 {doc}
returns v as string

## safe_str~2 {doc}
returns v as string, converting to ascii if necessary

## _setup_collect_fakemodule#assign:pytest.collect.__all__ {trail}
used for setns

## <module>#if:_PY2/import:py.io {lead}
Without this the test_dupfile_on_textio will fail, otherwise CaptureIO could directly inherit from StringIO.

## FuncargnamesCompatAttr {doc}
 helper class so that Metafunc, Function and FixtureRequest
    don't need to each define the "funcargnames" compatibility attribute.
    

## FuncargnamesCompatAttr.funcargnames {doc}
 alias attribute for ``fixturenames`` for pre-2.3 compatibility
