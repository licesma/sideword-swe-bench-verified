---
style: numpy
---

## <module> {lead}
Authors: Peter Prettenhofer <peter.prettenhofer@gmail.com> (main author)
         Mathieu Blondel (partial_fit support)

License: BSD 3 clause

## <module> {doc}
Classification, regression and One-Class SVM using Stochastic Gradient
Descent (SGD).


## DEFAULT_EPSILON {post}
Default value of ``epsilon`` parameter.

## _ValidationScoreCallback {doc}
Callback for early stopping based on validation score

## _ValidationScoreCallback.__init__#assign:self.estimator.t_ {trail}
to pass check_is_fitted

## BaseSGD {doc}
Base class for SGD classification and regression.

## BaseSGD.fit {doc}
Fit model.

## BaseSGD._more_validate_params {doc}
Validate input params.

## BaseSGD._more_validate_params#call:self._get_penalty_type {lead}
raises ValueError if not registered

## BaseSGD._more_validate_params#if:self.loss == "log" {lead}
TODO(1.3): remove "log"

## BaseSGD._get_loss_function {doc}
Get concrete ``LossFunction`` object for str ``loss``.

## BaseSGD._allocate_parameter_mem {doc}
Allocate mem for parameters; initialize if provided.

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/if:coef_init is not None {lead}
allocate coef_ for multi-class

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/if:intercept_init is not None {lead}
allocate intercept_ for multi-class

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/else/if:coef_init is not None {lead}
allocate coef_

## BaseSGD._allocate_parameter_mem#if:n_classes > 2/else/if:intercept_init is not None {lead}
allocate intercept_

## BaseSGD._allocate_parameter_mem#if:self.average > 0 {lead}
initialize average parameters

## BaseSGD._make_validation_split {doc}
Split the dataset between training set and validation set.

        Parameters
        ----------
        y : ndarray of shape (n_samples, )
            Target values.

        sample_mask : ndarray of shape (n_samples, )
            A boolean array indicating whether each sample should be included
            for validation set.

        Returns
        -------
        validation_mask : ndarray of shape (n_samples, )
            Equal to True on the validation set, False on the training set.
        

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

    learning_rate : str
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

    validation_mask : numpy array of shape [n_samples, ], default=None
        Precomputed validation mask in case _fit_binary is called in the
        context of a one-vs-rest reduction.

    random_state : int, RandomState instance, default=None
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.
    

## fit_binary#assign:y_i, coef, intercept, average_coef, average_intercept {lead}
if average is not true, average_coef, and average_intercept will be
unused

## fit_binary#assign:seed {lead}
numpy mtrand expects a C long which is a signed 32 bit integer under
Windows

## BaseSGDClassifier.loss_functions {lead}
TODO(1.3): Remove "log""

## BaseSGDClassifier._expanded_class_weight {lead}
Allocate datastructures from input arguments

## BaseSGDClassifier._partial_fit#if:n_classes > 2 {lead}
delegate to concrete training procedure

## BaseSGDClassifier._fit#if:hasattr(self, "classes_")/call:delattr {lead}
delete the attribute otherwise _partial_fit thinks it's not the first call

## BaseSGDClassifier._fit#assign:y {lead}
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

## BaseSGDClassifier._fit_multiclass#assign:random_state {lead}
Use joblib to fit OvA in parallel.
Pick the random seed for each job outside of fit_binary to avoid
sharing the estimator random state between threads which could lead
to non-deterministic behavior

## BaseSGDClassifier._fit_multiclass#assign:n_iter_ {lead}
take the maximum of n_iter_ over every binary fit

## BaseSGDClassifier.partial_fit {doc}
Perform one epoch of stochastic gradient descent on given samples.

        Internally, this method uses ``max_iter = 1``. Therefore, it is not
        guaranteed that a minimum of the cost function is reached after calling
        it once. Matters such as objective convergence, early stopping, and
        learning rate adjustments should be handled by the user.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Subset of the training data.

        y : ndarray of shape (n_samples,)
            Subset of the target values.

        classes : ndarray of shape (n_classes,), default=None
            Classes across all calls to partial_fit.
            Can be obtained by via `np.unique(y_all)`, where y_all is the
            target vector of the entire dataset.
            This argument is required for the first call to partial_fit
            and can be omitted in the subsequent calls.
            Note that y doesn't need to contain all labels in `classes`.

        sample_weight : array-like, shape (n_samples,), default=None
            Weights applied to individual samples.
            If not provided, uniform weights are assumed.

        Returns
        -------
        self : object
            Returns an instance of self.
        

