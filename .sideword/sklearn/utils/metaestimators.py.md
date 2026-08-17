---
style: numpy
---

## <module> {doc}
Utilities for meta-estimators

## <module>#import:typing {lead}
Author: Joel Nothman
        Andreas Mueller
License: BSD

## _BaseComposition {doc}
Handles parameter management for classifiers composed of named estimators.

## _BaseComposition._get_params#try/except:(TypeError, ValueError)/return {lead}
Ignore TypeError for cases where estimators is not a list of
(name, estimator) and ignore ValueError when the list is not
formatted correctly. This is to prevent errors when calling
`set_params`. `BaseEstimator.set_params` calls `get_params` which
can error for invalid values for `estimators`.

## _BaseComposition._set_params#if:attr in params {lead}
Ensure strict ordering of parameter setting:
1. All steps

## _BaseComposition._set_params#assign:items {lead}
2. Replace items with estimators in params

## _BaseComposition._set_params#if:isinstance(items, list) and items/with:suppress(TypeError) {lead}
Get item names used to identify valid names in params
`zip` raises a TypeError when `items` does not contains
elements of length 2

## _BaseComposition._set_params#call:super().set_params {lead}
3. Step parameters and other initialisation arguments

## _BaseComposition._replace_estimator#assign:new_estimators {lead}
assumes `name` is a valid estimator name

## _IffHasAttrDescriptor {lead}
TODO(1.3) remove

## _IffHasAttrDescriptor {doc}
Implements a conditional property using the descriptor protocol.

    Using this class to create a decorator will raise an ``AttributeError``
    if none of the delegates (specified in ``delegate_names``) is an attribute
    of the base object or the first found delegate does not have an attribute
    ``attribute_name``.

    This allows ducktyping of the decorated method based on
    ``delegate.attribute_name``. Here ``delegate`` is the first item in
    ``delegate_names`` for which ``hasattr(object, delegate) is True``.

    See https://docs.python.org/3/howto/descriptor.html for an explanation of
    descriptors.
    

## _IffHasAttrDescriptor._check#call:getattr {lead}
raise original AttributeError

## if_delegate_has_method {lead}
TODO(1.3) remove

## if_delegate_has_method {doc}
Create a decorator for methods that are delegated to a sub-estimator.

    .. deprecated:: 1.3
        `if_delegate_has_method` is deprecated in version 1.1 and will be removed in
        version 1.3. Use `available_if` instead.

    This enables ducktyping by hasattr returning True according to the
    sub-estimator.

    Parameters
    ----------
    delegate : str, list of str or tuple of str
        Name of the sub-estimator that can be accessed as an attribute of the
        base object. If a list or a tuple of names are provided, the first
        sub-estimator that is an attribute of the base object will be used.

    Returns
    -------
    callable
        Callable makes the decorated method available if the delegate
        has a method with the same name as the decorated method.
    

## _safe_split {doc}
Create subset of dataset and properly handle kernels.

    Slice X, y according to indices for cross-validation, but take care of
    precomputed kernel-matrices or pairwise affinities / distances.

    If ``estimator._pairwise is True``, X needs to be square and
    we slice rows and columns. If ``train_indices`` is not None,
    we slice rows using ``indices`` (assumed the test set) and columns
    using ``train_indices``, indicating the training set.

    Labels y will always be indexed only along the first axis.

    Parameters
    ----------
    estimator : object
        Estimator to determine whether we should slice only rows or rows and
        columns.

    X : array-like, sparse matrix or iterable
        Data to be indexed. If ``estimator._pairwise is True``,
        this needs to be a square array-like or sparse matrix.

    y : array-like, sparse matrix or iterable
        Targets to be indexed.

    indices : array of int
        Rows to select from X and y.
        If ``estimator._pairwise is True`` and ``train_indices is None``
        then ``indices`` will also be used to slice columns.

    train_indices : array of int or None, default=None
        If ``estimator._pairwise is True`` and ``train_indices is not None``,
        then ``train_indices`` will be use to slice the columns of X.

    Returns
    -------
    X_subset : array-like, sparse matrix or list
        Indexed data.

    y_subset : array-like, sparse matrix or list
        Indexed targets.

    

## _safe_split#if:_safe_tags(estimator, key="pairwise")/if:X.shape[0] != X.shape[1] {lead}
X is a precomputed square kernel matrix
