---
style: numpy
---

## <module> {doc}

Various bayesian regression


## <module>#import:math {lead}
Authors: V. Michel, F. Pedregosa, A. Gramfort
License: BSD 3 clause

## BayesianRidge {lead}
\##############################################################################
BayesianRidge regression

## BayesianRidge.fit {doc}
Fit the model.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            Training data.
        y : ndarray of shape (n_samples,)
            Target values. Will be cast to X's dtype if necessary.

        sample_weight : ndarray of shape (n_samples,), default=None
            Individual weights for each sample.

            .. versionadded:: 0.20
               parameter *sample_weight* support to BayesianRidge.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## BayesianRidge.fit#if:sample_weight is not None~2/assign:X, y, _ {lead}
Sample weight can be implemented via a simple rescaling.

## BayesianRidge.fit#assign:eps {lead}
Initialization of the values of the parameters

## BayesianRidge.fit#assign:alpha_ {lead}
Add `eps` in the denominator to omit division by zero if `np.var(y)`
is zero

## BayesianRidge.fit#for:iter_ in range(self.n_iter) {lead}
Convergence loop of the bayesian ridge regression

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/assign:coef_, rmse_ {lead}
update posterior mean coef_ based on alpha_ and lambda_ and
compute corresponding rmse

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/if:self.compute_score/assign:s {lead}
compute the log marginal likelihood

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/assign:gamma_ {lead}
Update alpha and lambda according to (MacKay, 1992)

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/if:iter_ != 0 and np.sum(np.abs(coef_old_ - coef_)) < self.tol {lead}
Check for convergence

## BayesianRidge.alpha_ {lead}
return regularization parameters and corresponding posterior mean,
log marginal likelihood and posterior covariance

## BayesianRidge.fit#if:self.compute_score/assign:s {lead}
compute the log marginal likelihood

## BayesianRidge.fit#assign:scaled_sigma_ {lead}
posterior covariance is given by 1/alpha_ * scaled_sigma_

## BayesianRidge.predict {doc}
Predict using the linear model.

        In addition to the mean of the predictive distribution, also its
        standard deviation can be returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples.

        return_std : bool, default=False
            Whether to return the standard deviation of posterior prediction.

        Returns
        -------
        y_mean : array-like of shape (n_samples,)
            Mean of predictive distribution of query points.

        y_std : array-like of shape (n_samples,)
            Standard deviation of predictive distribution of query points.
        

## BayesianRidge._update_coef_ {doc}
Update posterior mean and compute corresponding rmse.

        Posterior mean is given by coef_ = scaled_sigma_ * X.T * y where
        scaled_sigma_ = (lambda_/alpha_ * np.eye(n_features)
                         + np.dot(X.T, X))^-1
        

## BayesianRidge._log_marginal_likelihood {doc}
Log marginal likelihood.

## BayesianRidge._log_marginal_likelihood#if:n_samples > n_features {lead}
compute the log of the determinant of the posterior covariance.
posterior covariance is given by
sigma = (lambda_ * np.eye(n_features) + alpha_ * np.dot(X.T, X))^-1

## ARDRegression {lead}
\##############################################################################
ARD (Automatic Relevance Determination) regression

## ARDRegression.fit {doc}
Fit the model according to the given training data and parameters.

        Iterative procedure to maximize the evidence

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.
        y : array-like of shape (n_samples,)
            Target values (integers). Will be cast to X's dtype if necessary.

        Returns
        -------
        self : object
            Fitted estimator.
        

## ARDRegression.fit#assign:keep_lambda {lead}
Launch the convergence loop

## ARDRegression.fit#assign:eps {lead}
Initialization of the values of the parameters

## ARDRegression.fit#assign:alpha_ {lead}
Add `eps` in the denominator to omit division by zero if `np.var(y)`
is zero

## ARDRegression.fit#for:iter_ in range(self.n_iter) {lead}
Iterative procedure of ARDRegression

## ARDRegression.fit#for:iter_ in range(self.n_iter)/assign:rmse_ {lead}
Update alpha and lambda

## ARDRegression.fit#for:iter_ in range(self.n_iter)/assign:keep_lambda {lead}
Prune the weights with a precision over a threshold

## ARDRegression.fit#for:iter_ in range(self.n_iter)/if:self.compute_score {lead}
Compute the objective function

## ARDRegression.fit#for:iter_ in range(self.n_iter)/if:iter_ > 0 and np.sum(np.abs(coef_old_ - coef_)) < self.tol {lead}
Check for convergence

## ARDRegression.fit#if:keep_lambda.any()/assign:sigma_ {lead}
update sigma and mu using updated params from the last iteration

## ARDRegression._update_sigma_woodbury#assign:n_samples {lead}
See slides as referenced in the docstring note
this function is used when n_samples < n_features and will invert
a matrix of shape (n_samples, n_samples) making use of the
woodbury formula:
https://en.wikipedia.org/wiki/Woodbury_matrix_identity

## ARDRegression._update_sigma#assign:X_keep {lead}
See slides as referenced in the docstring note
this function is used when n_samples >= n_features and will
invert a matrix of shape (n_features, n_features)

## ARDRegression.predict {doc}
Predict using the linear model.

        In addition to the mean of the predictive distribution, also its
        standard deviation can be returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Samples.

        return_std : bool, default=False
            Whether to return the standard deviation of posterior prediction.

        Returns
        -------
        y_mean : array-like of shape (n_samples,)
            Mean of predictive distribution of query points.

        y_std : array-like of shape (n_samples,)
            Standard deviation of predictive distribution of query points.
        
