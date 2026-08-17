---
style: numpy
---

## <module> {lead}
Authors: Gilles Louppe, Mathieu Blondel, Maheshakya Wijewardena
License: BSD 3 clause

## _calculate_threshold {doc}
Interpret the threshold value

## _calculate_threshold#if:threshold is None/assign:est_name {lead}
determine default from estimator

## _calculate_threshold#if:threshold is None/if:is_l1_penalized or is_lasso or is_elasticnet_l1_penalized/assign:threshold {lead}
the natural default threshold is 0 when l1 penalty was used

## _estimator_has {doc}
Check if we can delegate a method to the underlying estimator.

    First, we check the fitted estimator if available, otherwise we
    check the unfitted estimator.
    

## SelectFromModel._get_support_mask#if:callable(max_features)/raise:NotFittedError {lead}
This branch is executed when `transform` is called directly and thus
`max_features_` is not set and we fallback using `self.max_features`
that is not validated

## SelectFromModel._check_max_features#if:self.max_features is not None/if:callable(self.max_features)/else {trail}
int

## SelectFromModel.fit {doc}
Fit the SelectFromModel meta-transformer.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The training input samples.

        y : array-like of shape (n_samples,), default=None
            The target values (integers that correspond to classes in
            classification, real numbers in regression).

        **fit_params : dict
            Other estimator specific parameters.

        Returns
        -------
        self : object
            Fitted estimator.
        

## SelectFromModel.threshold_ {doc}
Threshold value used for feature selection.

## SelectFromModel.partial_fit {doc}
Fit the SelectFromModel meta-transformer only once.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The training input samples.

        y : array-like of shape (n_samples,), default=None
            The target values (integers that correspond to classes in
            classification, real numbers in regression).

        **fit_params : dict
            Other estimator specific parameters.

        Returns
        -------
        self : object
            Fitted estimator.
        

## SelectFromModel.n_features_in_ {doc}
Number of features seen during `fit`.

## SelectFromModel.n_features_in_#try {lead}
For consistency with other estimators we raise a AttributeError so
that hasattr() fails if the estimator isn't fitted.
