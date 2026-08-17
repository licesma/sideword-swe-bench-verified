---
style: numpy
---

## LinearSVC.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target vector relative to X.

        sample_weight : array-like of shape (n_samples,), default=None
            Array of weights that are assigned to individual
            samples. If not provided,
            then each sample is given unit weight.

            .. versionadded:: 0.18

        Returns
        -------
        self : object
            An instance of the estimator.
        

## LinearSVC.n_iter_ {lead}
Backward compatibility: _fit_liblinear is used both by LinearSVC/R
and LogisticRegression but LogisticRegression sets a structured
`n_iter_` attribute with information about the underlying OvR fits
while LinearSVC/R only reports the maximum value.

## LinearSVR.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target vector relative to X.

        sample_weight : array-like of shape (n_samples,), default=None
            Array of weights that are assigned to individual
            samples. If not provided,
            then each sample is given unit weight.

            .. versionadded:: 0.18

        Returns
        -------
        self : object
            An instance of the estimator.
        

## LinearSVR.fit#assign:penalty {trail}
SVR only accepts l2 penalty

## LinearSVR.n_iter_ {lead}
Backward compatibility: _fit_liblinear is used both by LinearSVC/R
and LogisticRegression but LogisticRegression sets a structured
`n_iter_` attribute with information about the underlying OvR fits
while LinearSVC/R only reports the maximum value.

## SVR.class_weight_#decorator:deprecated {lead}
TODO(1.4): Remove

## NuSVR.class_weight_#decorator:deprecated {lead}
TODO(1.4): Remove

## OneClassSVM.class_weight_#decorator:deprecated {lead}
TODO(1.4): Remove

## OneClassSVM.fit {doc}
Detect the soft boundary of the set of samples X.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Set of samples, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : Ignored
            Not used, present for API consistency by convention.

        sample_weight : array-like of shape (n_samples,), default=None
            Per-sample weights. Rescale C per sample. Higher weights
            force the classifier to put more emphasis on these points.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        If X is not a C-ordered contiguous array it is copied.
        

## OneClassSVM.decision_function {doc}
Signed distance to the separating hyperplane.

        Signed distance is positive for an inlier and negative for an outlier.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.

        Returns
        -------
        dec : ndarray of shape (n_samples,)
            Returns the decision function of the samples.
        

## OneClassSVM.score_samples {doc}
Raw scoring function of the samples.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The data matrix.

        Returns
        -------
        score_samples : ndarray of shape (n_samples,)
            Returns the (unshifted) scoring function of the samples.
        

## OneClassSVM.predict {doc}
Perform classification on samples in X.

        For a one-class model, +1 or -1 is returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) or \
                (n_samples_test, n_samples_train)
            For kernel="precomputed", the expected shape of X is
            (n_samples_test, n_samples_train).

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            Class labels for samples in X.
        
