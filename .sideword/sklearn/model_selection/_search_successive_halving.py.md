---
style: numpy
---

## _SubsampleMetaSplitter {doc}
Splitter that subsamples a given fraction of the dataset

## _top_k#assign:iteration, mean_test_score, params {lead}
Return the best candidates of a given iteration

## _top_k#assign:sorted_indices {lead}
argsort() places NaNs at the end of the array so we move NaNs to the
front of the array so the last `k` items are the those with the
highest scores.

## BaseSuccessiveHalving {doc}
Implements successive halving.

    Ref:
    Almost optimal exploration in multi-armed bandits, ICML 13
    Zohar Karnin, Tomer Koren, Oren Somekh
    

## BaseSuccessiveHalving._parameter_constraints#key:scoring {lead}
overwrite `scoring` since multi-metrics are not supported

## BaseSuccessiveHalving#call:_parameter_constraints.pop/arg:"pre_dispatch" {trail}
not used in this class

## BaseSuccessiveHalving._check_input_parameters#if:not _yields_constant_splits(self._checked_cv_orig) {lead}
We need to enforce that successive calls to cv.split() yield the same
splits: see https://github.com/scikit-learn/scikit-learn/issues/15149

## BaseSuccessiveHalving._check_input_parameters#if:isinstance(self, HalvingRandomSearchCV)/if:self.min_resources == self.n_candidates == "exhaust"/raise:ValueError {lead}
for n_candidates=exhaust to work, we need to know what
min_resources is. Similarly min_resources=exhaust needs to
know the actual number of candidates.

## BaseSuccessiveHalving._check_input_parameters#if:self.min_resources_ in ("smallest", "exhaust")/if:self.resource == "n_samples"/assign:magic_factor {lead}
please see https://gph.is/1KjihQe for a justification

## BaseSuccessiveHalving._check_input_parameters#if:self.min_resources_ in ("smallest", "exhaust")/if:self.resource == "n_samples"/else {post}
if 'exhaust', min_resources_ might be set to a higher value later
in _run_search

## BaseSuccessiveHalving._select_best_index {doc}
Custom refit callable to return the index of the best candidate.

        We want the best candidate out of the last iteration. By default
        BaseSearchCV would return the best candidate out of all iterations.

        Currently, we only support for a single metric thus `refit` and
        `refit_metric` are not required.
        

## BaseSuccessiveHalving._select_best_index#if:np.isnan(test_scores).all() {lead}
If all scores are NaNs there is no way to pick between them,
so we (arbitrarily) declare the zero'th entry the best one

## BaseSuccessiveHalving.fit {doc}
Run fit with all sets of parameters.

        Parameters
        ----------

        X : array-like, shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like, shape (n_samples,) or (n_samples, n_output), optional
            Target relative to X for classification or regression;
            None for unsupervised learning.

        groups : array-like of shape (n_samples,), default=None
            Group labels for the samples used while splitting the dataset into
            train/test set. Only used in conjunction with a "Group" :term:`cv`
            instance (e.g., :class:`~sklearn.model_selection.GroupKFold`).

        **fit_params : dict of string -> object
            Parameters passed to the ``fit`` method of the estimator.

        Returns
        -------
        self : object
            Instance of fitted estimator.
        

## BaseSuccessiveHalving.best_score_ {lead}
Set best_score_: BaseSearchCV does not set it, as refit is a callable

## BaseSuccessiveHalving._run_search#if:self.resource != "n_samples" and any( self.resource in candidate for candidate in candidate_params )/raise:ValueError {lead}
Can only check this now since we need the candidates list

## BaseSuccessiveHalving._run_search#assign:n_required_iterations {lead}
n_required_iterations is the number of iterations needed so that the
last iterations evaluates less than `factor` candidates.

## BaseSuccessiveHalving._run_search#if:self.min_resources == "exhaust"/assign:last_iteration {lead}
To exhaust the resources, we want to start with the biggest
min_resources possible so that the last (required) iteration
uses as many resources as possible

## BaseSuccessiveHalving._run_search#assign:n_possible_iterations {lead}
n_possible_iterations is the number of iterations that we can
actually do starting from min_resources and without exceeding
max_resources. Depending on max_resources and the number of
candidates, this may be higher or smaller than
n_required_iterations.

## BaseSuccessiveHalving._run_search#for:itr in range(n_iterations)/assign:power {trail}
default

## BaseSuccessiveHalving._run_search#for:itr in range(n_iterations)/if:self.aggressive_elimination/assign:power {lead}
this will set n_resources to the initial value (i.e. the
value of n_resources at the first iteration) for as many
iterations as needed (while candidates are being
eliminated), and then go on as usual.

## BaseSuccessiveHalving._run_search#for:itr in range(n_iterations)/assign:n_resources~2 {lead}
guard, probably not needed

## BaseSuccessiveHalving._run_search#for:itr in range(n_iterations)/if:self.resource == "n_samples"/assign:cv {lead}
subsampling will be done in cv.split()

## BaseSuccessiveHalving._run_search#for:itr in range(n_iterations)/if:self.resource == "n_samples"/else/assign:candidate_params {lead}
Need copy so that the n_resources of next iteration does
not overwrite

## HalvingRandomSearchCV._generate_candidate_params#if:n_candidates_first_iter == "exhaust"/assign:n_candidates_first_iter {lead}
This will generate enough candidate so that the last iteration
uses as much resources as possible
