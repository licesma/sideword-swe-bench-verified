---
style: numpy
---

## <module> {lead}
Authors: Peter Prettenhofer <peter.prettenhofer@gmail.com> (main author)
         Mathieu Blondel (partial_fit support)

License: BSD 3 clause

## <module> {doc}
Classification and regression using Stochastic Gradient Descent (SGD).

## DEFAULT_EPSILON {post}
Default value of ``epsilon`` parameter.

## _ValidationScoreCallback {doc}
Callback for early stopping based on validation score

## _ValidationScoreCallback.__init__#assign:self.estimator.t_ {trail}
to pass check_is_fitted

## BaseSGD {doc}
Base class for SGD classification and regression.

## BaseSGD.__init__#call:self._validate_params {lead}
current tests expect init to do parameter validation
but we are not allowed to set attributes

## BaseSGD.fit {doc}
Fit model.

## BaseSGD._validate_params {doc}
Validate input params. 

## BaseSGD._validate_params#call:self._get_penalty_type {lead}
raises ValueError if not registered

## BaseSGD._tol {lead}
n_iter deprecation, set self._max_iter, self._tol

## BaseSGD._validate_params#if:self.n_iter is not None/assign:max_iter {lead}
Same behavior as before 0.19

## BaseSGD._validate_params#if:self.n_iter is not None/elif:self.tol is None and self.max_iter is None/if:not for_partial_fit/call:warnings.warn {post}
Before 0.19, default was n_iter=5

## BaseSGD._validate_params#if:self.n_iter is not None/else/if:self.tol is None/call:warnings.warn {lead}
max_iter was set, but tol wasn't. The docs / warning do not
specify this case. In 0.20 tol would stay being None which
is equivalent to -inf, but it will be changed to 1e-3 in
0.21. We warn users that the behaviour (and potentially
their results) will change.

## BaseSGD._get_loss_function {doc}
Get concrete ``LossFunction`` object for str ``loss``. 

## BaseSGD._validate_sample_weight {doc}
Set the sample weight array.

## BaseSGD._validate_sample_weight#if:sample_weight is None/assign:sample_weight {lead}
uniform sample weights

## BaseSGD._validate_sample_weight#if:sample_weight is None/else/assign:sample_weight {lead}
user-provided array

## BaseSGD._allocate_parameter_mem {doc}
Allocate mem for parameters; initialize if provided.

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/if:coef_init is not None {lead}
allocate coef_ for multi-class

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/if:intercept_init is not None {lead}
allocate intercept_ for multi-class

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/else/if:coef_init is not None {lead}
allocate coef_ for binary problem

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/else/if:intercept_init is not None {lead}
allocate intercept_ for binary problem

## BaseSGD._allocate_parameter_mem#if:self.average > 0 {lead}
initialize average parameters

## BaseSGD._make_validation_split {doc}
Split the dataset between training set and validation set.

        Parameters
        ----------
        y : array, shape (n_samples, )
            Target values.

        Returns
        -------
        validation_mask : array, shape (n_samples, )
            Equal to 1 on the validation set, 0 on the training set.
        

## BaseSGD._make_validation_split#if:not self.early_stopping/return {lead}
use the full set for training, with an empty validation set

## _prepare_fit_binary {doc}
Initialization for fit_binary.

    Returns y, coef, intercept, average_coef, average_intercept.
    

## fit_binary {doc}
Fit a single binary classifier.

    The i'th class is considered the "positive" class.

    Parameters
    ----------
    est : Estimator object
        The estimator to fit

    i : int
        Index of the positive class

    X : numpy array or sparse matrix of shape [n_samples,n_features]
        Training data

    y : numpy array of shape [n_samples, ]
        Target values

    alpha : float
        The regularization parameter

    C : float
        Maximum step size for passive aggressive

    learning_rate : string
        The learning rate. Accepted values are 'constant', 'optimal',
        'invscaling', 'pa1' and 'pa2'.

    max_iter : int
        The maximum number of iterations (epochs)

    pos_weight : float
        The weight of the positive class

    neg_weight : float
        The weight of the negative class

    sample_weight : numpy array of shape [n_samples, ]
        The weight of each sample

    validation_mask : numpy array of shape [n_samples, ] or None
        Precomputed validation mask in case _fit_binary is called in the
        context of a one-vs-rest reduction.
    

## fit_binary#assign:y_i, coef, intercept, average_coef, average_intercept {lead}
if average is not true, average_coef, and average_intercept will be
unused

## fit_binary#assign:random_state {lead}
XXX should have random_state_!

## fit_binary#assign:seed {lead}
numpy mtrand expects a C long which is a signed 32 bit integer under
Windows

## BaseSGDClassifier._expanded_class_weight {lead}
Allocate datastructures from input arguments

## BaseSGDClassifier._partial_fit#if:n_classes > 2 {lead}
delegate to concrete training procedure

## BaseSGDClassifier._fit#assign:classes {lead}
labels can be encoded as float, int, or string literals
np.unique sorts in asc order; largest class id is positive class

## BaseSGDClassifier._fit#assign:self.t_ {lead}
Clear iteration count for multiple call to fit.

## BaseSGDClassifier._fit_binary {doc}
Fit a binary classifier on X and y. 

## BaseSGDClassifier._fit_binary#if:self.average > 0 {lead}
need to be 2d

## BaseSGDClassifier._fit_binary#if:self.average > 0/else/assign:self.intercept_ {lead}
intercept is a float, need to convert it to an array of length 1

