---
style: numpy
---

## <module> {doc}
Multi-layer Perceptron


## <module>#import:numbers {lead}
Authors: Issam H. Laradji <issam.laradji@gmail.com>
         Andreas Mueller
         Jiyuan Qian
License: BSD 3 clause

## _pack {doc}
Pack the parameters into a single vector.

## BaseMultilayerPerceptron {doc}
Base class for MLP classification and regression.

    Warning: This class should not be used directly.
    Use derived classes instead.

    .. versionadded:: 0.18
    

## BaseMultilayerPerceptron._unpack {doc}
Extract the coefficients and intercepts from packed_parameters.

## BaseMultilayerPerceptron._forward_pass {doc}
Perform a forward pass on the network by computing the values
        of the neurons in the hidden layers and the output layer.

        Parameters
        ----------
        activations : list, length = n_layers - 1
            The ith element of the list holds the values of the ith layer.
        

## BaseMultilayerPerceptron._forward_pass#for:i in range(self.n_layers_ - 1) {lead}
Iterate over the hidden layers

## BaseMultilayerPerceptron._forward_pass#for:i in range(self.n_layers_ - 1)/if:(i + 1) != (self.n_layers_ - 1) {lead}
For the hidden layers

## BaseMultilayerPerceptron._forward_pass#assign:output_activation {lead}
For the last layer

## BaseMultilayerPerceptron._forward_pass_fast {doc}
Predict using the trained model

        This is the same as _forward_pass but does not record the activations
        of all layers and only returns the last layer's activation.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        check_input : bool, default=True
            Perform input data validation or not.

        Returns
        -------
        y_pred : ndarray of shape (n_samples,) or (n_samples, n_outputs)
            The decision function of the samples for each class in the model.
        

## BaseMultilayerPerceptron._forward_pass_fast#assign:activation {lead}
Initialize first layer

## BaseMultilayerPerceptron._forward_pass_fast#assign:hidden_activation {lead}
Forward propagate

## BaseMultilayerPerceptron._compute_loss_grad {doc}
Compute the gradient of loss with respect to coefs and intercept for
        specified layer.

        This function does backpropagation for the specified one layer.
        

## BaseMultilayerPerceptron._loss_grad_lbfgs {doc}
Compute the MLP loss function and its corresponding derivatives
        with respect to the different parameters given in the initialization.

        Returned gradients are packed in a single vector so it can be used
        in lbfgs

        Parameters
        ----------
        packed_coef_inter : ndarray
            A vector comprising the flattened coefficients and intercepts.

        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        y : ndarray of shape (n_samples,)
            The target values.

        activations : list, length = n_layers - 1
            The ith element of the list holds the values of the ith layer.

        deltas : list, length = n_layers - 1
            The ith element of the list holds the difference between the
            activations of the i + 1 layer and the backpropagated error.
            More specifically, deltas are gradients of loss with respect to z
            in each layer, where z = wx + b is the value of a particular layer
            before passing through the activation function

        coef_grads : list, length = n_layers - 1
            The ith element contains the amount of change used to update the
            coefficient parameters of the ith layer in an iteration.

        intercept_grads : list, length = n_layers - 1
            The ith element contains the amount of change used to update the
            intercept parameters of the ith layer in an iteration.

        Returns
        -------
        loss : float
        grad : array-like, shape (number of nodes of all layers,)
        

## BaseMultilayerPerceptron._backprop {doc}
Compute the MLP loss function and its corresponding derivatives
        with respect to each parameter: weights and bias vectors.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        y : ndarray of shape (n_samples,)
            The target values.

        activations : list, length = n_layers - 1
             The ith element of the list holds the values of the ith layer.

        deltas : list, length = n_layers - 1
            The ith element of the list holds the difference between the
            activations of the i + 1 layer and the backpropagated error.
            More specifically, deltas are gradients of loss with respect to z
            in each layer, where z = wx + b is the value of a particular layer
            before passing through the activation function

        coef_grads : list, length = n_layers - 1
            The ith element contains the amount of change used to update the
            coefficient parameters of the ith layer in an iteration.

        intercept_grads : list, length = n_layers - 1
            The ith element contains the amount of change used to update the
            intercept parameters of the ith layer in an iteration.

        Returns
        -------
        loss : float
        coef_grads : list, length = n_layers - 1
        intercept_grads : list, length = n_layers - 1
        

