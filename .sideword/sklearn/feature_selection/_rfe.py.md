---
style: numpy
---

## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Vincent Michel <vincent.michel@inria.fr>
         Gilles Louppe <g.louppe@gmail.com>

License: BSD 3 clause

## <module> {doc}
Recursive feature elimination for feature ranking

## _rfe_single_fit {doc}

    Return the score for a fit across one fold.
    

## _estimator_has {doc}
Check if we can delegate a method to the underlying estimator.

    First, we check the first fitted estimator if available, otherwise we
    check the unfitted estimator.
    

## RFE.classes_ {doc}
Classes labels available when `estimator` is a classifier.

        Returns
        -------
        ndarray of shape (n_classes,)
        

## RFE.fit {doc}
Fit the RFE model and then the underlying estimator on the selected features.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The training input samples.

        y : array-like of shape (n_samples,)
            The target values.

        **fit_params : dict
            Additional parameters passed to the `fit` method of the underlying
            estimator.

        Returns
        -------
        self : object
            Fitted estimator.
        

## RFE._fit#param:self {post}
Parameter step_score controls the calculation of self.scores_
step_score is not exposed to users
and is used when implementing RFECV
self.scores_ will not be calculated when calling _fit through fit

## RFE._fit#assign:n_features {lead}
Initialization

## RFE._fit#if:self.n_features_to_select is None/elif:isinstance(self.n_features_to_select, Integral) {trail}
int

## RFE._fit#if:self.n_features_to_select is None/else {trail}
float

## RFE._fit#while:np.sum(support_) > n_features_to_select {lead}
Elimination

## RFE._fit#while:np.sum(support_) > n_features_to_select/assign:features {lead}
Remaining features

## RFE._fit#while:np.sum(support_) > n_features_to_select/assign:estimator {lead}
Rank the remaining features

## RFE._fit#while:np.sum(support_) > n_features_to_select/assign:importances {lead}
Get importance and rank them

## RFE._fit#while:np.sum(support_) > n_features_to_select/assign:ranks~2 {lead}
for sparse case ranks is matrix

## RFE._fit#while:np.sum(support_) > n_features_to_select/assign:threshold {lead}
Eliminate the worse features

## RFE._fit#while:np.sum(support_) > n_features_to_select/if:step_score {lead}
Compute step score on the previous selection iteration
because 'estimator' must use features
that have not been eliminated yet

## RFE._fit#assign:features {lead}
Set final attributes

## RFE._fit#if:step_score~2 {lead}
Compute step score when only n_features_to_select features left

## RFE.predict {doc}
Reduce X to the selected features and predict using the estimator.

        Parameters
        ----------
        X : array of shape [n_samples, n_features]
            The input samples.

        Returns
        -------
        y : array of shape [n_samples]
            The predicted target values.
        

## RFE.score {doc}
Reduce X to the selected features and return the score of the estimator.

        Parameters
        ----------
        X : array of shape [n_samples, n_features]
            The input samples.

        y : array of shape [n_samples]
            The target values.

        **fit_params : dict
            Parameters to pass to the `score` method of the underlying
            estimator.

            .. versionadded:: 1.0

        Returns
        -------
        score : float
            Score of the underlying base estimator computed with the selected
            features returned by `rfe.transform(X)` and `y`.
        

## RFE.decision_function {doc}
Compute the decision function of ``X``.

        Parameters
        ----------
        X : {array-like or sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        score : array, shape = [n_samples, n_classes] or [n_samples]
            The decision function of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
            Regression and binary classification produce an array of shape
            [n_samples].
        

## RFE.predict_proba {doc}
Predict class probabilities for X.

        Parameters
        ----------
        X : {array-like or sparse matrix} of shape (n_samples, n_features)
            The input samples. Internally, it will be converted to
            ``dtype=np.float32`` and if a sparse matrix is provided
            to a sparse ``csr_matrix``.

        Returns
        -------
        p : array of shape (n_samples, n_classes)
            The class probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## RFE.predict_log_proba {doc}
Predict class log-probabilities for X.

        Parameters
        ----------
        X : array of shape [n_samples, n_features]
            The input samples.

        Returns
        -------
        p : array of shape (n_samples, n_classes)
            The class log-probabilities of the input samples. The order of the
            classes corresponds to that in the attribute :term:`classes_`.
        

## RFECV.fit {doc}
Fit the RFE model and automatically tune the number of selected features.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the total number of features.

        y : array-like of shape (n_samples,)
            Target values (integers for classification, real numbers for
            regression).

        groups : array-like of shape (n_samples,) or None, default=None
            Group labels for the samples used while splitting the dataset into
            train/test set. Only used in conjunction with a "Group" :term:`cv`
            instance (e.g., :class:`~sklearn.model_selection.GroupKFold`).

            .. versionadded:: 0.20

        Returns
        -------
        self : object
            Fitted estimator.
        

## RFECV.fit#assign:cv {lead}
Initialization

## RFECV.fit#assign:rfe~1 {lead}
Build an RFE object, which will evaluate and score each possible
feature count, down to self.min_features_to_select

## RFECV.fit#if:effective_n_jobs(self.n_jobs) == 1 {lead~1}
Determine the number of subsets of features by fitting across
the train folds and choosing the "features_to_select" parameter
that gives the least averaged error across all folds.

## RFECV.fit#if:effective_n_jobs(self.n_jobs) == 1 {lead~2}
Note that joblib raises a non-picklable error for bound methods
even if n_jobs is set to 1 with the default multiprocessing
backend.
This branching is done so that to
make sure that user code that sets n_jobs to 1
and provides bound methods as scorers is not broken with the
addition of n_jobs parameter in version 0.18.

## RFECV.fit#assign:rfe~2 {lead}
Re-execute an elimination with best_k over the whole set

## RFECV.support_ {lead}
Set final attributes

## RFECV.fit#assign:scores_rev {lead}
reverse to stay consistent with before
