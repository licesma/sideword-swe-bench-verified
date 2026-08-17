---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
Sundry function and class decorators.

## deprecated {doc}

    Used to mark a function or class as deprecated.

    To mark an attribute as deprecated, use `deprecated_attribute`.

    Parameters
    ----------
    since : str
        The release at which this API became deprecated.  This is
        required.

    message : str, optional
        Override the default deprecation message.  The format
        specifier ``func`` may be used for the name of the function,
        and ``alternative`` may be used in the deprecation message
        to insert the name of an alternative to the deprecated
        function. ``obj_type`` may be used to insert a friendly name
        for the type of object being deprecated.

    name : str, optional
        The name of the deprecated function or class; if not provided
        the name is automatically determined from the passed in
        function or class, though this is useful in the case of
        renamed functions, where the new function is just assigned to
        the name of the deprecated function.  For example::

            def new_function():
                ...
            oldFunction = new_function

    alternative : str, optional
        An alternative function or class name that the user may use in
        place of the deprecated object.  The deprecation warning will
        tell the user about this alternative if provided.

    pending : bool, optional
        If True, uses a AstropyPendingDeprecationWarning instead of a
        ``warning_type``.

    obj_type : str, optional
        The type of this object, if the automatically determined one
        needs to be overridden.

    warning_type : Warning
        Warning to be issued.
        Default is `~astropy.utils.exceptions.AstropyDeprecationWarning`.
    

## deprecated.deprecate_doc {doc}

        Returns a given docstring with a deprecation message prepended
        to it.
        

## deprecated.deprecate_doc#if:not old_doc~2/assign:new_doc {lead}
This is to prevent a spurious 'unexpected unindent' warning from
docutils when the original docstring was blank.

## deprecated.get_function {doc}

        Given a function or classmethod (or other function wrapper type), get
        the function object.
        

## deprecated.deprecate_function {doc}

        Returns a wrapped function that displays ``warning_type``
        when it is called.
        

## deprecated.deprecate_function#if:type(func) is not type(str.__dict__["__add__"]) {lead}
If this is an extension function, we can't call
functools.wraps on it, but we normally don't care.
This crazy way to get the type of a wrapper descriptor is
straight out of the Python 3.3 inspect module docs.

## deprecated.deprecate_class {doc}

        Update the docstring and wrap the ``__init__`` in-place (or ``__new__``
        if the class or any of the bases overrides ``__new__``) so it will give
        a deprecation warning when an instance is created.

        This won't work for extension classes because these can't be modified
        in-place and the alternatives don't work in the general case:

        - Using a new class that looks and behaves like the original doesn't
          work because the __new__ method of extension types usually makes sure
          that it's the same class or a subclass.
        - Subclassing the class and return the subclass can lead to problems
          with pickle and will look weird in the Sphinx docs.
        

## deprecated_attribute {doc}

    Used to mark a public attribute as deprecated.  This creates a
    property that will warn when the given attribute name is accessed.
    To prevent the warning (i.e. for internal code), use the private
    name for the attribute by prepending an underscore
    (i.e. ``self._name``), or set an alternative explicitly.

    Parameters
    ----------
    name : str
        The name of the deprecated attribute.

    since : str
        The release at which this API became deprecated.  This is
        required.

    message : str, optional
        Override the default deprecation message.  The format
        specifier ``name`` may be used for the name of the attribute,
        and ``alternative`` may be used in the deprecation message
        to insert the name of an alternative to the deprecated
        function.

    alternative : str, optional
        An alternative attribute that the user may use in place of the
        deprecated attribute.  The deprecation warning will tell the
        user about this alternative if provided.

    pending : bool, optional
        If True, uses a AstropyPendingDeprecationWarning instead of
        ``warning_type``.

    warning_type : Warning
        Warning to be issued.
        Default is `~astropy.utils.exceptions.AstropyDeprecationWarning`.

    Examples
    --------
    ::

        class MyClass:
            # Mark the old_name as deprecated
            old_name = deprecated_attribute("old_name", "0.1")

            def method(self):
                self._old_name = 42

        class MyClass2:
            old_name = deprecated_attribute(
                "old_name", "1.2", alternative="new_name"
            )

            def method(self):
                self.new_name = 24
    

## deprecated_renamed_argument#if:isinstance(old_name, cls_iter)/if:not isinstance(arg_in_kwargs, cls_iter) {lead}
Assume that new_name and since are correct (tuple/list with the
appropriate length) in the spirit of the "consenting adults". But the
optional parameters may not be set, so if these are not iterables
wrap them.

## deprecated_renamed_argument#if:isinstance(old_name, cls_iter)/else/assign:n {lead}
To allow a uniform approach later on, wrap all arguments in lists.

