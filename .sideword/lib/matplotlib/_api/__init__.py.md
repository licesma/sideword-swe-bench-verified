---
style: numpy
---

## <module> {doc}

Helper functions for managing the Matplotlib API.

This documentation is only relevant for Matplotlib developers, not for users.

.. warning::

    This module and its submodules are for internal use only.  Do not use them
    in your own code.  We may change the API at any time with no warning.



## classproperty {doc}

    Like `property`, but also triggers on access via the class, and it is the
    *class* that's passed as argument.

    Examples
    --------
    ::

        class C:
            @classproperty
            def foo(cls):
                return cls.__name__

        assert C.foo == "C"
    

## classproperty._doc {lead}
docs are ignored for now

## check_isinstance {lead}
In the following check_foo() functions, the first parameter starts with an
underscore because it is intended to be positional-only (e.g., so that
`_api.check_isinstance([...], types=foo)` doesn't fail.

## check_isinstance#for:k, v in kwargs.items()/if:not isinstance(v, types)/if:"None" in names {trail}
Move it to the end for better wording.

## caching_module_getattr {doc}

    Helper decorator for implementing module-level ``__getattr__`` as a class.

    This decorator must be used at the module toplevel as follows::

        @caching_module_getattr
        class __getattr__:  # The class *must* be named ``__getattr__``.
            @property  # Only properties are taken into account.
            def name(self): ...

    The ``__getattr__`` class will be replaced by a ``__getattr__``
    function such that trying to access ``name`` on the module will
    resolve the corresponding property (which may be decorated e.g. with
    ``_api.deprecated`` for deprecating module globals).  The properties are
    all implicitly cached.  Moreover, a suitable AttributeError is generated
    and raised if no property with the given name exists.
    

## caching_module_getattr#assign:props {lead}
Don't accidentally export cls dunders.

## define_aliases {doc}

    Class decorator for defining property aliases.

    Use as ::

        @_api.define_aliases({"property": ["alias", ...], ...})
        class C: ...

    For each property, if the corresponding ``get_property`` is defined in the
    class so far, an alias named ``get_alias`` will be defined; the same will
    be done for setters.  If neither the getter nor the setter exists, an
    exception will be raised.

    The alias map is stored as the ``_alias_map`` attribute on the class and
    can be used by `.normalize_kwargs` (which assumes that higher priority
    aliases come last).
    

## define_aliases#if:cls is None {trail}
Return the actual class decorator.

## define_aliases.make_alias {trail}
Enforce a closure over *name*.

## define_aliases#if:conflicting/raise:NotImplementedError {lead}
Need to decide on conflict resolution policy.

## select_matching_signature {doc}

    Select and call the function that accepts ``*args, **kwargs``.

    *funcs* is a list of functions which should not raise any exception (other
    than `TypeError` if the arguments passed do not match their signature).

    `select_matching_signature` tries to call each of the functions in *funcs*
    with ``*args, **kwargs`` (in the order in which they are given).  Calls
    that fail with a `TypeError` are silently skipped.  As soon as a call
    succeeds, `select_matching_signature` returns its return value.  If no
    function accepts ``*args, **kwargs``, then the `TypeError` raised by the
    last failing call is re-raised.

    Callers should normally make sure that any ``*args, **kwargs`` can only
    bind a single *func* (to avoid any ambiguity), although this is not checked
    by `select_matching_signature`.

    Notes
    -----
    `select_matching_signature` is intended to help implementing
    signature-overloaded functions.  In general, such functions should be
    avoided, except for back-compatibility concerns.  A typical use pattern is
    ::

        def my_func(*args, **kwargs):
            params = select_matching_signature(
                [lambda old1, old2: locals(), lambda new: locals()],
                *args, **kwargs)
            if "old1" in params:
                warn_deprecated(...)
                old1, old2 = params.values()  # note that locals() is ordered.
            else:
                new, = params.values()
            # do things with params

    which allows *my_func* to be called either with two parameters (*old1* and
    *old2*) or a single one (*new*).  Note that the new signature is given
    last, so that callers get a `TypeError` corresponding to the new signature
    if the arguments they passed in do not match any signature.
    

## select_matching_signature#for:i, func in enumerate(funcs) {lead}
Rather than relying on locals() ordering, one could have just used func's
signature (``bound = inspect.signature(func).bind(*args, **kwargs);
bound.apply_defaults(); return bound``) but that is significantly slower.

## nargs_error {doc}
Generate a TypeError to be raised by function calls with wrong arity.

## kwarg_error {doc}

    Generate a TypeError to be raised by function calls with wrong kwarg.

    Parameters
    ----------
    name : str
        The name of the calling function.
    kw : str or Iterable[str]
        Either the invalid keyword argument name, or an iterable yielding
        invalid keyword arguments (e.g., a ``kwargs`` dict).
    

## recursive_subclasses {doc}
Yield *cls* and direct and indirect subclasses of *cls*.

## warn_external {doc}

    `warnings.warn` wrapper that sets *stacklevel* to "outside Matplotlib".

    The original emitter of the warning can be obtained by patching this
    function back to `warnings.warn`, i.e. ``_api.warn_external =
    warnings.warn`` (or ``functools.partial(warnings.warn, stacklevel=2)``,
    etc.).
    

## warn_external#for:stacklevel in itertools.count(1)/if:frame is None/break {lead}
when called in embedded context may hit frame is None

## warn_external#for:stacklevel in itertools.count(1)/if:frame is None/break {post}
Work around sphinx-gallery not setting __name__.
