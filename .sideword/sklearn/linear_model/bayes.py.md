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
Fit the model

        Parameters
        ----------
        X : numpy array of shape [n_samples,n_features]
            Training data
        y : numpy array of shape [n_samples]
            Target values. Will be cast to X's dtype if necessary

        sample_weight : numpy array of shape [n_samples]
            Individual weights for each sample

            .. versionadded:: 0.20
               parameter *sample_weight* support to BayesianRidge.

        Returns
        -------
        self : returns an instance of self.
        

## BayesianRidge.fit#if:sample_weight is not None/assign:X, y {lead}
Sample weight can be implemented via a simple rescaling.

## BayesianRidge.fit#assign:eps {lead}
Initialization of the values of the parameters

## BayesianRidge.fit#assign:alpha_ {lead}
Add `eps` in the denominator to omit division by zero if `np.var(y)`
is zero

## BayesianRidge.fit#for:iter_ in range(self.n_iter) {lead}
Convergence loop of the bayesian ridge regression

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/if:n_samples > n_features {lead}
Compute mu and sigma
sigma_ = lambda_ / alpha_ * np.eye(n_features) + np.dot(X.T, X)
coef_ = sigma_^-1 * XT * y

## BayesianRidge.alpha_ {lead}
Preserve the alpha and lambda values that were used to
calculate the final coefficients

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/assign:rmse_ {lead}
Update alpha and lambda

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/if:self.compute_score {lead}
Compute the objective function

## BayesianRidge.fit#for:iter_ in range(self.n_iter)/if:iter_ != 0 and np.sum(np.abs(coef_old_ - coef_)) < self.tol {lead}
Check for convergence

## BayesianRidge.predict {doc}
Predict using the linear model.

        In addition to the mean of the predictive distribution, also its
        standard deviation can be returned.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = (n_samples, n_features)
            Samples.

        return_std : boolean, optional
            Whether to return the standard deviation of posterior prediction.

        Returns
        -------
        y_mean : array, shape = (n_samples,)
            Mean of predictive distribution of query points.

        y_std : array, shape = (n_samples,)
            Standard deviation of predictive distribution of query points.
        

## ARDRegression {lead}
\##############################################################################
ARD (Automatic Relevance Determination) regression

## ARDRegression.fit {doc}
Fit the ARDRegression model according to the given training data
        and parameters.

        Iterative procedure to maximize the evidence

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            Training vector, where n_samples in the number of samples and
            n_features is the number of features.
        y : array, shape = [n_samples]
            Target values (integers). Will be cast to X's dtype if necessary

        Returns
        -------
        self : returns an instance of self.
        

## ARDRegression.fit#assign:keep_lambda {lead}
Launch the convergence loop

## ARDRegression.fit#assign:eps {lead}
Initialization of the values of the parameters

## ARDRegression.fit#assign:alpha_ {lead}
Add `eps` in the denominator to omit division by zero if `np.var(y)`
is zero

## ARDRegression.fit.update_sigma {lead}
Compute sigma and mu (using Woodbury matrix identity)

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

## ARDRegression.fit#assign:sigma_ {lead}
update sigma and mu using updated parameters from the last iteration

## ARDRegression.predict {doc}
Predict using the linear model.

        In addition to the mean of the predictive distribution, also its
        standard deviation can be returned.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape = (n_samples, n_features)
            Samples.

        return_std : boolean, optional
            Whether to return the standard deviation of posterior prediction.

        Returns
        -------
        y_mean : array, shape = (n_samples,)
            Mean of predictive distribution of query points.

        y_std : array, shape = (n_samples,)
            Standard deviation of predictive distribution of query points.
        
