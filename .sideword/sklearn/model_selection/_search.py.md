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
        params : iterator over dict of str to any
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
        params : dict of str to any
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

## ParameterSampler.__iter__#if:self._is_all_lists() {lead}
if all distributions are given as lists, we want to sample without
replacement

## ParameterSampler.__iter__#if:self._is_all_lists()/assign:param_grid {lead}
look up sampled parameter settings in parameter grid

## ParameterSampler.__iter__#if:self._is_all_lists()/else/for:_ in range(self.n_iter)/assign:items {lead}
Always sort the keys of a dictionary, for reproducibility

## ParameterSampler.__len__ {doc}
Number of points that will be sampled.

## _estimator_has {doc}
Check if we can delegate a method to the underlying estimator.

    Calling a prediction method will only be available if `refit=True`. In
    such case, we check first the fitted best estimator. If it is not
    fitted, we check the unfitted estimator.

    Checking the unfitted estimator allows to use `hasattr` on the `SearchCV`
    instance even before calling `fit`.
    

## _estimator_has.check#if:hasattr(self, "best_estimator_")/call:getattr {lead}
raise an AttributeError if `attr` does not exist

## _estimator_has.check#call:getattr {lead}
raise an AttributeError if `attr` does not exist

## BaseSearchCV {doc}
Abstract base class for hyper parameter search with cross-validation.

## BaseSearchCV._more_tags#return {lead}
allows cross-validation to see 'precomputed' metrics

## BaseSearchCV.score {doc}
Return the score on the given data, if the estimator has been refit.

        This uses the score defined by ``scoring`` where provided, and the
        ``best_estimator_.score`` method otherwise.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples, n_output) \
            or (n_samples,), default=None
            Target relative to X for classification or regression;
            None for unsupervised learning.

        Returns
        -------
        score : float
            The score defined by ``scoring`` if provided, and the
            ``best_estimator_.score`` method otherwise.
        

## BaseSearchCV.score#assign:score {lead}
callable

## BaseSearchCV.score_samples {doc}
Call score_samples on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``score_samples``.

        .. versionadded:: 0.24

        Parameters
        ----------
        X : iterable
            Data to predict on. Must fulfill input requirements
            of the underlying estimator.

        Returns
        -------
        y_score : ndarray of shape (n_samples,)
            The ``best_estimator_.score_samples`` method.
        

## BaseSearchCV.predict {doc}
Call predict on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            The predicted labels or values for `X` based on the estimator with
            the best found parameters.
        

## BaseSearchCV.predict_proba {doc}
Call predict_proba on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict_proba``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_classes)
            Predicted class probabilities for `X` based on the estimator with
            the best found parameters. The order of the classes corresponds
            to that in the fitted attribute :term:`classes_`.
        

## BaseSearchCV.predict_log_proba {doc}
Call predict_log_proba on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``predict_log_proba``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_classes)
            Predicted class log-probabilities for `X` based on the estimator
            with the best found parameters. The order of the classes
            corresponds to that in the fitted attribute :term:`classes_`.
        

## BaseSearchCV.decision_function {doc}
Call decision_function on the estimator with the best found parameters.

        Only available if ``refit=True`` and the underlying estimator supports
        ``decision_function``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        y_score : ndarray of shape (n_samples,) or (n_samples, n_classes) \
                or (n_samples, n_classes * (n_classes-1) / 2)
            Result of the decision function for `X` based on the estimator with
            the best found parameters.
        

## BaseSearchCV.transform {doc}
Call transform on the estimator with the best found parameters.

        Only available if the underlying estimator supports ``transform`` and
        ``refit=True``.

        Parameters
        ----------
        X : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        Xt : {ndarray, sparse matrix} of shape (n_samples, n_features)
            `X` transformed in the new space based on the estimator with
            the best found parameters.
        

## BaseSearchCV.inverse_transform {doc}
Call inverse_transform on the estimator with the best found params.

        Only available if the underlying estimator implements
        ``inverse_transform`` and ``refit=True``.

        Parameters
        ----------
        Xt : indexable, length n_samples
            Must fulfill the input assumptions of the
            underlying estimator.

        Returns
        -------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            Result of the `inverse_transform` function for `Xt` based on the
            estimator with the best found parameters.
        

## BaseSearchCV.n_features_in_ {doc}
Number of features seen during :term:`fit`.

        Only available when `refit=True`.
        

## BaseSearchCV.n_features_in_#try {lead}
For consistency with other estimators we raise a AttributeError so
that hasattr() fails if the search estimator isn't fitted.

## BaseSearchCV.classes_ {doc}
Class labels.

        Only available when `refit=True` and the estimator is a classifier.
        