## BaseMultilayerPerceptron._backprop#assign:activations {lead}
Forward propagate

## BaseMultilayerPerceptron._backprop#assign:loss_func_name {lead}
Get loss

## BaseMultilayerPerceptron._backprop#assign:values {lead}
Add L2 regularization term to loss

## BaseMultilayerPerceptron._backprop#assign:last {lead}
Backward propagate

## BaseMultilayerPerceptron._backprop#assign:deltas[last] {lead}
The calculation of delta[last] here works with following
combinations of output activation and loss function:
sigmoid and binary cross entropy, softmax and categorical cross
entropy, and identity with squared loss

## BaseMultilayerPerceptron._backprop#call:self._compute_loss_grad {lead}
Compute gradient for the last layer

## BaseMultilayerPerceptron._backprop#for:i in range(self.n_layers_ - 2, 0, -1) {lead}
Iterate over the hidden layers

## BaseMultilayerPerceptron.n_iter_ {lead}
set all attributes, allocate weights etc for first call
Initialize parameters

## BaseMultilayerPerceptron.n_layers_ {lead}
Compute the number of layers

## BaseMultilayerPerceptron._initialize#if:not is_classifier(self) {lead}
Output for regression

## BaseMultilayerPerceptron._initialize#if:not is_classifier(self)/elif:self._label_binarizer.y_type_ == "multiclass" {lead}
Output for multi class

## BaseMultilayerPerceptron._initialize#if:not is_classifier(self)/else {lead}
Output for binary class and multi-label

## BaseMultilayerPerceptron.coefs_ {lead}
Initialize coefficient and intercept layers

## BaseMultilayerPerceptron._init_coef#assign:factor {lead}
Use the initialization method recommended by
Glorot et al.

## BaseMultilayerPerceptron._init_coef#assign:coef_init~1 {lead}
Generate weights and bias:

## BaseMultilayerPerceptron._fit#assign:hidden_layer_sizes~1 {lead}
Make sure self.hidden_layer_sizes is a list

## BaseMultilayerPerceptron._fit#if:y.ndim == 1 {lead}
Ensure y is 2D

## BaseMultilayerPerceptron._random_state {lead}
check random state

## BaseMultilayerPerceptron._fit#if:first_pass/call:self._initialize {lead}
First time training the model

## BaseMultilayerPerceptron._fit#assign:activations {lead}
Initialize lists

## BaseMultilayerPerceptron._fit#if:self.solver in _STOCHASTIC_SOLVERS {lead}
Run the Stochastic optimization solver

## BaseMultilayerPerceptron._fit#if:self.solver in _STOCHASTIC_SOLVERS/elif:self.solver == "lbfgs" {lead}
Run the LBFGS solver

## BaseMultilayerPerceptron._fit#assign:weights {lead}
validate parameter weights

## BaseMultilayerPerceptron._coef_indptr {lead}
Store meta information for the parameters

## BaseMultilayerPerceptron._fit_lbfgs#for:i in range(self.n_layers_ - 1)~1 {lead}
Save sizes and indices of coefficients for faster unpacking

## BaseMultilayerPerceptron._fit_lbfgs#for:i in range(self.n_layers_ - 1)~2 {lead}
Save sizes and indices of intercepts for faster unpacking

## BaseMultilayerPerceptron._fit_lbfgs#assign:packed_coef_inter {lead}
Run LBFGS

## BaseMultilayerPerceptron._fit_stochastic#assign:early_stopping {lead}
early_stopping in partial_fit doesn't make sense

## BaseMultilayerPerceptron._fit_stochastic#if:early_stopping~1/assign:should_stratify {lead}
don't stratify in multilabel classification

## BaseMultilayerPerceptron._fit_stochastic#try/for:it in range(self.max_iter)/if:self.shuffle/assign:sample_idx {lead}
Only shuffle the sample indices instead of X and y to
reduce the memory footprint. These indices will be used
to slice the X and y.

## BaseMultilayerPerceptron._fit_stochastic#try/for:it in range(self.max_iter)/for:batch_slice in gen_batches(n_samples, batch_size)/assign:grads {lead}
update weights

## BaseMultilayerPerceptron._fit_stochastic#try/for:it in range(self.max_iter)/call:self._update_no_improvement_count {lead}
update no_improvement_count based on training loss or
validation score according to early_stopping

