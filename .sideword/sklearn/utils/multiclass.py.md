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

## unique_labels#if:label_type == "multilabel-indicator" and len( set( check_array(y, accept_sparse=["csr", "csc", "coo"]).shape[1] for y in ys ) ) > 1 {lead}
Check consistency for the indicator format

## unique_labels#assign:_unique_labels {lead}
Get the unique set of labels

## unique_labels#if:is_array_api/assign:unique_ys {lead}
array_api does not allow for mixed dtypes

## unique_labels#if:len(set(isinstance(label, str) for label in ys_labels)) > 1 {lead}
Check that we don't mix string type with number type

## is_multilabel#if:hasattr(y, "__array__") or isinstance(y, Sequence) or is_array_api/with:warnings.catch_warnings() {lead}
DeprecationWarning will be replaced by ValueError, see NEP 34
https://numpy.org/neps/nep-0034-infer-dtype-is-object.html

## is_multilabel#if:hasattr(y, "__array__") or isinstance(y, Sequence) or is_array_api/with:warnings.catch_warnings()/try/except:(np.VisibleDeprecationWarning, ValueError)/assign:y {lead}
dtype=object should be provided explicitly for ragged arrays,
see NEP 34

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
        Target values.
    

## type_of_target#with:warnings.catch_warnings() {lead}
DeprecationWarning will be replaced by ValueError, see NEP 34
https://numpy.org/neps/nep-0034-infer-dtype-is-object.html
We therefore catch both deprecation (NumPy < 1.24) warning and
value error (NumPy >= 1.24).

## type_of_target#with:warnings.catch_warnings()/if:not issparse(y)/try/except:(np.VisibleDeprecationWarning, ValueError)/assign:y {lead}
dtype=object should be provided explicitly for ragged arrays,
see NEP 34

## type_of_target#try {lead}
The old sequence of sequences format

## type_of_target#if:y.ndim not in (1, 2) {lead}
Invalid inputs

## type_of_target#if:y.ndim not in (1, 2)/return {lead}
Number of dimension greater than 2: [[[1, 2]]]

## type_of_target#if:not min(y.shape)/if:y.ndim == 1 {lead}
Empty ndarray: []/[[]]

## type_of_target#if:not min(y.shape)/if:y.ndim == 1/return {lead}
1-D empty array: []

## type_of_target#if:not min(y.shape)/if:y.ndim == 1/return {trail}
[]

## type_of_target#if:not min(y.shape)/return {lead}
2-D empty array: [[]]

## type_of_target#if:not issparse(y) and y.dtype == object and not isinstance(y.flat[0], str)/return {lead}
[obj_1] and not ["label_1"]

## type_of_target#if:y.ndim == 2 and y.shape[1] > 1 {lead}
Check if multioutput

## type_of_target#if:y.ndim == 2 and y.shape[1] > 1/assign:suffix {trail}
[[1, 2], [1, 2]]

## type_of_target#if:y.ndim == 2 and y.shape[1] > 1/else/assign:suffix {trail}
[1, 2, 3] or [[1], [2], [3]]

## type_of_target#if:y.dtype.kind == "f" {lead}
Check float and contains non-integer float values

## type_of_target#if:y.dtype.kind == "f"/assign:data {lead}
[.1, .2, 3] or [[.1, .2, 3]] or [[1., .2]] and not [1., 2., 3.]

## type_of_target#assign:first_row {lead}
Check multiclass

## type_of_target#if:xp.unique_values(y).shape[0] > 2 or (y.ndim == 2 and len(first_row) > 1)/return {lead}
[1, 2, 3] or [[1., 2., 3]] or [[1, 2]]

## type_of_target#if:xp.unique_values(y).shape[0] > 2 or (y.ndim == 2 and len(first_row) > 1)/else/return {trail}
[1, 2] or [["a"], ["b"]]

## _check_partial_fit_first_call {doc}
Private helper function for factorizing common classes param logic.

    Estimators that implement the ``partial_fit`` API need to be provided with
    the list of possible classes at the first call to partial_fit.

    Subsequent calls to partial_fit should check that ``classes`` is still
    consistent with a previous value of ``clf.classes_`` when provided.

    This function returns True if it detects that this was the first call to
    ``partial_fit`` on ``clf``. In that case the ``classes_`` attribute is also
    set on ``clf``.

    

## _check_partial_fit_first_call#if:getattr(clf, "classes_", None) is None and classes is None/elif:classes is not None/if:getattr(clf, "classes_", None) is not None/else/assign:clf.classes_ {lead}
This is the first call to partial_fit

## _check_partial_fit_first_call#return {lead}
classes is None and clf.classes_ has already previously been set:
nothing to do

## class_distribution {doc}
Compute class priors from multioutput-multiclass target data.

    Parameters
    ----------
    y : {array-like, sparse matrix} of size (n_samples, n_outputs)
        The labels for each example.

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights.

    Returns
    -------
    classes : list of size n_outputs of ndarray of size (n_classes,)
        List of classes for each column.

    n_classes : list of int of size n_outputs
        Number of classes in each column.

    class_prior : list of size n_outputs of ndarray of size (n_classes,)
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
    predictions : array-like of shape (n_samples, n_classifiers)
        Predicted classes for each binary classifier.

    confidences : array-like of shape (n_samples, n_classifiers)
        Decision functions or predicted probabilities for positive class
        for each binary classifier.

    n_classes : int
        Number of classes. n_classifiers must be
        ``n_classes * (n_classes - 1 ) / 2``.
    

## _ovr_decision_function#assign:transformed_confidences {lead}
Monotonically transform the sum_of_confidences to (-1/3, 1/3)
and add it with votes. The monotonic transformation  is
f: x -> x / (3 * (|x| + 1)), it uses 1/3 instead of 1/2
to ensure that we won't reach the limits and change vote order.
The motivation is to use confidence levels as a way to break ties in
the votes without switching any decision made based on a difference
of 1 vote.