## BaseSearchCV._run_search {doc}
Repeatedly calls `evaluate_candidates` to conduct a search.

        This method, implemented in sub-classes, makes it possible to
        customize the scheduling of evaluations: GridSearchCV and
        RandomizedSearchCV schedule evaluations for their whole parameter
        search space at once but other more sequential approaches are also
        possible: for instance is possible to iteratively schedule evaluations
        for new regions of the parameter search space based on previously
        collected evaluation results. This makes it possible to implement
        Bayesian optimization or more generally sequential model-based
        optimization by deriving from the BaseSearchCV abstract base class.
        For example, Successive Halving is implemented by calling
        `evaluate_candidates` multiples times (once per iteration of the SH
        process), each time passing a different set of candidates with `X`
        and `y` of increasing sizes.

        Parameters
        ----------
        evaluate_candidates : callable
            This callback accepts:
                - a list of candidates, where each candidate is a dict of
                  parameter settings.
                - an optional `cv` parameter which can be used to e.g.
                  evaluate candidates on different dataset splits, or
                  evaluate candidates on subsampled data (as done in the
                  SucessiveHaling estimators). By default, the original `cv`
                  parameter is used, and it is available as a private
                  `_checked_cv_orig` attribute.
                - an optional `more_results` dict. Each key will be added to
                  the `cv_results_` attribute. Values should be lists of
                  length `n_candidates`

            It returns a dict of all results so far, formatted like
            ``cv_results_``.

            Important note (relevant whether the default cv is used or not):
            in randomized splitters, and unless the random_state parameter of
            cv was set to an int, calling cv.split() multiple times will
            yield different splits. Since cv.split() is called in
            evaluate_candidates, this means that candidates will be evaluated
            on different splits each time evaluate_candidates is called. This
            might be a methodological issue depending on the search strategy
            that you're implementing. To prevent randomized splitters from
            being used, you may use _split._yields_constant_splits()

        Examples
        --------

        ::

            def _run_search(self, evaluate_candidates):
                'Try C=0.1 only if C=1 is better than C=10'
                all_results = evaluate_candidates([{'C': 1}, {'C': 10}])
                score = all_results['mean_test_score']
                if score[0] < score[1]:
                    evaluate_candidates([{'C': 0.1}])
        

## BaseSearchCV._check_refit_for_multimetric {doc}
Check `refit` is compatible with `scores` is valid

## BaseSearchCV._select_best_index {doc}
Select index of the best combination of hyperparemeters.

## BaseSearchCV._select_best_index#if:callable(refit)/assign:best_index {lead}
If callable, refit is expected to return the index of the best
parameter set.

## BaseSearchCV.fit {doc}
Run fit with all sets of parameters.

        Parameters
        ----------

        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples, n_output) \
            or (n_samples,), default=None
            Target relative to X for classification or regression;
            None for unsupervised learning.

        groups : array-like of shape (n_samples,), default=None
            Group labels for the samples used while splitting the dataset into
            train/test set. Only used in conjunction with a "Group" :term:`cv`
            instance (e.g., :class:`~sklearn.model_selection.GroupKFold`).

        **fit_params : dict of str -> object
            Parameters passed to the `fit` method of the estimator.

            If a fit parameter is an array-like whose length is equal to
            `num_samples` then it will be split across CV groups along with `X`
            and `y`. For example, the :term:`sample_weight` parameter is split
            because `len(sample_weights) = len(X)`.

        Returns
        -------
        self : object
            Instance of fitted estimator.
        

## BaseSearchCV.fit.evaluate_candidates#if:callable(self.scoring) {lead}
For callable self.scoring, the return type is only know after
calling. If the return type is a dictionary, the error scores
can now be inserted with the correct key. The type checking
of out will be done in `_insert_error_scores`.

## BaseSearchCV.fit#with:parallel/assign:first_test_score {lead}
multimetric is determined here because in the case of a callable
self.scoring the return type is only known after calling

## BaseSearchCV.fit#with:parallel/if:callable(self.scoring) and self.multimetric_ {lead}
check refit_metric now for a callabe scorer that is multimetric

## BaseSearchCV.fit#if:self.refit or not self.multimetric_ {lead}
For multi-metric evaluation, store the best_index_, best_params_ and
best_score_ iff refit is one of the scorer names
In single metric evaluation, refit_metric is "score"

## BaseSearchCV.best_score_ {lead}
With a non-custom callable, we can select the best score
based on the best index

## BaseSearchCV.best_estimator_ {lead}
we clone again after setting params in case some
of the params are estimators as well.

## BaseSearchCV.scorer_ {lead}
Store the only scorer not as a dict for single metric evaluation

## BaseSearchCV._format_results#for:key, val in results.items()/assign:results[key] {lead}
each value is a list (as per evaluate_candidate's convention)
we convert it to an array for consistency with the other keys

## BaseSearchCV._format_results._store {doc}
A small helper to store the scores/times to the cv_results_

## BaseSearchCV._format_results._store#assign:array {lead}
When iterated first by splits, then by parameters
We want `array` to have `n_candidates` rows and `n_splits` cols.

## BaseSearchCV._format_results._store#if:splits/for:split_idx in range(n_splits)/assign:results["split%d_%s" % (split_idx, key_name)] {lead}
Uses closure to alter the results

## BaseSearchCV._format_results._store#assign:array_stds {lead}
Weighted std is not directly available in numpy

## BaseSearchCV._format_results._store#if:rank/if:np.isnan(array_means).all() {lead}
When the fit/scoring fails `array_means` contains NaNs, we
will exclude them from the ranking process and consider them
as tied with the worst performers.

## BaseSearchCV._format_results._store#if:rank/if:np.isnan(array_means).all()/assign:rank_result {lead}
All fit/scoring routines failed.

## BaseSearchCV._format_results#assign:param_results {lead}
Use one MaskedArray and mask all the places where the param is not
applicable for that candidate. Use defaultdict as each candidate may
not contain all the params

## BaseSearchCV._format_results#for:cand_idx, params in enumerate(candidate_params)/for:name, value in params.items()/assign:param_results["param_%s" % name][cand_idx] {lead}
An all masked empty array gets created for the key
`"param_%s" % name` at the first occurrence of `name`.
Setting the value at an index also unmasks that index

## BaseSearchCV._format_results#assign:results["params"] {lead}
Store a list of param dicts at the key 'params'

## BaseSearchCV._format_results#for:scorer_name in test_scores_dict/call:_store {lead}
Computed the (weighted) mean and std for test scores alone

## GridSearchCV._run_search {doc}
Search all candidates in param_grid

## RandomizedSearchCV._run_search {doc}
Search n_iter candidates from param_distributions