## BaseMultilayerPerceptron._fit_stochastic#try/for:it in range(self.max_iter)/call:self._optimizer.iteration_ends {lead}
for learning rate that needs to be updated at iteration end

## BaseMultilayerPerceptron._fit_stochastic#try/for:it in range(self.max_iter)/if:self._no_improvement_count > self.n_iter_no_change/if:early_stopping {lead}
not better than last `n_iter_no_change` iterations by tol
stop or decrease learning rate

## BaseMultilayerPerceptron._fit_stochastic#if:early_stopping~2/assign:self.coefs_ {lead}
restore best weights

## BaseMultilayerPerceptron._update_no_improvement_count#if:early_stopping/call:self.validation_scores_.append {lead}
compute validation score, use that for stopping

## BaseMultilayerPerceptron._update_no_improvement_count#if:early_stopping/assign:last_valid_score {lead}
update best parameters
use validation_scores_, not loss_curve_
let's hope no-one overloads .score with mse

## BaseMultilayerPerceptron.fit {doc}
Fit the model to data matrix X and target(s) y.

        Parameters
        ----------
        X : ndarray or sparse matrix of shape (n_samples, n_features)
            The input data.

        y : ndarray of shape (n_samples,) or (n_samples, n_outputs)
            The target values (class labels in classification, real numbers in
            regression).

        Returns
        -------
        self : object
            Returns a trained MLP model.
        

## MLPClassifier._validate_input#if:(not hasattr(self, "classes_")) or (not self.warm_start and not incremental) {lead}
Matrix of actions to be taken under the possible combinations:
The case that incremental == True and classes_ not defined is
already checked by _check_partial_fit_first_call that is called
in _partial_fit below.
The cases are already grouped into the respective if blocks below.

incremental warm_start classes_ def  action
   0            0         0        define classes_
   0            1         0        define classes_
   0            0         1        redefine classes_

   0            1         1        check compat warm_start
   1            1         1        check compat warm_start

   1            0         1        check compat last fit

Note the reliance on short-circuiting here, so that the second
or part implies that classes_ is defined.

## MLPClassifier._validate_input#assign:y {lead}
This downcast to bool is to prevent upcasting when working with
float32 data

## MLPClassifier.predict {doc}
Predict using the multi-layer perceptron classifier.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        Returns
        -------
        y : ndarray, shape (n_samples,) or (n_samples, n_classes)
            The predicted classes.
        

## MLPClassifier._predict {doc}
Private predict method with optional input validation

## MLPClassifier._score {doc}
Private score method without input validation

## MLPClassifier._score#return {lead}
Input validation would remove feature names, so we disable it

## MLPClassifier.partial_fit {doc}
Update the model with a single iteration over the given data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        y : array-like of shape (n_samples,)
            The target values.

        classes : array of shape (n_classes,), default=None
            Classes across all calls to partial_fit.
            Can be obtained via `np.unique(y_all)`, where y_all is the
            target vector of the entire dataset.
            This argument is required for the first call to partial_fit
            and can be omitted in the subsequent calls.
            Note that y doesn't need to contain all labels in `classes`.

        Returns
        -------
        self : object
            Trained MLP model.
        

## MLPClassifier.predict_log_proba {doc}
Return the log of probability estimates.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The input data.

        Returns
        -------
        log_y_prob : ndarray of shape (n_samples, n_classes)
            The predicted log-probability of the sample for each class
            in the model, where classes are ordered as they are in
            `self.classes_`. Equivalent to `log(predict_proba(X))`.
        

## MLPClassifier.predict_proba {doc}
Probability estimates.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        Returns
        -------
        y_prob : ndarray of shape (n_samples, n_classes)
            The predicted probability of the sample for each class in the
            model, where classes are ordered as they are in `self.classes_`.
        

## MLPRegressor.predict {doc}
Predict using the multi-layer perceptron model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        Returns
        -------
        y : ndarray of shape (n_samples, n_outputs)
            The predicted values.
        

## MLPRegressor._predict {doc}
Private predict method with optional input validation

## MLPRegressor._score {doc}
Private score method without input validation

## MLPRegressor._score#assign:y_pred {lead}
Input validation would remove feature names, so we disable it

## MLPRegressor.partial_fit {doc}
Update the model with a single iteration over the given data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            The input data.

        y : ndarray of shape (n_samples,)
            The target values.

        Returns
        -------
        self : object
            Trained MLP model.
        
