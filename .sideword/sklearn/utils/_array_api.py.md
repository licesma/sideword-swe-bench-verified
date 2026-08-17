---
style: numpy
---

## <module> {doc}
Tools to support array_api.

## _ArrayAPIWrapper {doc}
sklearn specific Array API compatibility wrapper

    This wrapper makes it possible for scikit-learn maintainers to
    deal with discrepancies between different implementations of the
    Python array API standard and its evolution over time.

    The Python array API standard specification:
    https://data-apis.org/array-api/latest/

    Documentation of the NumPy implementation:
    https://numpy.org/neps/nep-0047-array-api-standard.html
    

## _ArrayAPIWrapper.take#if:self._namespace.__name__ == "numpy.array_api" {lead}
When array_api supports `take` we can use this directly
https://github.com/data-apis/array-api/issues/177

## _ArrayAPIWrapper.take#if:axis not in {0, 1} {lead}
We only support axis in (0, 1) and ndim in (1, 2) because that is all we need
in scikit-learn

## _ArrayAPIWrapper.take#if:axis == 0/if:X.ndim == 1/else {trail}
X.ndim == 2

## _ArrayAPIWrapper.take#if:axis == 0/else {trail}
axis == 1

## _NumPyApiWrapper {doc}
Array API compat wrapper for any numpy version

    NumPy < 1.22 does not expose the numpy.array_api namespace. This
    wrapper makes it possible to write code that uses the standard
    Array API while working with any version of NumPy supported by
    scikit-learn.

    See the `get_namespace()` public function for more details.
    

## _NumPyApiWrapper.astype#return {lead}
astype is not defined in the top level NumPy namespace

## _NumPyApiWrapper.asarray#if:copy is True {lead}
Support copy in NumPy namespace

## get_namespace {doc}
Get namespace of arrays.

    Introspect `arrays` arguments and return their common Array API
    compatible namespace object, if any. NumPy 1.22 and later can
    construct such containers using the `numpy.array_api` namespace
    for instance.

    See: https://numpy.org/neps/nep-0047-array-api-standard.html

    If `arrays` are regular numpy arrays, an instance of the
    `_NumPyApiWrapper` compatibility wrapper is returned instead.

    Namespace support is not enabled by default. To enabled it
    call:

      sklearn.set_config(array_api_dispatch=True)

    or:

      with sklearn.config_context(array_api_dispatch=True):
          # your code here

    Otherwise an instance of the `_NumPyApiWrapper`
    compatibility wrapper is always returned irrespective of
    the fact that arrays implement the `__array_namespace__`
    protocol or not.

    Parameters
    ----------
    *arrays : array objects
        Array objects.

    Returns
    -------
    namespace : module
        Namespace shared by array objects.

    is_array_api : bool
        True of the arrays are containers that implement the Array API spec.
    

## get_namespace#param:arrays {post}
`arrays` contains one or more arrays, or possibly Python scalars (accepting
those is a matter of taste, but doesn't seem unreasonable).
Returns a tuple: (array_namespace, is_array_api)

## get_namespace#if:not namespaces/raise:ValueError {lead}
one could special-case np.ndarray above or use np.asarray here if
older numpy versions need to be supported.

## get_namespace#if:xp is None/return {lead}
Use numpy as default

## _asarray_with_order {doc}
Helper to support the order kwarg only for NumPy-backed arrays

    Memory layout parameter `order` is not exposed in the Array API standard,
    however some input validation code in scikit-learn needs to work both
    for classes and functions that will leverage Array API only operations
    and for code that inherently relies on NumPy backed data containers with
    specific memory layout constraints (e.g. our own Cython code). The
    purpose of this helper is to make it possible to share code for data
    container validation without memory copies for both downstream use cases:
    the `order` parameter is only enforced if the input array implementation
    is NumPy based, otherwise `order` is just silently ignored.
    

## _asarray_with_order#if:xp.__name__ in {"numpy", "numpy.array_api"}/assign:array {lead}
Use NumPy API to support order

## _convert_to_numpy {doc}
Convert X into a NumPy ndarray.

    Only works on cupy.array_api and numpy.array_api and is used for testing.
    

## _estimator_with_converted_arrays {doc}
Create new estimator which converting all attributes that are arrays.

    Parameters
    ----------
    estimator : Estimator
        Estimator to convert

    converter : callable
        Callable that takes an array attribute and returns the converted array.

    Returns
    -------
    new_estimator : Estimator
        Convert estimator
    
