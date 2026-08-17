---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.model_selection._search` includes utilities to fine-tune the
parameters of an estimator.


## <module>#import:abc {lead}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>,
        Gael Varoquaux <gael.varoquaux@normalesup.org>
        Andreas Mueller <amueller@ais.uni-bonn.de>
        Olivier Grisel <olivier.grisel@ensta.org>
        Raghav RV <rvraghav93@gmail.com>
License: BSD 3 clause

## ParameterGrid.__init__#if:isinstance(param_grid, Mapping)/assign:param_grid {lead}
wrap dictionary in a singleton list to support either dict
or list of dicts

## ParameterGrid.__init__#for:grid in param_grid {lead}
check if all entries are dictionaries of lists

## ParameterGrid.__iter__ {doc}
Iterate over the points in the grid.

        Returns
        -------
        params : iterator over dict of string to any
            Yields dictionaries mapping each estimator parameter to one of its
            allowed values.
        

## ParameterGrid.__iter__#for:p in self.param_grid/assign:items {lead}
Always sort the keys of a dictionary, for reproducibility

## ParameterGrid.__len__ {doc}
Number of points on the grid.

## ParameterGrid.__len__#assign:product {lead}
Product function that can handle iterables (np.product can't).

## ParameterGrid.__getitem__ {doc}
Get the parameters that would be ``ind``th in iteration

        Parameters
        ----------
        ind : int
            The iteration index

        Returns
        -------
        params : dict of string to any
            Equal to list(self)[ind]
        

## ParameterGrid.__getitem__#for:sub_grid in self.param_grid {lead}
This is used to make discrete sampling without replacement memory
efficient.

## ParameterGrid.__getitem__#for:sub_grid in self.param_grid/if:not sub_grid {lead}
XXX: could memoize information used here

## ParameterGrid.__getitem__#for:sub_grid in self.param_grid/assign:keys, values_lists {lead}
Reverse so most frequent cycling parameter comes first

## ParameterGrid.__getitem__#for:sub_grid in self.param_grid/if:ind >= total/assign:ind {lead}
Try the next grid

## ParameterSampler.__init__#if:isinstance(param_distributions, Mapping)/assign:param_distributions {lead}
wrap dictionary in a singleton list to support either dict
or list of dicts

## ParameterSampler.__iter__#assign:all_lists {lead}
check if all distributions are given as lists
in this case we want to sample without replacement

## ParameterSampler.__iter__#if:all_lists/assign:param_grid {lead}
look up sampled parameter settings in parameter grid

## ParameterSampler.__iter__#if:all_lists/else/for:_ in range(self.n_iter)/assign:items {lead}
Always sort the keys of a dictionary, for reproducibility

## ParameterSampler.__len__ {doc}
Number of points that will be sampled.

## fit_grid_point {doc}
Run fit on one set of parameters.

    Parameters
    ----------
    X : array-like, sparse matrix or list
        Input data.

    y : array-like or None
        Targets for input data.

    estimator : estimator object
        A object of that type is instantiated for each grid point.
        This is assumed to implement the scikit-learn estimator interface.
        Either estimator needs to provide a ``score`` function,
        or ``scoring`` must be passed.

    parameters : dict
        Parameters to be set on estimator for this grid point.

    train : ndarray, dtype int or bool
        Boolean mask or indices for training set.

    test : ndarray, dtype int or bool
        Boolean mask or indices for test set.

    scorer : callable or None
        The scorer callable object / function must have its signature as
        ``scorer(estimator, X, y)``.

        If ``None`` the estimator's score method is used.

    verbose : int
        Verbosity level.

    **fit_params : kwargs
        Additional parameter passed to the fit function of the estimator.

    error_score : 'raise' or numeric
        Value to assign to the score if an error occurs in estimator fitting.
        If set to 'raise', the error is raised. If a numeric value is given,
        FitFailedWarning is raised. This parameter does not affect the refit
        step, which will always raise the error. Default is ``np.nan``.

    Returns
    -------
    score : float
         Score of this parameter setting on given test split.

    parameters : dict
        The parameters that have been evaluated.

    n_samples_test : int
        Number of test samples in this split.
    

## fit_grid_point#call:check_scoring {lead}
NOTE we are not using the return value as the scorer by itself should be
validated before. We use check_scoring only to reject multimetric scorer

## BaseSearchCV {doc}
Abstract base class for hyper parameter search with cross-validation.
    

## BaseSearchCV.score {doc}
Returns the score on the given data, if the estimator has been refit.

        This uses the score defined by ``scoring`` where provided, and the
        ``best_estimator_.score`` method otherwise.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Input data, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like, shape = [n_samples] or [n_samples, n_output], optional
            Target relative to X for classification or regression;
            None for unsupervised learning.

        Returns
        -------
        score : float
        

## BaseSearchCV.predict {doc}
Call predict on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV.predict_proba {doc}
Call predict_proba on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict_proba``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV.predict_log_proba {doc}
Call predict_log_proba on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict_log_proba``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV.decision_function {doc}
Call decision_function on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``decision_function``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV.transform {doc}
Call transform on the estimator with the best found parameters.

        Only available if the underlying estimator supports ``transform`` and
        ``refit=True``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV.inverse_transform {doc}
Call inverse_transform on the estimator with the best found params.

        Only available if the underlying estimator implements
        ``inverse_transform`` and ``refit=True``.

        Parameters
        ----------
        Xt : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        

## BaseSearchCV._run_search {doc}
Repeatedly calls `evaluate_candidates` to conduct a search.

        This method, implemented in sub-classes, makes it possible to
        customize the the scheduling of evaluations: GridSearchCV and
        RandomizedSearchCV schedule evaluations for their whole parameter
        search space at once but other more sequential approaches are also
        possible: for instance is possible to iteratively schedule evaluations
        for new regions of the parameter search space based on previously
        collected evaluation results. This makes it possible to implement
        Bayesian optimization or more generally sequential model-based
        optimization by deriving from the BaseSearchCV abstract base class.

        Parameters
        ----------
        evaluate_candidates : callable
            This callback accepts a list of candidates, where each candidate is
            a dict of parameter settings. It returns a dict of all results so
            far, formatted like ``cv_results_``.

        Examples
        --------

        ::

            def _run_search(self, evaluate_candidates):
                'Try C=0.1 only if C=1 is better than C=10'
                all_results = evaluate_candidates([{'C': 1}, {'C': 10}])
                score = all_results['mean_test_score']
                if score[0] < score[1]:
                    evaluate_candidates([{'C': 0.1}])
        

## BaseSearchCV.fit {doc}
Run fit with all sets of parameters.

        Parameters
        ----------

        X : array-like, shape = [n_samples, n_features]
            Training vector, where n_samples is the number of samples and
            n_features is the number of features.

        y : array-like, shape = [n_samples] or [n_samples, n_output], optional
            Target relative to X for classification or regression;
            None for unsupervised learning.

        groups : array-like, with shape (n_samples,), optional
            Group labels for the samples used while splitting the dataset into
            train/test set. Only used in conjunction with a "Group" :term:`cv`
            instance (e.g., :class:`~sklearn.model_selection.GroupKFold`).

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of the estimator
        

## BaseSearchCV.fit#assign:scorers, self.multimetric_/arg:self.estimator {post}
This will work for both dict / list (tuple)

## BaseSearchCV.fit#if:self.refit or not self.multimetric_ {lead}
For multi-metric evaluation, store the best_index_, best_params_ and
best_score_ iff refit is one of the scorer names
In single metric evaluation, refit_metric is "score"

## BaseSearchCV.fit#if:self.refit or not self.multimetric_/if:callable(self.refit) {lead}
If callable, refit is expected to return the index of the best
parameter set.

## BaseSearchCV.scorer_ {lead}
Store the only scorer not as a dict for single metric evaluation

## BaseSearchCV._format_results#if:self.return_train_score~1 {lead}
if one choose to see train score, "out" will contain train score info

## BaseSearchCV._format_results#assign:test_scores {lead}
test_score_dicts and train_score dicts are lists of dictionaries and
we make them into dict of lists

## BaseSearchCV._format_results._store {doc}
A small helper to store the scores/times to the cv_results_

## BaseSearchCV._format_results._store#assign:array {lead}
When iterated first by splits, then by parameters
We want `array` to have `n_candidates` rows and `n_splits` cols.

## BaseSearchCV._format_results._store#if:splits/for:split_i in range(n_splits)/assign:results["split%d_%s" % (split_i, key_name)] {lead}
Uses closure to alter the results

## BaseSearchCV._format_results._store#assign:array_stds {lead}
Weighted std is not directly available in numpy

## BaseSearchCV._format_results#assign:param_results {lead}
Use one MaskedArray and mask all the places where the param is not
applicable for that candidate. Use defaultdict as each candidate may
not contain all the params

## BaseSearchCV._format_results#for:cand_i, params in enumerate(candidate_params)/for:name, value in params.items()/assign:param_results["param_%s" % name][cand_i] {lead}
An all masked empty array gets created for the key
`"param_%s" % name` at the first occurrence of `name`.
Setting the value at an index also unmasks that index

## BaseSearchCV._format_results#assign:results['params'] {lead}
Store a list of param dicts at the key 'params'

## BaseSearchCV._format_results#assign:test_sample_counts {lead}
NOTE test_sample counts (weights) remain the same for all candidates

## BaseSearchCV._format_results#for:scorer_name in scorers.keys()/call:_store {lead}
Computed the (weighted) mean and std for test scores alone

## GridSearchCV._run_search {doc}
Search all candidates in param_grid

## RandomizedSearchCV._run_search {doc}
Search n_iter candidates from param_distributions
