---
style: numpy
---

## <module> {doc}

Helper functions for deprecating parts of the Matplotlib API.

This documentation is only relevant for Matplotlib developers, not for users.

.. warning::

    This module is for internal use only.  Do not use it in your own code.
    We may change the API at any time with no warning.



## MatplotlibDeprecationWarning {doc}
A class for issuing deprecation warnings for Matplotlib users.

## warn_deprecated {doc}

    Display a standardized deprecation.

    Parameters
    ----------
    since : str
        The release at which this API became deprecated.
    message : str, optional
        Override the default deprecation message.  The ``%(since)s``,
        ``%(name)s``, ``%(alternative)s``, ``%(obj_type)s``, ``%(addendum)s``,
        and ``%(removal)s`` format specifiers will be replaced by the values
        of the respective arguments passed to this function.
    name : str, optional
        The name of the deprecated object.
    alternative : str, optional
        An alternative API that the user may use in place of the deprecated
        API.  The deprecation warning will tell the user about this alternative
        if provided.
    pending : bool, optional
        If True, uses a PendingDeprecationWarning instead of a
        DeprecationWarning.  Cannot be used together with *removal*.
    obj_type : str, optional
        The object type being deprecated.
    addendum : str, optional
        Additional text appended directly to the final message.
    removal : str, optional
        The expected removal version.  With the default (an empty string), a
        removal version is automatically computed from *since*.  Set to other
        Falsy values to not schedule a removal date.  Cannot be used together
        with *pending*.

    Examples
    --------
    ::

        # To warn of the deprecation of "matplotlib.name_of_module"
        warn_deprecated('1.4.0', name='matplotlib.name_of_module',
                        obj_type='module')
    

## deprecated {doc}

    Decorator to mark a function, a class, or a property as deprecated.

    When deprecating a classmethod, a staticmethod, or a property, the
    ``@deprecated`` decorator should go *under* ``@classmethod`` and
    ``@staticmethod`` (i.e., `deprecated` should directly decorate the
    underlying callable), but *over* ``@property``.

    When deprecating a class ``C`` intended to be used as a base class in a
    multiple inheritance hierarchy, ``C`` *must* define an ``__init__`` method
    (if ``C`` instead inherited its ``__init__`` from its own base class, then
    ``@deprecated`` would mess up ``__init__`` inheritance when installing its
    own (deprecation-emitting) ``C.__init__``).

    Parameters are the same as for `warn_deprecated`, except that *obj_type*
    defaults to 'class' if decorating a class, 'attribute' if decorating a
    property, and 'function' otherwise.

    Examples
    --------
    ::

        @deprecated('1.4.0')
        def the_function_to_deprecate():
            pass
    

## deprecated.deprecate.finalize~1#try/except:AttributeError {trail}
Can't set on some extension objects.

## deprecated.deprecate#if:not old_doc/assign:new_doc {lead}
This is to prevent a spurious 'unexpected unindent' warning from
docutils when the original docstring was blank.

## deprecate_privatize_attribute {doc}

    Helper to deprecate public access to an attribute (or method).

    This helper should only be used at class scope, as follows::

        class Foo:
            attr = _deprecate_privatize_attribute(*args, **kwargs)

    where *all* parameters are forwarded to `deprecated`.  This form makes
    ``attr`` a property which forwards read and write access to ``self._attr``
    (same name but with a leading underscore), with a deprecation warning.
    Note that the attribute name is derived from *the name this helper is
    assigned to*.  This helper also works for deprecating methods.
    

## DECORATORS {lead}
Used by _copy_docstring_and_deprecators to redecorate pyplot wrappers and
boilerplate.py to retrieve original signatures.  It may seem natural to store
this information as an attribute on the wrapper, but if the wrapper gets
itself functools.wraps()ed, then such attributes are silently propagated to
the outer wrapper, which is not desired.

## rename_parameter {doc}

    Decorator indicating that parameter *old* of *func* is renamed to *new*.

    The actual implementation of *func* should use *new*, not *old*.  If *old*
    is passed to *func*, a DeprecationWarning is emitted, and its value is
    used, even if *new* is also passed by keyword (this is to simplify pyplot
    wrapper functions, which always pass *new* explicitly to the Axes method).
    If *new* is also passed but positionally, a TypeError will be raised by the
    underlying function during argument binding.

    Examples
    --------
    ::

        @_api.rename_parameter("3.1", "bad_name", "good_name")
        def func(good_name): ...
    