## BaseSGDClassifier._fit_multiclass {doc}
Fit a multi-class classifier by combining binary classifiers

        Each binary classifier predicts one class versus all others. This
        strategy is called OvA (One versus All) or OvR (One versus Rest).
        

## BaseSGDClassifier._fit_multiclass#assign:validation_mask {lead}
Precompute the validation split using the multiclass labels
to ensure proper balancing of the classes.

## BaseSGDClassifier._fit_multiclass#assign:result {lead}
Use joblib to fit OvA in parallel.

## BaseSGDClassifier._fit_multiclass#assign:n_iter_ {lead}
take the maximum of n_iter_ over every binary fit

## BaseSGDClassifier.partial_fit {doc}
Perform one epoch of stochastic gradient descent on given samples.

        Internally, this method uses ``max_iter = 1``. Therefore, it is not
        guaranteed that a minimum of the cost function is reached after calling
        it once. Matters such as objective convergence and early stopping
        should be handled by the user.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Subset of the training data

        y : numpy array, shape (n_samples,)
            Subset of the target values

        classes : array, shape (n_classes,)
            Classes across all calls to partial_fit.
            Can be obtained by via `np.unique(y_all)`, where y_all is the
            target vector of the entire dataset.
            This argument is required for the first call to partial_fit
            and can be omitted in the subsequent calls.
            Note that y doesn't need to contain all labels in `classes`.

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples.
            If not provided, uniform weights are assumed.

        Returns
        -------
        self : returns an instance of self.
        

## BaseSGDClassifier.fit {doc}
Fit linear model with Stochastic Gradient Descent.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data

        y : numpy array, shape (n_samples,)
            Target values

        coef_init : array, shape (n_classes, n_features)
            The initial coefficients to warm-start the optimization.

        intercept_init : array, shape (n_classes,)
            The initial intercept to warm-start the optimization.

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples.
            If not provided, uniform weights are assumed. These weights will
            be multiplied with class_weight (passed through the
            constructor) if class_weight is specified

        Returns
        -------
        self : returns an instance of self.
        

## SGDClassifier.predict_proba {doc}
Probability estimates.

        This method is only available for log loss and modified Huber loss.

        Multiclass probability estimates are derived from binary (one-vs.-rest)
        estimates by simple normalization, as recommended by Zadrozny and
        Elkan.

        Binary probability estimates for loss="modified_huber" are given by
        (clip(decision_function(X), -1, 1) + 1) / 2. For other loss functions
        it is necessary to perform proper probability calibration by wrapping
        the classifier with
        :class:`sklearn.calibration.CalibratedClassifierCV` instead.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)

        Returns
        -------
        array, shape (n_samples, n_classes)
            Returns the probability of the sample for each class in the model,
            where classes are ordered as they are in `self.classes_`.

        References
        ----------
        Zadrozny and Elkan, "Transforming classifier scores into multiclass
        probability estimates", SIGKDD'02,
        http://www.research.ibm.com/people/z/zadrozny/kdd2002-Transf.pdf

        The justification for the formula in the loss="modified_huber"
        case is in the appendix B in:
        http://jmlr.csail.mit.edu/papers/volume2/zhang02c/zhang02c.pdf
        

## SGDClassifier._predict_proba#if:self.loss == "log"/elif:self.loss == "modified_huber"/if:binary~2/else/assign:prob_sum {lead}
the above might assign zero to all classes, which doesn't
normalize neatly; work around this to produce uniform
probabilities

## SGDClassifier._predict_proba#if:self.loss == "log"/elif:self.loss == "modified_huber"/if:binary~2/else/assign:prob {lead}
normalize

## SGDClassifier.predict_log_proba {doc}
Log of probability estimates.

        This method is only available for log loss and modified Huber loss.

        When loss="modified_huber", probability estimates may be hard zeros
        and ones, so taking the logarithm is not possible.

        See ``predict_proba`` for details.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        Returns
        -------
        T : array-like, shape (n_samples, n_classes)
            Returns the log-probability of the sample for each class in the
            model, where classes are ordered as they are in
            `self.classes_`.
        

## BaseSGDRegressor._partial_fit#assign:sample_weight {lead}
Allocate datastructures from input arguments

## BaseSGDRegressor.partial_fit {doc}
Perform one epoch of stochastic gradient descent on given samples.

        Internally, this method uses ``max_iter = 1``. Therefore, it is not
        guaranteed that a minimum of the cost function is reached after calling
        it once. Matters such as objective convergence and early stopping
        should be handled by the user.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Subset of training data

        y : numpy array of shape (n_samples,)
            Subset of target values

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples.
            If not provided, uniform weights are assumed.

        Returns
        -------
        self : returns an instance of self.
        

## BaseSGDRegressor.t_ {lead}
Clear iteration count for multiple call to fit.

## BaseSGDRegressor.fit {doc}
Fit linear model with Stochastic Gradient Descent.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data

        y : numpy array, shape (n_samples,)
            Target values

        coef_init : array, shape (n_features,)
            The initial coefficients to warm-start the optimization.

        intercept_init : array, shape (1,)
            The initial intercept to warm-start the optimization.

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : returns an instance of self.
        

## BaseSGDRegressor._decision_function {doc}
Predict using the linear model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)

        Returns
        -------
        array, shape (n_samples,)
           Predicted target values per element in X.
        

## BaseSGDRegressor.predict {doc}
Predict using the linear model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)

        Returns
        -------
        array, shape (n_samples,)
           Predicted target values per element in X.
        

## BaseSGDRegressor._fit_regressor#assign:seed {lead}
numpy mtrand expects a C long which is a signed 32 bit integer under
Windows