## BaseSGDClassifier.fit {doc}
Fit linear model with Stochastic Gradient Descent.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data.

        y : ndarray of shape (n_samples,)
            Target values.

        coef_init : ndarray of shape (n_classes, n_features), default=None
            The initial coefficients to warm-start the optimization.

        intercept_init : ndarray of shape (n_classes,), default=None
            The initial intercept to warm-start the optimization.

        sample_weight : array-like, shape (n_samples,), default=None
            Weights applied to individual samples.
            If not provided, uniform weights are assumed. These weights will
            be multiplied with class_weight (passed through the
            constructor) if class_weight is specified.

        Returns
        -------
        self : object
            Returns an instance of self.
        

## SGDClassifier._check_proba#if:self.loss not in ("log_loss", "log", "modified_huber") {lead}
TODO(1.3): Remove "log"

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
        :class:`~sklearn.calibration.CalibratedClassifierCV` instead.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data for prediction.

        Returns
        -------
        ndarray of shape (n_samples, n_classes)
            Returns the probability of the sample for each class in the model,
            where classes are ordered as they are in `self.classes_`.

        References
        ----------
        Zadrozny and Elkan, "Transforming classifier scores into multiclass
        probability estimates", SIGKDD'02,
        https://dl.acm.org/doi/pdf/10.1145/775047.775151

        The justification for the formula in the loss="modified_huber"
        case is in the appendix B in:
        http://jmlr.csail.mit.edu/papers/volume2/zhang02c/zhang02c.pdf
        

## SGDClassifier.predict_proba#if:self.loss in ("log_loss", "log") {lead}
TODO(1.3): Remove "log"

## SGDClassifier.predict_proba#if:self.loss in ("log_loss", "log")/elif:self.loss == "modified_huber"/if:binary~2/else/assign:prob_sum {lead}
the above might assign zero to all classes, which doesn't
normalize neatly; work around this to produce uniform
probabilities

## SGDClassifier.predict_proba#if:self.loss in ("log_loss", "log")/elif:self.loss == "modified_huber"/if:binary~2/else/assign:prob {lead}
normalize

## SGDClassifier.predict_log_proba {doc}
Log of probability estimates.

        This method is only available for log loss and modified Huber loss.

        When loss="modified_huber", probability estimates may be hard zeros
        and ones, so taking the logarithm is not possible.

        See ``predict_proba`` for details.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Input data for prediction.

        Returns
        -------
        T : array-like, shape (n_samples, n_classes)
            Returns the log-probability of the sample for each class in the
            model, where classes are ordered as they are in
            `self.classes_`.
        

## BaseSGDRegressor._partial_fit#if:first_call {lead}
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
            Subset of training data.

        y : numpy array of shape (n_samples,)
            Subset of target values.

        sample_weight : array-like, shape (n_samples,), default=None
            Weights applied to individual samples.
            If not provided, uniform weights are assumed.

        Returns
        -------
        self : object
            Returns an instance of self.
        

## BaseSGDRegressor.t_ {lead}
Clear iteration count for multiple call to fit.

## BaseSGDRegressor.fit {doc}
Fit linear model with Stochastic Gradient Descent.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data.

        y : ndarray of shape (n_samples,)
            Target values.

        coef_init : ndarray of shape (n_features,), default=None
            The initial coefficients to warm-start the optimization.

        intercept_init : ndarray of shape (1,), default=None
            The initial intercept to warm-start the optimization.

        sample_weight : array-like, shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
            Fitted `SGDRegressor` estimator.
        

## BaseSGDRegressor._decision_function {doc}
Predict using the linear model

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)

        Returns
        -------
        ndarray of shape (n_samples,)
           Predicted target values per element in X.
        

## BaseSGDRegressor.predict {doc}
Predict using the linear model.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Input data.

        Returns
        -------
        ndarray of shape (n_samples,)
           Predicted target values per element in X.
        

## BaseSGDRegressor._fit_regressor#assign:seed {lead}
numpy mtrand expects a C long which is a signed 32 bit integer under
Windows