## rename_parameter#assign:DECORATORS[wrapper] {lead}
wrapper() must keep the same documented signature as func(): if we
instead made both *old* and *new* appear in wrapper()'s signature, they
would both show up in the pyplot function for an Axes method as well and
pyplot would explicitly pass both arguments to the Axes method.

## delete_parameter {doc}

    Decorator indicating that parameter *name* of *func* is being deprecated.

    The actual implementation of *func* should keep the *name* parameter in its
    signature, or accept a ``**kwargs`` argument (through which *name* would be
    passed).

    Parameters that come after the deprecated parameter effectively become
    keyword-only (as they cannot be passed positionally without triggering the
    DeprecationWarning on the deprecated parameter), and should be marked as
    such after the deprecation period has passed and the deprecated parameter
    is removed.

    Parameters other than *since*, *name*, and *func* are keyword-only and
    forwarded to `.warn_deprecated`.

    Examples
    --------
    ::

        @_api.delete_parameter("3.1", "unused")
        def func(used_arg, other_arg, unused, more_args): ...
    

## delete_parameter#assign:kwargs_name {lead}
Name of `**kwargs` parameter of the decorated function, typically
"kwargs" if such a parameter exists, or None if the decorated function
doesn't accept `**kwargs`.

## delete_parameter#if:name in signature.parameters/if:not is_varargs and not is_varkwargs/assign:name_idx {lead~1}
Deprecated parameter can't be passed positionally.

## delete_parameter#if:name in signature.parameters/if:not is_varargs and not is_varkwargs/assign:name_idx {lead~2}
If call site has no more than this number of parameters, the
deprecated parameter can't have been passed positionally.

## delete_parameter#if:name in signature.parameters/if:not is_varargs and not is_varkwargs/else/assign:name_idx {trail}
Deprecated parameter can always have been passed.

## delete_parameter#if:name in signature.parameters/else/assign:name_idx {lead}
Deprecated parameter can't be passed positionally.

## delete_parameter.wrapper#if:len(inner_args) <= name_idx and name not in inner_kwargs/return {lead}
Early return in the simple, non-deprecated case (much faster than
calling bind()).

## delete_parameter.wrapper#if:is_varargs and arguments.get(name)/elif:any(name in d and d[name] != _deprecated_parameter for d in [arguments, arguments.get(kwargs_name, {})]) {lead}
We cannot just check `name not in arguments` because the pyplot
wrappers always pass all arguments explicitly.

## make_keyword_only {doc}

    Decorator indicating that passing parameter *name* (or any of the following
    ones) positionally to *func* is being deprecated.

    When used on a method that has a pyplot wrapper, this should be the
    outermost decorator, so that :file:`boilerplate.py` can access the original
    signature.
    

## make_keyword_only.wrapper#if:len(args) > name_idx {lead}
Don't use signature.bind here, as it would fail when stacked with
rename_parameter and an "old" argument name is passed in
(signature.bind would fail, but the actual call would succeed).

## make_keyword_only#assign:wrapper.__signature__ {lead}
Don't modify *func*'s signature, as boilerplate.py needs it.

## deprecate_method_override {doc}

    Return ``obj.method`` with a deprecation if it was overridden, else None.

    Parameters
    ----------
    method
        An unbound method, i.e. an expression of the form
        ``Class.method_name``.  Remember that within the body of a method, one
        can always use ``__class__`` to refer to the class that is currently
        being defined.
    obj
        Either an object of the class where *method* is defined, or a subclass
        of that class.
    allow_empty : bool, default: False
        Whether to allow overrides by "empty" methods without emitting a
        warning.
    **kwargs
        Additional parameters passed to `warn_deprecated` to generate the
        deprecation warning; must at least include the "since" key.
    

## deprecate_method_override.empty_with_docstring {doc}
doc

## deprecate_method_override#assign:bound_base {lead}
If obj is a class, then we need to use unbound methods.
