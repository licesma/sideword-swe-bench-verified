---
style: numpy
---

## <module> {doc}

Linear Discriminant Analysis and Quadratic Discriminant Analysis


## <module> {lead}
Authors: Clemens Brunner
         Martin Billinger
         Matthieu Perrot
         Mathieu Blondel

## <module>#import:warnings {lead}
License: BSD 3-Clause

## _cov {doc}
Estimate covariance matrix (using optional covariance_estimator).
    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input data.

    shrinkage : {'empirical', 'auto'} or float, default=None
        Shrinkage parameter, possible values:
          - None or 'empirical': no shrinkage (default).
          - 'auto': automatic shrinkage using the Ledoit-Wolf lemma.
          - float between 0 and 1: fixed shrinkage parameter.

        Shrinkage parameter is ignored if  `covariance_estimator`
        is not None.

    covariance_estimator : estimator, default=None
        If not None, `covariance_estimator` is used to estimate
        the covariance matrices instead of relying on the empirical
        covariance estimator (with potential shrinkage).
        The object should have a fit method and a ``covariance_`` attribute
        like the estimators in :mod:`sklearn.covariance``.
        if None the shrinkage parameter drives the estimate.

        .. versionadded:: 0.24

    Returns
    -------
    s : ndarray of shape (n_features, n_features)
        Estimated covariance matrix.
    

## _cov#if:covariance_estimator is None/if:isinstance(shrinkage, str)/if:shrinkage == "auto"/assign:sc {trail}
standardize features

## _cov#if:covariance_estimator is None/if:isinstance(shrinkage, str)/if:shrinkage == "auto"/assign:s~2 {lead}
rescale

## _class_means {doc}
Compute class means.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input data.

    y : array-like of shape (n_samples,) or (n_samples, n_targets)
        Target values.

    Returns
    -------
    means : array-like of shape (n_classes, n_features)
        Class means.
    

## _class_means#if:is_array_api/else/assign:cnt {lead}
TODO: Explore the choice of using bincount + add.at as it seems sub optimal
from a performance-wise

## _class_cov {doc}
Compute weighted within-class covariance matrix.

    The per-class covariance are weighted by the class priors.

    Parameters
    ----------
    X : array-like of shape (n_samples, n_features)
        Input data.

    y : array-like of shape (n_samples,) or (n_samples, n_targets)
        Target values.

    priors : array-like of shape (n_classes,)
        Class priors.

    shrinkage : 'auto' or float, default=None
        Shrinkage parameter, possible values:
          - None: no shrinkage (default).
          - 'auto': automatic shrinkage using the Ledoit-Wolf lemma.
          - float between 0 and 1: fixed shrinkage parameter.

        Shrinkage parameter is ignored if `covariance_estimator` is not None.

    covariance_estimator : estimator, default=None
        If not None, `covariance_estimator` is used to estimate
        the covariance matrices instead of relying the empirical
        covariance estimator (with potential shrinkage).
        The object should have a fit method and a ``covariance_`` attribute
        like the estimators in sklearn.covariance.
        If None, the shrinkage parameter drives the estimate.

        .. versionadded:: 0.24

    Returns
    -------
    cov : array-like of shape (n_features, n_features)
        Weighted within-class covariance matrix
    

## LinearDiscriminantAnalysis.store_covariance {trail}
used only in svd solver

## LinearDiscriminantAnalysis.tol {trail}
used only in svd solver

## LinearDiscriminantAnalysis._solve_lstsq {doc}
Least squares solver.

        The least squares solver computes a straightforward solution of the
        optimal decision rule based directly on the discriminant functions. It
        can only be used for classification (with any covariance estimator),
        because
        estimation of eigenvectors is not performed. Therefore, dimensionality
        reduction with the transform is not supported.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_classes)
            Target values.

        shrinkage : 'auto', float or None
            Shrinkage parameter, possible values:
              - None: no shrinkage.
              - 'auto': automatic shrinkage using the Ledoit-Wolf lemma.
              - float between 0 and 1: fixed shrinkage parameter.

            Shrinkage parameter is ignored if  `covariance_estimator` i
            not None

        covariance_estimator : estimator, default=None
            If not None, `covariance_estimator` is used to estimate
            the covariance matrices instead of relying the empirical
            covariance estimator (with potential shrinkage).
            The object should have a fit method and a ``covariance_`` attribute
            like the estimators in sklearn.covariance.
            if None the shrinkage parameter drives the estimate.

            .. versionadded:: 0.24

        Notes
        -----
        This solver is based on [1]_, section 2.6.2, pp. 39-41.

        References
        ----------
        .. [1] R. O. Duda, P. E. Hart, D. G. Stork. Pattern Classification
           (Second Edition). John Wiley & Sons, Inc., New York, 2001. ISBN
           0-471-05669-3.
        

## LinearDiscriminantAnalysis._solve_eigen {doc}
Eigenvalue solver.

        The eigenvalue solver computes the optimal solution of the Rayleigh
        coefficient (basically the ratio of between class scatter to within
        class scatter). This solver supports both classification and
        dimensionality reduction (with any covariance estimator).

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.

        shrinkage : 'auto', float or None
            Shrinkage parameter, possible values:
              - None: no shrinkage.
              - 'auto': automatic shrinkage using the Ledoit-Wolf lemma.
              - float between 0 and 1: fixed shrinkage constant.

            Shrinkage parameter is ignored if  `covariance_estimator` i
            not None

        covariance_estimator : estimator, default=None
            If not None, `covariance_estimator` is used to estimate
            the covariance matrices instead of relying the empirical
            covariance estimator (with potential shrinkage).
            The object should have a fit method and a ``covariance_`` attribute
            like the estimators in sklearn.covariance.
            if None the shrinkage parameter drives the estimate.

            .. versionadded:: 0.24

        Notes
        -----
        This solver is based on [1]_, section 3.8.3, pp. 121-124.

        References
        ----------
        .. [1] R. O. Duda, P. E. Hart, D. G. Stork. Pattern Classification
           (Second Edition). John Wiley & Sons, Inc., New York, 2001. ISBN
           0-471-05669-3.
        

## LinearDiscriminantAnalysis._solve_eigen#assign:Sw {trail}
within scatter

## LinearDiscriminantAnalysis._solve_eigen#assign:St/arg:X {trail}
total scatter

## LinearDiscriminantAnalysis._solve_eigen#assign:Sb {trail}
between scatter

## LinearDiscriminantAnalysis._solve_eigen#assign:evecs/item:np.argsort(evals)[::-1]/arg:evals {trail}
sort eigenvectors

## LinearDiscriminantAnalysis._solve_svd {doc}
SVD solver.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,) or (n_samples, n_targets)
            Target values.
        

## LinearDiscriminantAnalysis._solve_svd#assign:std {lead}
1) within (univariate) scaling by with classes std-dev

## LinearDiscriminantAnalysis._solve_svd#assign:std[std == 0] {lead}
avoid division by zero in normalization

## LinearDiscriminantAnalysis._solve_svd#assign:X~1 {lead}
2) Within variance scaling

## LinearDiscriminantAnalysis._solve_svd#assign:U, S, Vt {lead}
SVD of centered (within)scaled data

## LinearDiscriminantAnalysis._solve_svd#assign:scalings {lead}
Scaling of within covariance is: V' 1/S

## LinearDiscriminantAnalysis._solve_svd#assign:X~2 {lead}
3) Between variance scaling
Scale weighted centers

## LinearDiscriminantAnalysis._solve_svd#assign:_, S, Vt {lead}
Centers are living in a space with n_classes-1 dim (maximum)
Use SVD to find projection in the space spanned by the
(n_classes) centers

## LinearDiscriminantAnalysis.fit {doc}
Fit the Linear Discriminant Analysis model.

           .. versionchanged:: 0.19
              *store_covariance* has been moved to main constructor.

           .. versionchanged:: 0.19
              *tol* has been moved to main constructor.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,)
            Target values.

        Returns
        -------
        self : object
            Fitted estimator.
        

## LinearDiscriminantAnalysis.fit#if:self.priors is None {trail}
estimate priors from sample

## LinearDiscriminantAnalysis.fit#if:self.priors is None/assign:_, cnts/arg:y {trail}
non-negative ints

## LinearDiscriminantAnalysis.fit#assign:max_components {lead}
Maximum number of components no matter what n_components is
specified:

## LinearDiscriminantAnalysis.fit#if:self.classes_.size == 2 {trail}
treat binary case as a special case

## LinearDiscriminantAnalysis.transform {doc}
Project data to maximize class separation.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        X_new : ndarray of shape (n_samples, n_components) or \
            (n_samples, min(rank, n_components))
            Transformed data. In the case of the 'svd' solver, the shape
            is (n_samples, min(rank, n_components)).
        

## LinearDiscriminantAnalysis.predict_proba {doc}
Estimate probability.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            Estimated probabilities.
        

## LinearDiscriminantAnalysis.predict_log_proba {doc}
Estimate log probability.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Input data.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            Estimated log probabilities.
        

## LinearDiscriminantAnalysis.predict_log_proba#if:hasattr(info, "smallest_normal")/else/assign:smallest_normal {lead}
smallest_normal was introduced in NumPy 1.22

## LinearDiscriminantAnalysis.decision_function {doc}
Apply decision function to an array of samples.

        The decision function is equal (up to a constant factor) to the
        log-posterior of the model, i.e. `log p(y = k | x)`. In a binary
        classification setting this instead corresponds to the difference
        `log p(y = 1 | x) - log p(y = 0 | x)`. See :ref:`lda_qda_math`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Array of samples (test vectors).

        Returns
        -------
        C : ndarray of shape (n_samples,) or (n_samples, n_classes)
            Decision function values related to each class, per sample.
            In the two-class case, the shape is (n_samples,), giving the
            log likelihood ratio of the positive class.
        

## LinearDiscriminantAnalysis.decision_function#return {lead}
Only override for the doc

## QuadraticDiscriminantAnalysis.fit {doc}
Fit the model according to the given training data and parameters.

            .. versionchanged:: 0.19
               ``store_covariances`` has been moved to main constructor as
               ``store_covariance``

            .. versionchanged:: 0.19
               ``tol`` has been moved to main constructor.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values (integers).

        Returns
        -------
        self : object
            Fitted estimator.
        

## QuadraticDiscriminantAnalysis.fit#for:ind in range(n_classes)/assign:_, S, Vt {lead}
Xgc = U * S * V.T

## QuadraticDiscriminantAnalysis.fit#for:ind in range(n_classes)/if:self.store_covariance or store_covariance/call:cov.append {lead}
cov = V * (S^2 / (n-1)) * V.T

## QuadraticDiscriminantAnalysis._decision_function#call:check_is_fitted {lead}
return log posterior, see eq (4.12) p. 110 of the ESL.

## QuadraticDiscriminantAnalysis._decision_function#assign:norm2~2/arg:norm2 {trail}
shape = [len(X), n_classes]

## QuadraticDiscriminantAnalysis.decision_function {doc}
Apply decision function to an array of samples.

        The decision function is equal (up to a constant factor) to the
        log-posterior of the model, i.e. `log p(y = k | x)`. In a binary
        classification setting this instead corresponds to the difference
        `log p(y = 1 | x) - log p(y = 0 | x)`. See :ref:`lda_qda_math`.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Array of samples (test vectors).

        Returns
        -------
        C : ndarray of shape (n_samples,) or (n_samples, n_classes)
            Decision function values related to each class, per sample.
            In the two-class case, the shape is (n_samples,), giving the
            log likelihood ratio of the positive class.
        

## QuadraticDiscriminantAnalysis.decision_function#if:len(self.classes_) == 2 {lead}
handle special case of two classes

## QuadraticDiscriminantAnalysis.predict {doc}
Perform classification on an array of test vectors X.

        The predicted class C for each sample in X is returned.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Vector to be scored, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        C : ndarray of shape (n_samples,)
            Estimated probabilities.
        

## QuadraticDiscriminantAnalysis.predict_proba {doc}
Return posterior probabilities of classification.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Array of samples/test vectors.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            Posterior probabilities of classification per class.
        

## QuadraticDiscriminantAnalysis.predict_proba#assign:likelihood {lead}
compute the likelihood of the underlying gaussian models
up to a multiplicative constant.

## QuadraticDiscriminantAnalysis.predict_proba#return {lead}
compute posterior probabilities

## QuadraticDiscriminantAnalysis.predict_log_proba {doc}
Return log of posterior probabilities of classification.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Array of samples/test vectors.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            Posterior log-probabilities of classification per class.
        

## QuadraticDiscriminantAnalysis.predict_log_proba#assign:probas_ {lead}
XXX : can do better to avoid precision overflows
