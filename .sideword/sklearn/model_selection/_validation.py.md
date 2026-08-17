---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.model_selection._validation` module includes classes and
functions to validate the model.


## <module> {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Gael Varoquaux <gael.varoquaux@normalesup.org>
        Olivier Grisel <olivier.grisel@ensta.org>
        Raghav RV <rvraghav93@gmail.com>
        Michal Karbownik <michakarbownik@gmail.com>
License: BSD 3 clause

## cross_validate#assign:parallel {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.

## cross_validate#if:callable(scoring)~2 {lead}
For callabe scoring, the return type is only know after calling. If the
return type is a dictionary, the error scores can now be inserted with
the correct key.

## _insert_error_scores {doc}
Insert error in `results` by replacing them inplace with `error_score`.

    This only applies to multimetric scores because `_fit_and_score` will
    handle the single metric case.
    

## _normalize_score_results {doc}
Creates a scoring dictionary based on the type of `scores`

## _normalize_score_results#if:isinstance(scores[0], dict)/return {lead}
multimetric scoring

## _normalize_score_results#return {lead}
scaler

## cross_val_score#assign:scorer {lead}
To ensure multimetric format is not supported

## _fit_and_score {doc}
Fit estimator and compute scores for a given dataset split.

    Parameters
    ----------
    estimator : estimator object implementing 'fit'
        The object to use to fit the data.

    X : array-like of shape (n_samples, n_features)
        The data to fit.

    y : array-like of shape (n_samples,) or (n_samples, n_outputs) or None
        The target variable to try to predict in the case of
        supervised learning.

    scorer : A single callable or dict mapping scorer name to the callable
        If it is a single callable, the return value for ``train_scores`` and
        ``test_scores`` is a single float.

        For a dict, it should be one mapping the scorer name to the scorer
        callable object / function.

        The callable object / fn should have signature
        ``scorer(estimator, X, y)``.

    train : array-like of shape (n_train_samples,)
        Indices of training samples.

    test : array-like of shape (n_test_samples,)
        Indices of test samples.

    verbose : int
        The verbosity level.

    error_score : 'raise' or numeric, default=np.nan
        Value to assign to the score if an error occurs in estimator fitting.
        If set to 'raise', the error is raised.
        If a numeric value is given, FitFailedWarning is raised.

    parameters : dict or None
        Parameters to be set on the estimator.

    fit_params : dict or None
        Parameters that will be passed to ``estimator.fit``.

    return_train_score : bool, default=False
        Compute and return score on training set.

    return_parameters : bool, default=False
        Return parameters that has been used for the estimator.

    split_progress : {list, tuple} of int, default=None
        A list or tuple of format (<current_split_id>, <total_num_of_splits>).

    candidate_progress : {list, tuple} of int, default=None
        A list or tuple of format
        (<current_candidate_id>, <total_number_of_candidates>).

    return_n_test_samples : bool, default=False
        Whether to return the ``n_test_samples``.

    return_times : bool, default=False
        Whether to return the fit/score times.

    return_estimator : bool, default=False
        Whether to return the fitted estimator.

    Returns
    -------
    result : dict with the following attributes
        train_scores : dict of scorer name -> float
            Score on training set (for all the scorers),
            returned only if `return_train_score` is `True`.
        test_scores : dict of scorer name -> float
            Score on testing set (for all the scorers).
        n_test_samples : int
            Number of test samples.
        fit_time : float
            Time spent for fitting in seconds.
        score_time : float
            Time spent for scoring in seconds.
        parameters : dict or None
            The parameters that have been evaluated.
        estimator : estimator object
            The fitted estimator.
        fit_error : str or None
            Traceback str if the fit failed, None if the fit succeeded.
    

## _fit_and_score#if:verbose > 1~1/if:parameters is None/else/assign:sorted_keys/arg:parameters {trail}
Ensure deterministic o/p

## _fit_and_score#assign:fit_params~1 {lead}
Adjust length of sample weights

## _fit_and_score#if:parameters is not None/assign:cloned_parameters {lead}
clone after setting parameters in case any parameters
are estimators (like pipeline steps)
because pipeline doesn't clone steps in fit

## _fit_and_score#try/except:Exception/assign:fit_time {lead}
Note fit time as time until error

## _fit_and_score#if:verbose > 1~2/assign:end_msg~2 {lead}
Right align the result_msg

## _score {doc}
Compute the score(s) of an estimator on a given test set.

    Will return a dict of floats if `scorer` is a dict, otherwise a single
    float is returned.
    

## _score#if:isinstance(scorer, dict)/assign:scorer {lead}
will cache method calls if needed. scorer() returns a dict

## _score#try/except:Exception/if:isinstance(scorer, _MultimetricScorer)/raise {lead}
If `_MultimetricScorer` raises exception, the `error_score`
parameter is equal to "raise".

## _score#if:isinstance(scorer, _MultimetricScorer) {lead}
Check non-raised error messages in `_MultimetricScorer`

## _score#if:isinstance(scorer, _MultimetricScorer)/if:exception_messages/for:name, str_e in exception_messages {lead}
error_score != "raise"

## _score#if:isinstance(scores, dict)/for:name, score in scores.items()/if:hasattr(score, "item")/with:suppress(ValueError)/assign:score {lead}
e.g. unwrap memmapped scalars

## _score#if:isinstance(scores, dict)/else {trail}
scalar

## _score#if:isinstance(scores, dict)/else/if:hasattr(scores, "item")/with:suppress(ValueError)/assign:scores {lead}
e.g. unwrap memmapped scalars

## cross_val_predict#assign:encode {lead}
If classification methods produce multiple columns of output,
we need to manually encode classes to ensure consistent column ordering.

## cross_val_predict#assign:parallel {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.

## cross_val_predict#if:sp.issparse(predictions[0])/elif:encode and isinstance(predictions[0], list)/assign:n_labels {lead}
`predictions` is a list of method outputs from each fold.
If each of those is also a list, then treat this as a
multioutput-multiclass task. We need to separately concatenate
the method outputs for each label into an `n_labels` long list.

## _fit_and_predict {doc}
Fit estimator and predict values for a given dataset split.

    Read more in the :ref:`User Guide <cross_validation>`.

    Parameters
    ----------
    estimator : estimator object implementing 'fit' and 'predict'
        The object to use to fit the data.

    X : array-like of shape (n_samples, n_features)
        The data to fit.

        .. versionchanged:: 0.20
            X is only required to be an object with finite length or shape now

    y : array-like of shape (n_samples,) or (n_samples, n_outputs) or None
        The target variable to try to predict in the case of
        supervised learning.

    train : array-like of shape (n_train_samples,)
        Indices of training samples.

    test : array-like of shape (n_test_samples,)
        Indices of test samples.

    verbose : int
        The verbosity level.

    fit_params : dict or None
        Parameters that will be passed to ``estimator.fit``.

    method : str
        Invokes the passed method name of the passed estimator.

    Returns
    -------
    predictions : sequence
        Result of calling 'estimator.method'
    

## _fit_and_predict#assign:fit_params~1 {lead}
Adjust length of sample weights

## _fit_and_predict#if:encode/if:isinstance(predictions, list)/else/assign:n_classes {lead}
A 2D y array should be a binary label indicator matrix

## _enforce_prediction_order {doc}
Ensure that prediction arrays have correct column order

    When doing cross-validation, if one or more classes are
    not present in the subset of data used for training,
    then the output prediction array might not have the same
    columns as other folds. Use the list of class names
    (assumed to be ints) to enforce the correct column order.

    Note that `classes` is the list of classes in this fold
    (a subset of the classes in the full training set)
    and `n_classes` is the number of classes in the full training set.
    

## _enforce_prediction_order#if:n_classes != len(classes)/if:method == "decision_function"/if:predictions.ndim == 2 and predictions.shape[1] != len(classes)/raise:ValueError {lead}
This handles the case when the shape of predictions
does not match the number of classes used to train
it with. This case is found when sklearn.svm.SVC is
set to `decision_function_shape='ovo'`.

## _enforce_prediction_order#if:n_classes != len(classes)/if:method == "decision_function"/if:len(classes) <= 2/raise:ValueError {lead}
In this special case, `predictions` contains a 1D array.

## _check_is_permutation {doc}
Check whether indices is a reordering of the array np.arange(n_samples)

    Parameters
    ----------
    indices : ndarray
        int array to test
    n_samples : int
        number of expected elements

    Returns
    -------
    is_partition : bool
        True iff sorted(indices) is np.arange(n)
    

## permutation_test_score {doc}
Evaluate the significance of a cross-validated score with permutations.

    Permutes targets to generate 'randomized data' and compute the empirical
    p-value against the null hypothesis that features and targets are
    independent.

    The p-value represents the fraction of randomized data sets where the
    estimator performed as well or better than in the original data. A small
    p-value suggests that there is a real dependency between features and
    targets which has been used by the estimator to give good predictions.
    A large p-value may be due to lack of real dependency between features
    and targets or the estimator was not able to use the dependency to
    give good predictions.

    Read more in the :ref:`User Guide <permutation_test_score>`.

    Parameters
    ----------
    estimator : estimator object implementing 'fit'
        The object to use to fit the data.

    X : array-like of shape at least 2D
        The data to fit.

    y : array-like of shape (n_samples,) or (n_samples, n_outputs) or None
        The target variable to try to predict in the case of
        supervised learning.

    groups : array-like of shape (n_samples,), default=None
        Labels to constrain permutation within groups, i.e. ``y`` values
        are permuted among samples with the same group identifier.
        When not specified, ``y`` values are permuted among all samples.

        When a grouped cross-validator is used, the group labels are
        also passed on to the ``split`` method of the cross-validator. The
        cross-validator uses them for grouping the samples  while splitting
        the dataset into train/test set.

    cv : int, cross-validation generator or an iterable, default=None
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - `None`, to use the default 5-fold cross validation,
        - int, to specify the number of folds in a `(Stratified)KFold`,
        - :term:`CV splitter`,
        - An iterable yielding (train, test) splits as arrays of indices.

        For `int`/`None` inputs, if the estimator is a classifier and `y` is
        either binary or multiclass, :class:`StratifiedKFold` is used. In all
        other cases, :class:`KFold` is used. These splitters are instantiated
        with `shuffle=False` so the splits will be the same across calls.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

        .. versionchanged:: 0.22
            `cv` default value if `None` changed from 3-fold to 5-fold.

    n_permutations : int, default=100
        Number of times to permute ``y``.

    n_jobs : int, default=None
        Number of jobs to run in parallel. Training the estimator and computing
        the cross-validated score are parallelized over the permutations.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    random_state : int, RandomState instance or None, default=0
        Pass an int for reproducible output for permutation of
        ``y`` values among samples. See :term:`Glossary <random_state>`.

    verbose : int, default=0
        The verbosity level.

    scoring : str or callable, default=None
        A single str (see :ref:`scoring_parameter`) or a callable
        (see :ref:`scoring`) to evaluate the predictions on the test set.

        If `None` the estimator's score method is used.

    fit_params : dict, default=None
        Parameters to pass to the fit method of the estimator.

        .. versionadded:: 0.24

    Returns
    -------
    score : float
        The true score without permuting targets.

    permutation_scores : array of shape (n_permutations,)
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

        Ojala and Garriga. `Permutation Tests for Studying Classifier
        Performance
        <http://www.jmlr.org/papers/volume11/ojala10a/ojala10a.pdf>`_. The
        Journal of Machine Learning Research (2010) vol. 11
    

