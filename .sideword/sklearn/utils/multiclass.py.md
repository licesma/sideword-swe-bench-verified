---
style: numpy
---

## <module>#import:collections.abc {lead}
Author: Arnaud Joly, Joel Nothman, Hamzeh Alsalhi

License: BSD 3 clause

## <module> {doc}

Multi-class / multi-label utility function
==========================================



## unique_labels#if:not ys {post}
Check that we don't mix label format

## unique_labels#if:label_type == "multilabel-indicator" and len(set(check_array(y, ['csr', 'csc', 'coo']).shape[1] for y in ys)) > 1 {lead}
Check consistency for the indicator format

## unique_labels#assign:_unique_labels {lead}
Get the unique set of labels

## unique_labels#if:len(set(isinstance(label, str) for label in ys_labels)) > 1 {lead}
Check that we don't mix string type with number type

## is_multilabel#if:issparse(y)/return {lead}
bool, int, uint

## is_multilabel#if:issparse(y)/else/return {lead}
bool, int, uint

## check_classification_targets {doc}
Ensure that target y is of a non-regression type.

    Only the following target types (as defined in type_of_target) are allowed:
        'binary', 'multiclass', 'multiclass-multioutput',
        'multilabel-indicator', 'multilabel-sequences'

    Parameters
    ----------
    y : array-like
    

## type_of_target#try~1/except:ValueError/return {lead}
Known to fail in numpy 1.3 for array of arrays

## type_of_target#try~2 {lead}
The old sequence of sequences format

## type_of_target#if:y.ndim > 2 or (y.dtype == object and len(y) and not isinstance(y.flat[0], str)) {lead}
Invalid inputs

## type_of_target#if:y.ndim > 2 or (y.dtype == object and len(y) and not isinstance(y.flat[0], str))/return {trail}
[[[1, 2]]] or [obj_1] and not ["label_1"]

## type_of_target#if:y.ndim == 2 and y.shape[1] == 0/return {trail}
[[]]

## type_of_target#if:y.ndim == 2 and y.shape[1] > 1/assign:suffix {trail}
[[1, 2], [1, 2]]

## type_of_target#if:y.ndim == 2 and y.shape[1] > 1/else/assign:suffix {trail}
[1, 2, 3] or [[1], [2], [3]]

## type_of_target#if:y.dtype.kind == 'f' and np.any(y != y.astype(int)) {lead}
check float and contains non-integer float values

## type_of_target#if:y.dtype.kind == 'f' and np.any(y != y.astype(int))/call:_assert_all_finite {lead}
[.1, .2, 3] or [[.1, .2, 3]] or [[1., .2]] and not [1., 2., 3.]

## type_of_target#if:(len(np.unique(y)) > 2) or (y.ndim >= 2 and len(y[0]) > 1)/return {trail}
[1, 2, 3] or [[1., 2., 3]] or [[1, 2]]

## type_of_target#if:(len(np.unique(y)) > 2) or (y.ndim >= 2 and len(y[0]) > 1)/else/return {trail}
[1, 2] or [["a"], ["b"]]

## _check_partial_fit_first_call {doc}
Private helper function for factorizing common classes param logic

    Estimators that implement the ``partial_fit`` API need to be provided with
    the list of possible classes at the first call to partial_fit.

    Subsequent calls to partial_fit should check that ``classes`` is still
    consistent with a previous value of ``clf.classes_`` when provided.

    This function returns True if it detects that this was the first call to
    ``partial_fit`` on ``clf``. In that case the ``classes_`` attribute is also
    set on ``clf``.

    

## _check_partial_fit_first_call#if:getattr(clf, 'classes_', None) is None and classes is None/elif:classes is not None/if:getattr(clf, 'classes_', None) is not None/else/assign:clf.classes_ {lead}
This is the first call to partial_fit

## _check_partial_fit_first_call#return {lead}
classes is None and clf.classes_ has already previously been set:
nothing to do

## class_distribution {doc}
Compute class priors from multioutput-multiclass target data

    Parameters
    ----------
    y : array like or sparse matrix of size (n_samples, n_outputs)
        The labels for each example.

    sample_weight : array-like of shape = (n_samples,), optional
        Sample weights.

    Returns
    -------
    classes : list of size n_outputs of arrays of size (n_classes,)
        List of classes for each column.

    n_classes : list of integers of size n_outputs
        Number of classes in each column

    class_prior : list of size n_outputs of arrays of size (n_classes,)
        Class distribution of each column.

    

## class_distribution#if:issparse(y)/for:k in range(n_outputs)/if:sample_weight is not None {lead}
separate sample weights for zero and non-zero elements

## class_distribution#if:issparse(y)/for:k in range(n_outputs)/if:0 in classes_k {lead}
An explicit zero was found, combine its weight with the weight
of the implicit zeros

## class_distribution#if:issparse(y)/for:k in range(n_outputs)/if:0 not in classes_k and y_nnz[k] < y.shape[0] {lead}
If an there is an implicit zero and it is not in classes and
class_prior, make an entry for it

## _ovr_decision_function {doc}
Compute a continuous, tie-breaking OvR decision function from OvO.

    It is important to include a continuous value, not only votes,
    to make computing AUC or calibration meaningful.

    Parameters
    ----------
    predictions : array-like, shape (n_samples, n_classifiers)
        Predicted classes for each binary classifier.

    confidences : array-like, shape (n_samples, n_classifiers)
        Decision functions or predicted probabilities for positive class
        for each binary classifier.

    n_classes : int
        Number of classes. n_classifiers must be
        ``n_classes * (n_classes - 1 ) / 2``
    

## _ovr_decision_function#assign:transformed_confidences {lead}
Monotonically transform the sum_of_confidences to (-1/3, 1/3)
and add it with votes. The monotonic transformation  is
f: x -> x / (3 * (|x| + 1)), it uses 1/3 instead of 1/2
to ensure that we won't reach the limits and change vote order.
The motivation is to use confidence levels as a way to break ties in
the votes without switching any decision made based on a difference
of 1 vote.
