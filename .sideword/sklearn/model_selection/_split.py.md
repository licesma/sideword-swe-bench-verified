---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.model_selection._split` module includes classes and
functions to split the data based on a preset strategy.


## <module>#import:collections.abc {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>,
        Gael Varoquaux <gael.varoquaux@normalesup.org>,
        Olivier Grisel <olivier.grisel@ensta.org>
        Raghav RV <rvraghav93@gmail.com>
License: BSD 3 clause

## BaseCrossValidator {doc}
Base class for all cross-validators

    Implementations must define `_iter_test_masks` or `_iter_test_indices`.
    

## BaseCrossValidator.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, of length n_samples
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## BaseCrossValidator._iter_test_masks {lead}
Since subclasses must implement either _iter_test_masks or
_iter_test_indices, neither can be abstract.

## BaseCrossValidator._iter_test_masks {doc}
Generates boolean masks corresponding to test sets.

        By default, delegates to _iter_test_indices(X, y, groups)
        

## BaseCrossValidator._iter_test_indices {doc}
Generates integer indices corresponding to test sets.

## BaseCrossValidator.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

## LeaveOneOut.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## LeavePOut.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.
        

## _BaseKFold {doc}
Base class for KFold, GroupKFold, and StratifiedKFold

## _BaseKFold.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, shape (n_samples,)
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## _BaseKFold.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## GroupKFold._iter_test_indices#assign:n_samples_per_group~1 {lead}
Weight groups by their number of occurrences

## GroupKFold._iter_test_indices#assign:indices~1 {lead}
Distribute the most frequent groups first

## GroupKFold._iter_test_indices#assign:n_samples_per_fold {lead}
Total weight of each fold

## GroupKFold._iter_test_indices#assign:group_to_fold {lead}
Mapping from group index to fold index

## GroupKFold._iter_test_indices#for:group_index, weight in enumerate(n_samples_per_group) {lead}
Distribute samples by adding the largest weight to the lightest fold

## GroupKFold.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, shape (n_samples,), optional
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## StratifiedKFold._make_test_folds#assign:per_cls_cvs {lead}
pre-assign each sample to a test fold index using individual KFold
splitting strategies for each class so as to respect the balance of
classes
NOTE: Passing the data corresponding to ith class say X[y==class_i]
will break when the data is not 100% stratifiable for all classes.
So we pass np.zeroes(max(c, n_splits)) as data to the KFold

## StratifiedKFold._make_test_folds#for:test_fold_indices, per_cls_splits in enumerate(zip(*per_cls_cvs))/for:cls, (_, test_split) in zip(unique_y, per_cls_splits)/assign:test_split {lead}
the test split can be too big because we used
KFold(...).split(X[:max(c, n_splits)]) when data is not 100%
stratifiable for all the classes
(we use a warning instead of raising an exception)
If this is the case, let's trim it:

## StratifiedKFold.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

            Note that providing ``y`` is sufficient to generate the splits and
            hence ``np.zeros(n_samples)`` may be used as a placeholder for
            ``X`` instead of actual training data.

        y : array-like, shape (n_samples,)
            The target variable for supervised learning problems.
            Stratification is done based on the y labels.

        groups : object
            Always ignored, exists for compatibility.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.

        Notes
        -----
        Randomized CV splitters may return different results for each call of
        split. You can make the results identical by setting ``random_state``
        to an integer.
        

## TimeSeriesSplit.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, shape (n_samples,)
            Always ignored, exists for compatibility.

        groups : array-like, with shape (n_samples,)
            Always ignored, exists for compatibility.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## LeaveOneGroupOut._iter_test_masks#assign:groups {lead}
We make a copy of groups to avoid side-effects during iteration

## LeaveOneGroupOut.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set. This 'groups' parameter must always be specified to
            calculate the number of splits, though the other parameters can be
            omitted.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## LeaveOneGroupOut.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, of length n_samples, optional
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## LeavePGroupsOut.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set. This 'groups' parameter must always be specified to
            calculate the number of splits, though the other parameters can be
            omitted.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## LeavePGroupsOut.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, of length n_samples, optional
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## _RepeatedSplits {doc}
Repeated splits for an arbitrary randomized CV splitter.

    Repeats splits for cross-validators n times with different randomization
    in each repetition.

    Parameters
    ----------
    cv : callable
        Cross-validator class.

    n_repeats : int, default=10
        Number of times cross-validator needs to be repeated.

    random_state : int, RandomState instance or None, optional, default=None
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    **cvargs : additional params
        Constructor parameters for cv. Must not contain random_state
        and shuffle.
    

## _RepeatedSplits.split {doc}
Generates indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, of length n_samples
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## _RepeatedSplits.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.
            ``np.zeros(n_samples)`` may be used as a placeholder.

        y : object
            Always ignored, exists for compatibility.
            ``np.zeros(n_samples)`` may be used as a placeholder.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## BaseShuffleSplit {doc}
Base class for ShuffleSplit and StratifiedShuffleSplit

## BaseShuffleSplit.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, shape (n_samples,)
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.

        Notes
        -----
        Randomized CV splitters may return different results for each call of
        split. You can make the results identical by setting ``random_state``
        to an integer.
        

## BaseShuffleSplit._iter_indices {doc}
Generate (train, test) indices

## BaseShuffleSplit.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## ShuffleSplit._iter_indices#for:i in range(self.n_splits)/assign:permutation {lead}
random partition

## GroupShuffleSplit {doc}
Shuffle-Group(s)-Out cross-validation iterator

    Provides randomized train/test indices to split data according to a
    third-party provided group. This group information can be used to encode
    arbitrary domain specific stratifications of the samples as integers.

    For instance the groups could be the year of collection of the samples
    and thus allow for cross-validation against time-based splits.

    The difference between LeavePGroupsOut and GroupShuffleSplit is that
    the former generates splits using all subsets of size ``p`` unique groups,
    whereas GroupShuffleSplit generates a user-determined number of random
    test splits, each with a user-determined fraction of unique groups.

    For example, a less computationally intensive alternative to
    ``LeavePGroupsOut(p=10)`` would be
    ``GroupShuffleSplit(test_size=10, n_splits=100)``.

    Note: The parameters ``test_size`` and ``train_size`` refer to groups, and
    not to samples, as in ShuffleSplit.


    Parameters
    ----------
    n_splits : int (default 5)
        Number of re-shuffling & splitting iterations.

    test_size : float, int, None, optional
        If float, should be between 0.0 and 1.0 and represent the proportion
        of the dataset to include in the test split. If int, represents the
        absolute number of test samples. If None, the value is set to the
        complement of the train size. By default, the value is set to 0.2.
        The default will change in version 0.21. It will remain 0.2 only
        if ``train_size`` is unspecified, otherwise it will complement
        the specified ``train_size``.

    train_size : float, int, or None, default is None
        If float, should be between 0.0 and 1.0 and represent the
        proportion of the groups to include in the train split. If
        int, represents the absolute number of train groups. If None,
        the value is automatically set to the complement of the test size.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    

## GroupShuffleSplit._iter_indices#assign:classes, group_indices/arg:groups {post}
these are the indices of classes in the partition
invert them into data indices

## GroupShuffleSplit.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

        y : array-like, shape (n_samples,), optional
            The target variable for supervised learning problems.

        groups : array-like, with shape (n_samples,)
            Group labels for the samples used while splitting the dataset into
            train/test set.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.

        Notes
        -----
        Randomized CV splitters may return different results for each call of
        split. You can make the results identical by setting ``random_state``
        to an integer.
        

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

## StratifiedShuffleSplit._iter_indices#if:y.ndim == 2/assign:y {lead}
for multi-label y, map each distinct row to a string repr
using join because str(row) uses an ellipsis if len(row) > 1000

## StratifiedShuffleSplit._iter_indices#assign:class_indices {lead}
Find the sorted list of instances for each class:
(np.unique above performs a sort, so code is O(n logn) already)

## StratifiedShuffleSplit._iter_indices#for:_ in range(self.n_splits)/assign:n_i {lead}
if there are ties in the class-counts, we want
to make sure to break them anew in each iteration

## StratifiedShuffleSplit.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Training data, where n_samples is the number of samples
            and n_features is the number of features.

            Note that providing ``y`` is sufficient to generate the splits and
            hence ``np.zeros(n_samples)`` may be used as a placeholder for
            ``X`` instead of actual training data.

        y : array-like, shape (n_samples,)
            The target variable for supervised learning problems.
            Stratification is done based on the y labels.

        groups : object
            Always ignored, exists for compatibility.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.

        Notes
        -----
        Randomized CV splitters may return different results for each call of
        split. You can make the results identical by setting ``random_state``
        to an integer.
        

## _validate_shuffle_split_init {doc}
Validation helper to check the test_size and train_size at init

    NOTE This does not take into account the number of samples which is known
    only at split
    

## _validate_shuffle_split_init#if:test_size is not None/if:np.asarray(test_size).dtype.kind == 'f'/elif:np.asarray(test_size).dtype.kind != 'i'/raise:ValueError {lead}
int values are checked during split based on the input

## _validate_shuffle_split_init#if:train_size is not None/if:np.asarray(train_size).dtype.kind == 'f'/elif:np.asarray(train_size).dtype.kind != 'i'/raise:ValueError {lead}
int values are checked during split based on the input

## _validate_shuffle_split {doc}

    Validation helper to check if the test/test sizes are meaningful wrt to the
    size of the data (n_samples)
    

## PredefinedSplit.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## PredefinedSplit._iter_test_masks {doc}
Generates boolean masks corresponding to test sets.

## PredefinedSplit.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## _CVIterableWrapper {doc}
Wrapper class for old style cv objects and iterables.

## _CVIterableWrapper.get_n_splits {doc}
Returns the number of splitting iterations in the cross-validator

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Returns
        -------
        n_splits : int
            Returns the number of splitting iterations in the cross-validator.
        

## _CVIterableWrapper.split {doc}
Generate indices to split data into training and test set.

        Parameters
        ----------
        X : object
            Always ignored, exists for compatibility.

        y : object
            Always ignored, exists for compatibility.

        groups : object
            Always ignored, exists for compatibility.

        Yields
        ------
        train : ndarray
            The training set indices for that split.

        test : ndarray
            The testing set indices for that split.
        

## check_cv {doc}
Input checker utility for building a cross-validator

    Parameters
    ----------
    cv : int, cross-validation generator or an iterable, optional
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 3-fold cross-validation,
        - integer, to specify the number of folds.
        - :term:`CV splitter`,
        - An iterable yielding (train, test) splits as arrays of indices.

        For integer/None inputs, if classifier is True and ``y`` is either
        binary or multiclass, :class:`StratifiedKFold` is used. In all other
        cases, :class:`KFold` is used.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

        .. versionchanged:: 0.20
            ``cv`` default value will change from 3-fold to 5-fold in v0.22.

    y : array-like, optional
        The target variable for supervised learning problems.

    classifier : boolean, optional, default False
        Whether the task is a classification task, in which case
        stratified KFold will be used.

    Returns
    -------
    checked_cv : a cross-validator instance.
        The return value is a cross-validator which generates the train/test
        splits via the ``split`` method.
    

## check_cv#return {trail}
New style cv objects are passed without any modification

## _build_repr#assign:cls {lead}
XXX This is copied from BaseEstimator's get_params

## _build_repr#assign:init_signature {lead}
Ignore varargs, kw and default values and pop self

## _build_repr#if:init is object.__init__ {lead}
Consider the constructor parameters excluding 'self'

## _build_repr#for:key in args/call:warnings.simplefilter {lead}
We need deprecation warnings to always be on in order to
catch deprecated param values.
This is set in utils/__init__.py but it gets overwritten
when running under python3 somehow.

## _build_repr#for:key in args/try/if:len(w) and w[0].category == DeprecationWarning/continue {lead}
if the parameter is deprecated, don't show it
