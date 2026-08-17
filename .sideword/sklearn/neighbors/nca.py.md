---
style: numpy
---

## <module> {doc}

Neighborhood Component Analysis


## <module>#import:__future__ {lead}
Authors: William de Vazelhes <wdevazelhes@gmail.com>
         John Chiotellis <ioannis.chiotellis@in.tum.de>
License: BSD 3 clause

## NeighborhoodComponentsAnalysis.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The training samples.

        y : array-like, shape (n_samples,)
            The corresponding training labels.

        Returns
        -------
        self : object
            returns a trained NeighborhoodComponentsAnalysis model.
        

## NeighborhoodComponentsAnalysis.fit#assign:X, y, init {lead}
Verify inputs X and y and NCA parameters, and transform a copy if
needed

## NeighborhoodComponentsAnalysis.random_state_ {lead}
Initialize the random generator

## NeighborhoodComponentsAnalysis.fit#assign:t_train~1 {lead}
Measure the total training time

## NeighborhoodComponentsAnalysis.fit#assign:same_class_mask {lead}
Compute a mask that stays fixed during optimization:

## NeighborhoodComponentsAnalysis.fit#assign:same_class_mask {post}
(n_samples, n_samples)

## NeighborhoodComponentsAnalysis.fit#assign:transformation {lead}
Initialize the transformation

## NeighborhoodComponentsAnalysis.fit#assign:disp {lead}
Create a dictionary of parameters to be passed to the optimizer

## NeighborhoodComponentsAnalysis.n_iter_ {lead}
Call the optimizer

## NeighborhoodComponentsAnalysis.components_ {lead}
Reshape the solution found by the optimizer

## NeighborhoodComponentsAnalysis.fit#assign:t_train~2 {lead}
Stop timer

## NeighborhoodComponentsAnalysis.fit#if:self.verbose/if:not opt_result.success {lead}
Warn the user if the algorithm did not converge

## NeighborhoodComponentsAnalysis.transform {doc}
Applies the learned transformation to the given data.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            Data samples.

        Returns
        -------
        X_embedded: array, shape (n_samples, n_components)
            The data samples transformed.

        Raises
        ------
        NotFittedError
            If :meth:`fit` has not been called before.
        

## NeighborhoodComponentsAnalysis._validate_params {doc}
Validate parameters as soon as :meth:`fit` is called.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The training samples.

        y : array-like, shape (n_samples,)
            The corresponding training labels.

        Returns
        -------
        X : array, shape (n_samples, n_features)
            The validated training samples.

        y : array, shape (n_samples,)
            The validated training labels, encoded to be integers in
            the range(0, n_classes).

        init : string or numpy array of shape (n_features_a, n_features_b)
            The validated initialization of the linear transformation.

        Raises
        -------
        TypeError
            If a parameter is not an instance of the desired type.

        ValueError
            If a parameter's value violates its legal value range or if the
            combination of two or more given parameters is incompatible.
        

## NeighborhoodComponentsAnalysis._validate_params#assign:X, y {lead}
Validate the inputs X and y, and converts y to numerical classes.

## NeighborhoodComponentsAnalysis._validate_params#if:self.n_components is not None {lead}
Check the preferred dimensionality of the projected space

## NeighborhoodComponentsAnalysis._validate_params#call:check_scalar~1 {lead}
If warm_start is enabled, check that the inputs are consistent

## NeighborhoodComponentsAnalysis._validate_params#assign:init {lead}
Check how the linear transformation should be initialized

## NeighborhoodComponentsAnalysis._validate_params#if:isinstance(init, np.ndarray)/if:init.shape[1] != X.shape[1] {lead}
Assert that init.shape[1] = X.shape[1]

## NeighborhoodComponentsAnalysis._validate_params#if:isinstance(init, np.ndarray)/if:init.shape[0] > init.shape[1] {lead}
Assert that init.shape[0] <= init.shape[1]

## NeighborhoodComponentsAnalysis._validate_params#if:isinstance(init, np.ndarray)/if:self.n_components is not None/if:self.n_components != init.shape[0] {lead}
Assert that self.n_components = init.shape[0]

## NeighborhoodComponentsAnalysis._initialize {doc}
Initialize the transformation.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)
            The training samples.

        y : array-like, shape (n_samples,)
            The training labels.

        init : string or numpy array of shape (n_features_a, n_features_b)
            The validated initialization of the linear transformation.

        Returns
        -------
        transformation : array, shape (n_components, n_features)
            The initialized linear transformation.

        

## NeighborhoodComponentsAnalysis._callback {doc}
Called after each iteration of the optimizer.

        Parameters
        ----------
        transformation : array, shape=(n_components * n_features,)
            The solution computed by the optimizer in this iteration.
        

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs {doc}
Compute the loss and the loss gradient w.r.t. ``transformation``.

        Parameters
        ----------
        transformation : array, shape (n_components * n_features,)
            The raveled linear transformation on which to compute loss and
            evaluate gradient.

        X : array, shape (n_samples, n_features)
            The training samples.

        same_class_mask : array, shape (n_samples, n_samples)
            A mask where ``mask[i, j] == 1`` if ``X[i]`` and ``X[j]`` belong
            to the same class, and ``0`` otherwise.

        Returns
        -------
        loss : float
            The loss computed for the given transformation.

        gradient : array, shape (n_components * n_features,)
            The new (flattened) gradient of the loss.
        

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:X_embedded/arg:X {trail}
(n_samples, n_components)

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:p_ij~1 {lead}
Compute softmax distances

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:p_ij~2/arg:-p_ij {trail}
(n_samples, n_samples)

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:masked_p_ij {lead}
Compute loss

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:p/arg:masked_p_ij {trail}
(n_samples, 1)

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:weighted_p_ij {lead}
Compute gradient of loss w.r.t. `transform`

## NeighborhoodComponentsAnalysis._loss_grad_lbfgs#assign:gradient {post}
time complexity of the gradient: O(n_components x n_samples x (
n_samples + n_features))
