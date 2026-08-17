---
style: numpy
---

## <module> {doc}
Utilities for meta-estimators

## <module> {lead}
Author: Joel Nothman
        Andreas Mueller
License: BSD

## _BaseComposition {doc}
Handles parameter management for classifiers composed of named estimators.
    

## _BaseComposition._set_params#if:attr in params {lead}
Ensure strict ordering of parameter setting:
1. All steps

## _BaseComposition._set_params#assign:names, _ {lead}
2. Step replacement

## _BaseComposition._set_params#call:super(_BaseComposition, self).set_params {lead}
3. Step parameters and other initialisation arguments

## _BaseComposition._replace_estimator#assign:new_estimators {lead}
assumes `name` is a valid estimator name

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
    

## _IffHasAttrDescriptor.__init__#call:update_wrapper {lead}
update the docstring of the descriptor

## _IffHasAttrDescriptor.__get__#if:obj is not None {lead}
raise an AttributeError if the attribute is not present on the object

## _IffHasAttrDescriptor.__get__#if:obj is not None/for:delegate_name in self.delegate_names {lead}
delegate only on instances, not the classes.
this is to allow access to the docstrings.

## _IffHasAttrDescriptor.__get__#assign:out {lead}
lambda, but not partial, allows help() to work with update_wrapper

## _IffHasAttrDescriptor.__get__#call:update_wrapper {lead}
update the docstring of the returned function

## if_delegate_has_method {doc}
Create a decorator for methods that are delegated to a sub-estimator

    This enables ducktyping by hasattr returning True according to the
    sub-estimator.

    Parameters
    ----------
    delegate : string, list of strings or tuple of strings
        Name of the sub-estimator that can be accessed as an attribute of the
        base object. If a list or a tuple of names are provided, the first
        sub-estimator that is an attribute of the base object will be used.

    

## _safe_split {doc}
Create subset of dataset and properly handle kernels.

    Slice X, y according to indices for cross-validation, but take care of
    precomputed kernel-matrices or pairwise affinities / distances.

    If ``estimator._pairwise is True``, X needs to be square and
    we slice rows and columns. If ``train_indices`` is not None,
    we slice rows using ``indices`` (assumed the test set) and columns
    using ``train_indices``, indicating the training set.

    Labels y will always be sliced only along the last axis.

    Parameters
    ----------
    estimator : object
        Estimator to determine whether we should slice only rows or rows and
        columns.

    X : array-like, sparse matrix or iterable
        Data to be sliced. If ``estimator._pairwise is True``,
        this needs to be a square array-like or sparse matrix.

    y : array-like, sparse matrix or iterable
        Targets to be sliced.

    indices : array of int
        Rows to select from X and y.
        If ``estimator._pairwise is True`` and ``train_indices is None``
        then ``indices`` will also be used to slice columns.

    train_indices : array of int or None, default=None
        If ``estimator._pairwise is True`` and ``train_indices is not None``,
        then ``train_indices`` will be use to slice the columns of X.

    Returns
    -------
    X_sliced : array-like, sparse matrix or list
        Sliced data.

    y_sliced : array-like, sparse matrix or list
        Sliced targets.

    

## _safe_split#if:getattr(estimator, "_pairwise", False)/if:X.shape[0] != X.shape[1] {lead}
X is a precomputed square kernel matrix
