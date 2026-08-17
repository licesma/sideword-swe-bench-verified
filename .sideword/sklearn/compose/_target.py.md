---
style: numpy
---

## <module> {lead}
Authors: Andreas Mueller <andreas.mueller@columbia.edu>
         Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
License: BSD 3 clause

## TransformedTargetRegressor._fit_transformer {doc}
Check transformer and fit transformer.

        Create the default transformer, fit it and make additional inverse
        check on a subset (optional).

        

## TransformedTargetRegressor._fit_transformer#call:self.transformer_.fit {lead}
XXX: sample_weight is not currently passed to the
transformer. However, if transformer starts using sample_weight, the
code should be modified accordingly. At the time to consider the
sample_prop feature, it is also a good use case to be considered.

## TransformedTargetRegressor.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        **fit_params : dict
            Parameters passed to the `fit` method of the underlying
            regressor.

        Returns
        -------
        self : object
            Fitted estimator.
        

## TransformedTargetRegressor._training_dim {lead}
store the number of dimension of the target to predict an array of
similar shape at predict

## TransformedTargetRegressor.fit#if:y.ndim == 1 {lead}
transformers are designed to modify X which is 2d dimensional, we
need to modify y accordingly.

## TransformedTargetRegressor.fit#assign:y_trans {lead}
transform y and convert back to 1d array if needed

## TransformedTargetRegressor.fit#if:y_trans.ndim == 2 and y_trans.shape[1] == 1 {lead}
FIXME: a FunctionTransformer can return a 1D array even when validate
is set to True. Therefore, we need to check the number of dimension
first.

## TransformedTargetRegressor.predict {doc}
Predict using the base regressor, applying inverse.

        The regressor is used to predict and the `inverse_func` or
        `inverse_transform` is applied before returning the prediction.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples.

        **predict_params : dict of str -> object
            Parameters passed to the `predict` method of the underlying
            regressor.

        Returns
        -------
        y_hat : ndarray of shape (n_samples,)
            Predicted values.
        

## TransformedTargetRegressor.n_features_in_ {doc}
Number of features seen during :term:`fit`.

## TransformedTargetRegressor.n_features_in_#try {lead}
For consistency with other estimators we raise a AttributeError so
that hasattr() returns False the estimator isn't fitted.