## permutation_test_score#assign:score {lead}
We clone the estimator to make sure that all the folds are
independent, and that it is pickle-able.

## _permutation_test_score {doc}
Auxiliary function for permutation_test_score

## _permutation_test_score#assign:fit_params {lead}
Adjust length of sample weights

## _shuffle {doc}
Return a shuffled copy of y eventually shuffle among same groups.

## learning_curve#assign:cv_iter {lead}
Store it as list as we will be iterating over the list multiple times

## learning_curve#assign:train_sizes_abs {lead}
Because the lengths of folds can be significantly different, it is
not guaranteed that we use all of the available training data when we
use the first 'n_max_training_samples' samples.

## _translate_train_sizes {doc}
Determine absolute sizes of training subsets and validate 'train_sizes'.

    Examples:
        _translate_train_sizes([0.5, 1.0], 10) -> [5, 10]
        _translate_train_sizes([5, 10], 10) -> [5, 10]

    Parameters
    ----------
    train_sizes : array-like of shape (n_ticks,)
        Numbers of training examples that will be used to generate the
        learning curve. If the dtype is float, it is regarded as a
        fraction of 'n_max_training_samples', i.e. it has to be within (0, 1].

    n_max_training_samples : int
        Maximum number of training samples (upper bound of 'train_sizes').

    Returns
    -------
    train_sizes_abs : array of shape (n_unique_ticks,)
        Numbers of training examples that will be used to generate the
        learning curve. Note that the number of ticks might be less
        than n_ticks because duplicate entries will be removed.
    