## BaseSGDRegressor._fit_regressor#if:self.average/else/assign:average_coef {trail}
Not used

## BaseSGDRegressor._fit_regressor#if:self.average/else/assign:average_intercept/item:0 {trail}
Not used

## BaseSGDRegressor._fit_regressor#if:self.average > 0/if:self.average <= self.t_ - 1.0/assign:self.coef_ {lead}
made enough updates for averaging to be taken into account

## SGDOneClassSVM._fit_one_class {doc}
Uses SGD implementation with X and y=np.ones(n_samples).

## SGDOneClassSVM._fit_one_class#assign:n_samples {lead}
The One-Class SVM uses the SGD implementation with
y=np.ones(n_samples).

## SGDOneClassSVM._fit_one_class#assign:validation_mask {lead}
early stopping is set to False for the One-Class SVM. thus
validation_mask and validation_score_cb will be set to values
associated to early_stopping=False in _make_validation_split and
_make_validation_score_cb respectively.

## SGDOneClassSVM._fit_one_class#assign:seed {lead}
numpy mtrand expects a C long which is a signed 32 bit integer under
Windows

## SGDOneClassSVM._fit_one_class#assign:pos_weight {lead}
There are no class weights for the One-Class SVM and they are
therefore set to 1.

## SGDOneClassSVM._fit_one_class#if:self.average/else/assign:average_coef {trail}
Not used

## SGDOneClassSVM._fit_one_class#if:self.average/else/assign:average_intercept/item:0 {trail}
Not used

## SGDOneClassSVM.coef_ {lead}
made enough updates for averaging to be taken into account

## SGDOneClassSVM._partial_fit#assign:sample_weight {lead}
Allocate datastructures from input arguments

## SGDOneClassSVM._partial_fit#if:getattr(self, "coef_", None) is None or coef_init is not None {lead}
We use intercept = 1 - offset where intercept is the intercept of
the SGD implementation and offset is the offset of the One-Class SVM
optimization problem.

## SGDOneClassSVM._partial_fit#call:self._fit_one_class {lead}
delegate to concrete training procedure

## SGDOneClassSVM.partial_fit {doc}
Fit linear One-Class SVM with Stochastic Gradient Descent.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Subset of the training data.
        y : Ignored
            Not used, present for API consistency by convention.

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples.
            If not provided, uniform weights are assumed.

        Returns
        -------
        self : object
            Returns a fitted instance of self.
        

## SGDOneClassSVM._fit#assign:self.t_ {lead}
Clear iteration count for multiple call to fit.

## SGDOneClassSVM.fit {doc}
Fit linear One-Class SVM with Stochastic Gradient Descent.

        This solves an equivalent optimization problem of the
        One-Class SVM primal optimization problem and returns a weight vector
        w and an offset rho such that the decision function is given by
        <w, x> - rho.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training data.
        y : Ignored
            Not used, present for API consistency by convention.

        coef_init : array, shape (n_classes, n_features)
            The initial coefficients to warm-start the optimization.

        offset_init : array, shape (n_classes,)
            The initial offset to warm-start the optimization.

        sample_weight : array-like, shape (n_samples,), optional
            Weights applied to individual samples.
            If not provided, uniform weights are assumed. These weights will
            be multiplied with class_weight (passed through the
            constructor) if class_weight is specified.

        Returns
        -------
        self : object
            Returns a fitted instance of self.
        

## SGDOneClassSVM.decision_function {doc}
Signed distance to the separating hyperplane.

        Signed distance is positive for an inlier and negative for an
        outlier.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Testing data.

        Returns
        -------
        dec : array-like, shape (n_samples,)
            Decision function values of the samples.
        

## SGDOneClassSVM.score_samples {doc}
Raw scoring function of the samples.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Testing data.

        Returns
        -------
        score_samples : array-like, shape (n_samples,)
            Unshiffted scoring function values of the samples.
        

## SGDOneClassSVM.predict {doc}
Return labels (1 inlier, -1 outlier) of the samples.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Testing data.

        Returns
        -------
        y : array, shape (n_samples,)
            Labels of the samples.
        

## SGDOneClassSVM.predict#assign:y[y == 0] {trail}
for consistency with outlier detectors