## deprecated_renamed_argument.decorator#assign:arguments {lead}
The named arguments of the function.

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i] {lead}
Determine the position of the argument.

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:new_name[i] is None/else {lead}
In case the argument is not found in the list of arguments
the only remaining possibility is that it should be caught
by some kind of **kwargs argument.
This case has to be explicitly specified, otherwise throw
an exception!

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:param.kind == param.POSITIONAL_OR_KEYWORD {lead~1}
There are several possibilities now:

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:param.kind == param.POSITIONAL_OR_KEYWORD {lead~2}
1.) Positional or keyword argument:

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:param.kind == param.POSITIONAL_OR_KEYWORD/elif:param.kind == param.KEYWORD_ONLY {lead}
2.) Keyword only argument:

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:param.kind == param.POSITIONAL_OR_KEYWORD/elif:param.kind == param.KEYWORD_ONLY/assign:position[i] {lead}
These cannot be specified by position.

## deprecated_renamed_argument.decorator#for:i in range(n)/if:arg_in_kwargs[i]/else/if:param.kind == param.POSITIONAL_OR_KEYWORD/else {lead}
3.) positional-only argument, varargs, varkwargs or some
    unknown type:

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs {lead}
The only way to have oldkeyword inside the function is
that it is passed as kwarg because the oldkeyword
parameter was renamed to newkeyword.

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/if:not pending[i] {lead}
Display the deprecation warning only when it's not
pending.

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/assign:newarg_in_args {lead}
Check if the newkeyword was given as well.

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/if:newarg_in_args or newarg_in_kwargs/if:not pending[i]/if:relax[i] {lead}
If both are given print a Warning if relax is
True or raise an Exception is relax is False.

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/if:newarg_in_args or newarg_in_kwargs/else/if:new_name[i] is not None {lead}
Pass the value of the old argument with the
name of the new argument to the function

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/if:newarg_in_args or newarg_in_kwargs/else/if:new_name[i] is not None/else {lead}
If old argument has no replacement, cast it back.
https://github.com/astropy/astropy/issues/9914

## deprecated_renamed_argument.decorator.wrapper#for:i in range(n)/if:old_name[i] in kwargs/elif:not pending[i] and not new_name[i] and position[i] and len(args) > position[i] {lead}
Deprecated keyword without replacement is given as
positional argument.

## classproperty {lead}
TODO: This can still be made to work for setters by implementing an
accompanying metaclass that supports it; we just don't need that right this
second

## classproperty.__new__.wrapper {lead}
Being used as a decorator--return a wrapper that implements
decorator syntax

## classproperty._lock {trail}
Protects _cache

## classproperty.__init__#if:doc is not None {lead}
There is a buglet in Python where self.__doc__ doesn't
get set properly on instances of property subclasses if
the doc argument was used rather than taking the docstring
from fget
Related Python issue: https://bugs.python.org/issue24766

## classproperty.__get__#if:self._lazy/if:val is _NotFound/with:self._lock/assign:val {lead}
Check if another thread initialised before we locked.

## classproperty.__get__#if:self._lazy/else/assign:val {lead}
The base property.__get__ will just return self here;
instead we pass objtype through to the original wrapped
function (which takes the class as its sole argument)

## classproperty._wrap_fget.fget#decorator:functools.wraps {lead}
Using stock functools.wraps instead of the fancier version
found later in this module, which is overkill for this purpose

## lazyproperty {lead}
Adapted from the recipe at
http://code.activestate.com/recipes/363602-lazy-property-evaluation

## lazyproperty.__get__#try/if:val is _NotFound/with:self._lock/assign:val {lead}
Check if another thread beat us to it.

## lazyproperty.__set__#if:self.fset/if:ret is not None and obj_dict.get(self._key) is ret/return {lead}
By returning the value set the setter signals that it
took over setting the value in obj.__dict__; this
mechanism allows it to override the input value

## lazyproperty.__delete__#call:obj.__dict__.pop/arg:self._key {trail}
Delete if present

## format_doc.set_docstring#if:docstring is None/assign:doc {lead}
None means: use the objects __doc__

## format_doc.set_docstring#if:docstring is None/assign:obj.__doc__ {lead}
Delete documentation in this case so we don't end up with
awkwardly self-inserted docs.

## format_doc.set_docstring#if:docstring is None/elif:isinstance(docstring, str)/assign:doc {lead}
String: use the string that was given

## format_doc.set_docstring#if:docstring is None/else/assign:doc {lead}
Something else: Use the __doc__ of this

## format_doc.set_docstring#if:not doc/raise:ValueError {lead}
In case the docstring is empty it's probably not what was wanted.

## format_doc.set_docstring#assign:kwargs["__doc__"] {lead}
If the original has a not-empty docstring append it to the format
kwargs.
