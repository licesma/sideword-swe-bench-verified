---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.cross_validation` module includes utilities for cross-
validation and performance evaluation.


## <module>#import:__future__~1 {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>,
        Gael Varoquaux <gael.varoquaux@normalesup.org>,
        Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## _PartitionIterator {doc}
Base class for CV iterators where train_mask = ~test_mask

    Implementations must define `_iter_test_masks` or `_iter_test_indices`.

    Parameters
    ----------
    n : int
        Total number of elements in dataset.
    

## _PartitionIterator._iter_test_masks {lead}
Since subclasses must implement either _iter_test_masks or
_iter_test_indices, neither can be abstract.

## _PartitionIterator._iter_test_masks {doc}
Generates boolean masks corresponding to test sets.

        By default, delegates to _iter_test_indices()
        

## _PartitionIterator._iter_test_indices {doc}
Generates integer indices corresponding to test sets.

## _BaseKFold {doc}
Base class to validate KFold approaches

## LabelKFold.__init__#assign:n_samples_per_label~1 {lead}
Weight labels by their number of occurrences

## LabelKFold.__init__#assign:indices {lead}
Distribute the most frequent labels first

## LabelKFold.__init__#assign:n_samples_per_fold {lead}
Total weight of each fold

## LabelKFold.__init__#assign:label_to_fold {lead}
Mapping from label index to fold index

## LabelKFold.__init__#for:label_index, weight in enumerate(n_samples_per_label) {lead}
Distribute samples by adding the largest weight to the lightest fold

## StratifiedKFold.__init__#if:self.shuffle {lead}
don't want to use the same seed in each label's shuffle

## StratifiedKFold.__init__#assign:per_label_cvs {lead}
pre-assign each sample to a test fold index using individual KFold
splitting strategies for each label so as to respect the
balance of labels

## StratifiedKFold.__init__#for:test_fold_idx, per_label_splits in enumerate(zip(*per_label_cvs))/for:label, (_, test_split) in zip(unique_labels, per_label_splits)/assign:test_split {lead}
the test split can be too big because we used
KFold(max(c, self.n_folds), self.n_folds) instead of
KFold(c, self.n_folds) to make it possible to not crash even
if the data is not 100% stratifiable for all the labels
(we use a warning instead of raising an exception)
If this is the case, let's trim it:

## LeaveOneLabelOut.labels {lead}
We make a copy of labels to avoid side-effects during iteration

## LeavePLabelOut.__init__#call:super(LeavePLabelOut, self).__init__ {lead}
We make a copy of labels to avoid side-effects during iteration

## BaseShuffleSplit {doc}
Base class for ShuffleSplit and StratifiedShuffleSplit

## BaseShuffleSplit._iter_indices {doc}
Generate (train, test) indices

## ShuffleSplit._iter_indices#for:i in range(self.n_iter)/assign:permutation {lead}
random partition

## _approximate_mode {doc}
Computes approximate mode of multivariate hypergeometric.

    This is an approximation to the mode of the multivariate
    hypergeometric given by class_counts and n_draws.
    It shouldn't be off by more than one.

    It is the mostly likely outcome of drawing n_draws many
    samples from the population given by class_counts.

    Parameters
    ----------
    class_counts : ndarray of int
        Population per class.
    n_draws : int
        Number of draws (samples to draw) from the overall population.
    rng : random state
        Used to break ties.

    Returns
    -------
    sampled_classes : ndarray of int
        Number of samples drawn from each class.
        np.sum(sampled_classes) == n_draws
    

## _approximate_mode#assign:continuous {lead}
this computes a bad approximation to the mode of the
multivariate hypergeometric given by class_counts and n_draws

## _approximate_mode#assign:floored {lead}
floored means we don't overshoot n_samples, but probably undershoot

## _approximate_mode#assign:need_to_add {lead}
we add samples according to how much "left over" probability
they had, until we arrive at n_samples

## _approximate_mode#if:need_to_add > 0/for:value in values {lead}
add according to remainder, but break ties
randomly to avoid biases

## _approximate_mode#if:need_to_add > 0/for:value in values/assign:add_now {lead}
if we need_to_add less than what's in inds
we draw randomly from them.
if we need to add more, we add them all and
go to the next value

## StratifiedShuffleSplit._iter_indices#for:n in range(self.n_iter)/assign:n_i {lead}
if there are ties in the class-counts, we want
to make sure to break them anew in each iteration

## LabelShuffleSplit {doc}
Shuffle-Labels-Out cross-validation iterator

    .. deprecated:: 0.18
        This module will be removed in 0.20.
        Use :class:`sklearn.model_selection.GroupShuffleSplit` instead.

    Provides randomized train/test indices to split data according to a
    third-party provided label. This label information can be used to encode
    arbitrary domain specific stratifications of the samples as integers.

    For instance the labels could be the year of collection of the samples
    and thus allow for cross-validation against time-based splits.

    The difference between LeavePLabelOut and LabelShuffleSplit is that
    the former generates splits using all subsets of size ``p`` unique labels,
    whereas LabelShuffleSplit generates a user-determined number of random
    test splits, each with a user-determined fraction of unique labels.

    For example, a less computationally intensive alternative to
    ``LeavePLabelOut(labels, p=10)`` would be
    ``LabelShuffleSplit(labels, test_size=10, n_iter=100)``.

    Note: The parameters ``test_size`` and ``train_size`` refer to labels, and
    not to samples, as in ShuffleSplit.

    .. versionadded:: 0.17

    Parameters
    ----------
    labels :  array, [n_samples]
        Labels of samples

    n_iter : int (default 5)
        Number of re-shuffling and splitting iterations.

    test_size : float (default 0.2), int, or None
        If float, should be between 0.0 and 1.0 and represent the
        proportion of the labels to include in the test split. If
        int, represents the absolute number of test labels. If None,
        the value is automatically set to the complement of the train size.

    train_size : float, int, or None (default is None)
        If float, should be between 0.0 and 1.0 and represent the
        proportion of the labels to include in the train split. If
        int, represents the absolute number of train labels. If None,
        the value is automatically set to the complement of the test size.

    random_state : int, RandomState instance or None, optional (default None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    

## LabelShuffleSplit._iter_indices#param:self {post}
these are the indices of classes in the partition
invert them into data indices

## _index_param_value {lead}
\#############################################################################

## _index_param_value {doc}
Private helper function for parameter value indexing.

## _index_param_value#if:not _is_arraylike(v) or _num_samples(v) != _num_samples(X)/return {lead}
pass through: skip indexing

## cross_val_predict#assign:parallel {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.

## cross_val_predict#if:sp.issparse(preds[0]) {lead}
Check for sparse predictions

## _fit_and_predict {doc}
Fit estimator and predict values for a given dataset split.

    Read more in the :ref:`User Guide <cross_validation>`.

    Parameters
    ----------
    estimator : estimator object implementing 'fit' and 'predict'
        The object to use to fit the data.

    X : array-like of shape at least 2D
        The data to fit.

    y : array-like, optional, default: None
        The target variable to try to predict in the case of
        supervised learning.

    train : array-like, shape (n_train_samples,)
        Indices of training samples.

    test : array-like, shape (n_test_samples,)
        Indices of test samples.

    verbose : integer
        The verbosity level.

    fit_params : dict or None
        Parameters that will be passed to ``estimator.fit``.

    Returns
    -------
    preds : sequence
        Result of calling 'estimator.predict'

    test : array-like
        This is the value of the test parameter
    

## _fit_and_predict#assign:fit_params~1 {lead}
Adjust length of sample weights

## _check_is_partition {doc}
Check whether locs is a reordering of the array np.arange(n)

    Parameters
    ----------
    locs : ndarray
        integer array to test
    n : int
        number of expected elements

    Returns
    -------
    is_partition : bool
        True iff sorted(locs) is range(n)
    

## cross_val_score#assign:parallel {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.

## _fit_and_score {doc}
Fit estimator and compute scores for a given dataset split.

    Parameters
    ----------
    estimator : estimator object implementing 'fit'
        The object to use to fit the data.

    X : array-like of shape at least 2D
        The data to fit.

    y : array-like, optional, default: None
        The target variable to try to predict in the case of
        supervised learning.

    scorer : callable
        A scorer callable object / function with signature
        ``scorer(estimator, X, y)``.

    train : array-like, shape (n_train_samples,)
        Indices of training samples.

    test : array-like, shape (n_test_samples,)
        Indices of test samples.

    verbose : integer
        The verbosity level.

    error_score : 'raise' (default) or numeric
        Value to assign to the score if an error occurs in estimator fitting.
        If set to 'raise', the error is raised. If a numeric value is given,
        FitFailedWarning is raised. This parameter does not affect the refit
        step, which will always raise the error.

    parameters : dict or None
        Parameters to be set on the estimator.

    fit_params : dict or None
        Parameters that will be passed to ``estimator.fit``.

    return_train_score : boolean, optional, default: False
        Compute and return score on training set.

    return_parameters : boolean, optional, default: False
        Return parameters that has been used for the estimator.

    Returns
    -------
    train_score : float, optional
        Score on training set, returned only if `return_train_score` is `True`.

    test_score : float
        Score on test set.

    n_test_samples : int
        Number of test samples.

    scoring_time : float
        Time spent for fitting and scoring in seconds.

    parameters : dict or None, optional
        The parameters that have been evaluated.
    

## _fit_and_score#assign:fit_params~1 {lead}
Adjust length of sample weights

## _safe_split {doc}
Create subset of dataset and properly handle kernels.

## _safe_split#if:hasattr(estimator, 'kernel') and callable(estimator.kernel) and not isinstance(estimator.kernel, GPKernel)/raise:ValueError {lead}
cannot compute the kernel values with custom function

## _safe_split#if:not hasattr(X, "shape")/else/if:getattr(estimator, "_pairwise", False)/if:X.shape[0] != X.shape[1] {lead}
X is a precomputed square kernel matrix

## _score {doc}
Compute the score of an estimator on a given test set.

## _score#if:hasattr(score, 'item')/try/assign:score {lead}
e.g. unwrap memmapped scalars

## _score#if:hasattr(score, 'item')/try/except:ValueError/pass {lead}
non-scalar?

## _permutation_test_score {doc}
Auxiliary function for permutation_test_score

## _shuffle {doc}
Return a shuffled copy of y eventually shuffle among same labels.

## check_cv {doc}
Input checker utility for building a CV in a user friendly way.

    .. deprecated:: 0.18
        This module will be removed in 0.20.
        Use :func:`sklearn.model_selection.check_cv` instead.

    Parameters
    ----------
    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - An object to be used as a cross-validation generator.
        - An iterable yielding train/test splits.

        For integer/None inputs, if classifier is True and ``y`` is binary or
        multiclass, :class:`StratifiedKFold` is used. In all other cases,
        :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

    X : array-like
        The data the cross-val object will be applied on.

    y : array-like
        The target variable for a supervised learning problem.

    classifier : boolean optional
        Whether the task is a classification task, in which case
        stratified KFold will be used.

    Returns
    -------
    checked_cv : a cross-validation generator instance.
        The return value is guaranteed to be a cv generator instance, whatever
        the input type.
    

## permutation_test_score {doc}
Evaluate the significance of a cross-validated score with permutations

    .. deprecated:: 0.18
        This module will be removed in 0.20.
        Use :func:`sklearn.model_selection.permutation_test_score` instead.

    Read more in the :ref:`User Guide <cross_validation>`.

    Parameters
    ----------
    estimator : estimator object implementing 'fit'
        The object to use to fit the data.

    X : array-like of shape at least 2D
        The data to fit.

    y : array-like
        The target variable to try to predict in the case of
        supervised learning.

    scoring : string, callable or None, optional, default: None
        A string (see model evaluation documentation) or
        a scorer callable object / function with signature
        ``scorer(estimator, X, y)``.

    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - An object to be used as a cross-validation generator.
        - An iterable yielding train/test splits.

        For integer/None inputs, if the estimator is a classifier and ``y`` is
        either binary or multiclass, :class:`StratifiedKFold` is used. In all
        other cases, :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

    n_permutations : integer, optional
        Number of times to permute ``y``.

    n_jobs : integer, optional
        The number of CPUs to use to do the computation. -1 means
        'all CPUs'.

    labels : array-like of shape [n_samples] (optional)
        Labels constrain the permutation among groups of samples with
        a same label.

    random_state : int, RandomState instance or None, optional (default=0)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    verbose : integer, optional
        The verbosity level.

    Returns
    -------
    score : float
        The true score without permuting targets.

    permutation_scores : array, shape (n_permutations,)
        The scores obtained for each permutations.

    pvalue : float
        The p-value, which approximates the probability that the score would
        be obtained by chance. This is calculated as:

        `(C + 1) / (n_permutations + 1)`

        Where C is the number of permutations whose score >= the true score.

        The best possible p-value is 1/(n_permutations + 1), the worst is 1.0.

    Notes
    -----
    This function implements Test 1 in:

        Ojala and Garriga. Permutation Tests for Studying Classifier
        Performance.  The Journal of Machine Learning Research (2010)
        vol. 11

    

## permutation_test_score#assign:score {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.