## _incremental_fit_estimator {doc}
Train estimator on training subsets incrementally and compute scores.

## validation_curve {doc}
Validation curve.

    Determine training and test scores for varying parameter values.

    Compute scores for an estimator with different values of a specified
    parameter. This is similar to grid search with one parameter. However, this
    will also compute training scores and is merely a utility for plotting the
    results.

    Read more in the :ref:`User Guide <validation_curve>`.

    Parameters
    ----------
    estimator : object type that implements the "fit" and "predict" methods
        An object of that type which is cloned for each validation.

    X : array-like of shape (n_samples, n_features)
        Training vector, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    y : array-like of shape (n_samples,) or (n_samples, n_outputs) or None
        Target relative to X for classification or regression;
        None for unsupervised learning.

    param_name : str
        Name of the parameter that will be varied.

    param_range : array-like of shape (n_values,)
        The values of the parameter that will be evaluated.

    groups : array-like of shape (n_samples,), default=None
        Group labels for the samples used while splitting the dataset into
        train/test set. Only used in conjunction with a "Group" :term:`cv`
        instance (e.g., :class:`GroupKFold`).

    cv : int, cross-validation generator or an iterable, default=None
        Determines the cross-validation splitting strategy.
        Possible inputs for cv are:

        - None, to use the default 5-fold cross validation,
        - int, to specify the number of folds in a `(Stratified)KFold`,
        - :term:`CV splitter`,
        - An iterable yielding (train, test) splits as arrays of indices.

        For int/None inputs, if the estimator is a classifier and ``y`` is
        either binary or multiclass, :class:`StratifiedKFold` is used. In all
        other cases, :class:`KFold` is used. These splitters are instantiated
        with `shuffle=False` so the splits will be the same across calls.

        Refer :ref:`User Guide <cross_validation>` for the various
        cross-validation strategies that can be used here.

        .. versionchanged:: 0.22
            ``cv`` default value if None changed from 3-fold to 5-fold.

    scoring : str or callable, default=None
        A str (see model evaluation documentation) or
        a scorer callable object / function with signature
        ``scorer(estimator, X, y)``.

    n_jobs : int, default=None
        Number of jobs to run in parallel. Training the estimator and computing
        the score are parallelized over the combinations of each parameter
        value and each cross-validation split.
        ``None`` means 1 unless in a :obj:`joblib.parallel_backend` context.
        ``-1`` means using all processors. See :term:`Glossary <n_jobs>`
        for more details.

    pre_dispatch : int or str, default='all'
        Number of predispatched jobs for parallel execution (default is
        all). The option can reduce the allocated memory. The str can
        be an expression like '2*n_jobs'.

    verbose : int, default=0
        Controls the verbosity: the higher, the more messages.

    error_score : 'raise' or numeric, default=np.nan
        Value to assign to the score if an error occurs in estimator fitting.
        If set to 'raise', the error is raised.
        If a numeric value is given, FitFailedWarning is raised.

        .. versionadded:: 0.20

    fit_params : dict, default=None
        Parameters to pass to the fit method of the estimator.

        .. versionadded:: 0.24

    Returns
    -------
    train_scores : array of shape (n_ticks, n_cv_folds)
        Scores on training sets.

    test_scores : array of shape (n_ticks, n_cv_folds)
        Scores on test set.

    Notes
    -----
    See :ref:`sphx_glr_auto_examples_model_selection_plot_validation_curve.py`
    

## validation_curve#assign:results~1/arg:delayed(_fit_and_score)( clone(estimator), X, y, scorer, train, test, verbose, parameters={param_name: v}, fit_params=fit_params, return_train_score=True, error_score=error_score, ) for train, test in cv.split(X, y, groups) for v in param_range {lead}
NOTE do not change order of iteration to allow one time cv splitters
