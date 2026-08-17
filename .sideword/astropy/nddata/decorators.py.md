---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## SUPPORTED_PROPERTIES {lead}
All supported properties are optional except "data" which is mandatory!

## support_nddata {doc}
Decorator to wrap functions that could accept an NDData instance with
    its properties passed as function arguments.

    Parameters
    ----------
    _func : callable, None, optional
        The function to decorate or ``None`` if used as factory. The first
        positional argument should be ``data`` and take a numpy array. It is
        possible to overwrite the name, see ``attribute_argument_mapping``
        argument.
        Default is ``None``.

    accepts : class, optional
        The class or subclass of ``NDData`` that should be unpacked before
        calling the function.
        Default is ``NDData``

    repack : bool, optional
        Should be ``True`` if the return should be converted to the input
        class again after the wrapped function call.
        Default is ``False``.

        .. note::
           Must be ``True`` if either one of ``returns`` or ``keeps``
           is specified.

    returns : iterable, None, optional
        An iterable containing strings which returned value should be set
        on the class. For example if a function returns data and mask, this
        should be ``['data', 'mask']``. If ``None`` assume the function only
        returns one argument: ``'data'``.
        Default is ``None``.

        .. note::
           Must be ``None`` if ``repack=False``.

    keeps : iterable. None, optional
        An iterable containing strings that indicate which values should be
        copied from the original input to the returned class. If ``None``
        assume that no attributes are copied.
        Default is ``None``.

        .. note::
           Must be ``None`` if ``repack=False``.

    attribute_argument_mapping :
        Keyword parameters that optionally indicate which function argument
        should be interpreted as which attribute on the input. By default
        it assumes the function takes a ``data`` argument as first argument,
        but if the first argument is called ``input`` one should pass
        ``support_nddata(..., data='input')`` to the function.

    Returns
    -------
    decorator_factory or decorated_function : callable
        If ``_func=None`` this returns a decorator, otherwise it returns the
        decorated ``_func``.

    Notes
    -----
    If properties of ``NDData`` are set but have no corresponding function
    argument a Warning is shown.

    If a property is set of the ``NDData`` are set and an explicit argument is
    given, the explicitly given argument is used and a Warning is shown.

    The supported properties are:

    - ``mask``
    - ``unit``
    - ``wcs``
    - ``meta``
    - ``uncertainty``
    - ``flags``

    Examples
    --------
    This function takes a Numpy array for the data, and some WCS information
    with the ``wcs`` keyword argument::

        def downsample(data, wcs=None):
            # downsample data and optionally WCS here
            pass

    However, you might have an NDData instance that has the ``wcs`` property
    set and you would like to be able to call the function with
    ``downsample(my_nddata)`` and have the WCS information, if present,
    automatically be passed to the ``wcs`` keyword argument.

    This decorator can be used to make this possible::

        @support_nddata
        def downsample(data, wcs=None):
            # downsample data and optionally WCS here
            pass

    This function can now either be called as before, specifying the data and
    WCS separately, or an NDData instance can be passed to the ``data``
    argument.
    

## support_nddata#if:(returns is not None or keeps is not None) and not repack/else/if:returns is None {lead}
Use empty lists for returns and keeps so we don't need to check
if any of those is None later on.

## support_nddata#assign:attr_arg_map {lead}
Short version to avoid the long variable name later.

## support_nddata.support_nddata_decorator#assign:func_args, func_kwargs {lead}
Find out args and kwargs

## support_nddata.support_nddata_decorator#for:param_name, param in sig.items()/try/except:ValueError {lead}
The comparison to param.empty may fail if the default is a
numpy array or something similar. So if the comparison fails then
it's quite obvious that there was a default and it should be
appended to the "func_kwargs".

## support_nddata.support_nddata_decorator#if:not func_args or func_args[0] != attr_arg_map.get("data", "data") {lead}
First argument should be data

## support_nddata.support_nddata_decorator.wrapper#if:unpack {lead}
If data is an NDData instance, we can try and find properties
that can be passed as kwargs.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None) {lead}
We loop over a list of pre-defined properties

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/try {lead}
We only need to do something if the property exists on
the NDData object

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/if:prop == "meta" and not value {lead}
Skip if the property exists but is None or empty.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/assign:propmatch {lead}
Warn if the property is set but not used by the function.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/if:propmatch in bound_args.arguments {lead}
Check if the property was explicitly given and issue a
Warning if it is.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/if:propmatch in bound_args.arguments/if:propmatch in func_args or ( propmatch in func_kwargs and ( bound_args.arguments[propmatch] is not sig[propmatch].default ) ) {lead}
If it's in the func_args it's trivial but if it was
in the func_kwargs we need to compare it to the
default.
Comparison to the default is done by comparing their
identity, this works because defaults in function
signatures are only created once and always reference
the same item.
FIXME: Python interns some values, for example the
integers from -5 to 255 (any maybe some other types
as well). In that case the default is
indistinguishable from an explicitly passed kwarg
and it won't notice that and use the attribute of the
NDData.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/for:prop in islice(SUPPORTED_PROPERTIES, 1, None)/assign:kwargs[propmatch] {lead}
Otherwise use the property as input for the function.

## support_nddata.support_nddata_decorator.wrapper#if:unpack/assign:data {lead}
Finally, replace data by the data attribute

## support_nddata.support_nddata_decorator.wrapper#if:unpack and repack/if:len(returns) > 1 {lead}
If there are multiple required returned arguments make sure
the result is a tuple (because we don't want to unpack
numpy arrays or compare their length, never!) and has the
same length.

## support_nddata#if:_func is not None {lead}
If _func is set, this means that the decorator was used without
parameters so we have to return the result of the
support_nddata_decorator decorator rather than the decorator itself
