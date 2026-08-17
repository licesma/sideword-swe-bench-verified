---
style: numpy
---

## <module>#import:.~1 {lead}
mypy error: error: Module 'sklearn.svm' has no attribute '_libsvm'
(and same for other imports)

## _one_vs_one_coef {doc}
Generate primal coefficients from dual coefficients
    for the one-vs-one multi class LibSVM in the case
    of a linear kernel.

## _one_vs_one_coef#assign:n_class {lead}
get 1vs1 weights for all n*(n-1) classifiers.
this is somewhat messy.
shape of dual_coef_ is nSV * (n_classes -1)
see docs for details

## _one_vs_one_coef#assign:coef {lead}
XXX we could do preallocation of coef but
would have to take care in the sparse case

## _one_vs_one_coef#for:class1 in range(n_class)/assign:sv1 {lead}
SVs for class1:

## _one_vs_one_coef#for:class1 in range(n_class)/for:class2 in range(class1 + 1, n_class)/assign:sv2 {lead}
SVs for class1:

## _one_vs_one_coef#for:class1 in range(n_class)/for:class2 in range(class1 + 1, n_class)/assign:alpha1 {lead}
dual coef for class1 SVs:

## _one_vs_one_coef#for:class1 in range(n_class)/for:class2 in range(class1 + 1, n_class)/assign:alpha2 {lead}
dual coef for class2 SVs:

## _one_vs_one_coef#for:class1 in range(n_class)/for:class2 in range(class1 + 1, n_class)/assign:alpha2/item:class1 {post}
build weight for class1 vs class2

## BaseLibSVM {doc}
Base class for estimators that use libsvm as backing library.

    This implements support vector machine classification and regression.

    Parameter documentation is in the derived `SVC` class.
    

## BaseLibSVM._sparse_kernels {lead}
The order of these must match the integer values in LibSVM.
XXX These are actually the same in the dense case. Need to factor
this out.

## BaseLibSVM._more_tags#return {lead}
Used by cross_val_score.

## BaseLibSVM.fit {doc}
Fit the SVM model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features) \
                or (n_samples, n_samples)
            Training vectors, where `n_samples` is the number of samples
            and `n_features` is the number of features.
            For kernel="precomputed", the expected shape of X is
            (n_samples, n_samples).

        y : array-like of shape (n_samples,)
            Target values (class labels in classification, real numbers in
            regression).

        sample_weight : array-like of shape (n_samples,), default=None
            Per-sample weights. Rescale C per sample. Higher weights
            force the classifier to put more emphasis on these points.

        Returns
        -------
        self : object
            Fitted estimator.

        Notes
        -----
        If X and y are not C-ordered and contiguous arrays of np.float64 and
        X is not a scipy.sparse.csr_matrix, X and/or y may be copied.

        If X is a dense array, then the other methods will not support sparse
        matrices as input.
        

## BaseLibSVM.fit#assign:n_samples {lead}
input validation

## BaseLibSVM._gamma {lead}
unused but needs to be a float for cython code that ignores
it anyway

## BaseLibSVM.fit#if:kernel == "precomputed"/elif:isinstance(self.gamma, str)/if:self.gamma == "scale"/assign:X_var {lead}
var = E[X^2] - E[X]^2 if sparse

## BaseLibSVM.fit#call:fit/arg:X {post}
see comment on the other call to np.iinfo in this file

## BaseLibSVM._intercept_ {lead}
In binary case, we need to flip the sign of coef, intercept and
decision function. Use self._intercept_ and self._dual_coef_
internally.

## BaseLibSVM.fit#if:self._impl in ["c_svc", "nu_svc"] {lead}
Since, in the case of SVC and NuSVC, the number of models optimized by
libSVM could be greater than one (depending on the input), `n_iter_`
stores an ndarray.
For the other sub-classes (SVR, NuSVR, and OneClassSVM), the number of
models optimized by libSVM is always one, so `n_iter_` stores an
integer.

## BaseLibSVM._validate_targets {doc}
Validation of y and class_weight.

        Default implementation for SVR and one-class; overridden in BaseSVC.
        

## BaseLibSVM.__Xfit {lead}
you must store a reference to X to compute the kernel in predict
TODO: add keyword copy to copy on demand

## BaseLibSVM._dense_fit#assign:( self.support_, self.support_vectors_, self._n_support, self.dual_coef_, self.intercept_, self._probA, self._probB, self.fit_status_, self._num_iter, ) {lead}
we don't pass **self.get_params() to allow subclasses to
add other parameters to __init__

## BaseLibSVM._dense_fit#assign:( self.support_, self.support_vectors_, self._n_support, self.dual_coef_, self.intercept_, self._probA, self._probB, self.fit_status_, self._num_iter, )/arg:class_weight {lead}
TODO(1.4): Replace "_class_weight" with "class_weight_"

## BaseLibSVM._sparse_fit#assign:( self.support_, self.support_vectors_, dual_coef_data, self.intercept_, self._n_support, self._probA, self._probB, self.fit_status_, self._num_iter, )/arg:getattr(self, "_class_weight", np.empty(0)) {lead}
TODO(1.4): Replace "_class_weight" with "class_weight_"

## BaseLibSVM._sparse_fit#if:hasattr(self, "classes_")/else {trail}
regression

## BaseLibSVM.predict {doc}
Perform regression on samples in X.

        For an one-class model, +1 (inlier) or -1 (outlier) is returned.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            (n_samples_test, n_samples_train).

        Returns
        -------
        y_pred : ndarray of shape (n_samples,)
            The predicted values.
        

## BaseLibSVM._sparse_predict#assign:kernel {lead}
Precondition: X is a csr_matrix of dtype np.float64.

## BaseLibSVM._sparse_predict#assign:C {trail}
C is not useful here

## BaseLibSVM._sparse_predict#return/arg:getattr(self, "_class_weight", np.empty(0)) {lead}
TODO(1.4): Replace "_class_weight" with "class_weight_"

## BaseLibSVM._compute_kernel {doc}
Return the data transformed by a callable kernel

## BaseLibSVM._compute_kernel#if:callable(self.kernel)/assign:kernel {lead}
in the case of precomputed kernel given as a function, we
have to compute explicitly the kernel matrix

## BaseLibSVM._decision_function {doc}
Evaluates the decision function for the samples in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)

        Returns
        -------
        X : array-like of shape (n_samples, n_class * (n_class-1) / 2)
            Returns the decision function of the sample for each class
            in the model.
        

## BaseLibSVM._decision_function#assign:X~1 {lead}
NOTE: _validate_for_predict contains check for is_fitted
hence must be placed before any other attributes are used.

## BaseLibSVM._decision_function#if:self._impl in ["c_svc", "nu_svc"] and len(self.classes_) == 2 {lead}
In binary case, we need to flip the sign of coef, intercept and
decision function.

## BaseLibSVM._sparse_decision_function#return/arg:getattr(self, "_class_weight", np.empty(0)) {lead}
TODO(1.4): Replace "_class_weight" with "class_weight_"

## BaseLibSVM._validate_for_predict#assign:sv {lead}
Fixes https://nvd.nist.gov/vuln/detail/CVE-2020-28975
Check that _n_support is consistent with support_vectors

## BaseLibSVM.coef_ {doc}
Weights assigned to the features when `kernel="linear"`.

        Returns
        -------
        ndarray of shape (n_features, n_classes)
        

## BaseLibSVM.coef_#if:sp.issparse(coef) {lead}
coef_ being a read-only property, it's better to mark the value as
immutable to avoid hiding potential bugs for the unsuspecting user.

## BaseLibSVM.coef_#if:sp.issparse(coef)/assign:coef.data.flags.writeable {lead}
sparse matrix do not have global flags

## BaseLibSVM.coef_#if:sp.issparse(coef)/else/assign:coef.flags.writeable {lead}
regular dense array

## BaseLibSVM.n_support_ {doc}
Number of support vectors for each class.

## BaseLibSVM.n_support_#if:svm_type in (0, 1)/else/return {lead}
SVR and OneClass
_n_support has size 2, we make it size 1

## BaseSVC {doc}
ABC for LibSVM-based classifiers.

## BaseSVC.decision_function {doc}
Evaluate the decision function for the samples in X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        X : ndarray of shape (n_samples, n_classes * (n_classes-1) / 2)
            Returns the decision function of the sample for each class
            in the model.
            If decision_function_shape='ovr', the shape is (n_samples,
            n_classes).

        Notes
        -----
        If decision_function_shape='ovo', the function values are proportional
        to the distance of the samples X to the separating hyperplane. If the
        exact distances are required, divide the function values by the norm of
        the weight vector (``coef_``). See also `this question
        <https://stats.stackexchange.com/questions/14876/
        interpreting-distance-from-hyperplane-in-svm>`_ for further details.
        If decision_function_shape='ovr', the decision function is a monotonic
        transformation of ovo decision function.
        

## BaseSVC.predict {doc}
Perform classification on samples in X.

        For an one-class model, +1 or -1 is returned.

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
        

## BaseSVC._check_proba {lead}
Hacky way of getting predict_proba to raise an AttributeError when
probability=False using properties. Do not use this in new code; when
probabilities are not available depending on a setting, introduce two
estimators.

## BaseSVC.predict_proba {doc}
Compute probabilities of possible outcomes for samples in X.

        The model need to have probability information computed at training
        time: fit with attribute `probability` set to True.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            (n_samples_test, n_samples_train).

        Returns
        -------
        T : ndarray of shape (n_samples, n_classes)
            Returns the probability of the sample for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute :term:`classes_`.

        Notes
        -----
        The probability model is created using cross validation, so
        the results can be slightly different than those obtained by
        predict. Also, it will produce meaningless results on very small
        datasets.
        

## BaseSVC.predict_log_proba {doc}
Compute log probabilities of possible outcomes for samples in X.

        The model need to have probability information computed at training
        time: fit with attribute `probability` set to True.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features) or \
                (n_samples_test, n_samples_train)
            For kernel="precomputed", the expected shape of X is
            (n_samples_test, n_samples_train).

        Returns
        -------
        T : ndarray of shape (n_samples, n_classes)
            Returns the log-probabilities of the sample for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute :term:`classes_`.

        Notes
        -----
        The probability model is created using cross validation, so
        the results can be slightly different than those obtained by
        predict. Also, it will produce meaningless results on very small
        datasets.
        

## BaseSVC._sparse_predict_proba#return/arg:getattr(self, "_class_weight", np.empty(0)) {lead}
TODO(1.4): Replace "_class_weight" with "class_weight_"

## BaseSVC._get_coef#if:self.dual_coef_.shape[0] == 1/assign:coef {lead}
binary classifier

## BaseSVC._get_coef#if:self.dual_coef_.shape[0] == 1/else/assign:coef {lead}
1vs1 classifier

## BaseSVC.probA_ {doc}
Parameter learned in Platt scaling when `probability=True`.

        Returns
        -------
        ndarray of shape  (n_classes * (n_classes - 1) / 2)
        

## BaseSVC.probB_ {doc}
Parameter learned in Platt scaling when `probability=True`.

        Returns
        -------
        ndarray of shape  (n_classes * (n_classes - 1) / 2)
        

## BaseSVC._class_weight#decorator:property {lead}
TODO(1.4): Remove

## BaseSVC._class_weight {doc}
Weights per class

## BaseSVC._class_weight#return {lead}
Class weights are defined for classifiers during
fit.

## _get_liblinear_solver_type {doc}
Find the liblinear magic number for the solver.

    This number depends on the values of the following attributes:
      - multi_class
      - penalty
      - loss
      - dual

    The same number is also internally used by LibLinear to determine
    which solver to use.
    

## _get_liblinear_solver_type#assign:_solver_type_dict {lead}
nested dicts containing level 1: available loss functions,
level2: available penalties for the given loss function,
level3: whether the dual solver is available for the specified
combination of loss function and penalty

## _fit_liblinear {doc}
Used by Logistic Regression (and CV) and LinearSVC/LinearSVR.

    Preprocessing is done in this function before supplying it to liblinear.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training vector, where `n_samples` is the number of samples and
        `n_features` is the number of features.

    y : array-like of shape (n_samples,)
        Target vector relative to X

    C : float
        Inverse of cross-validation parameter. Lower the C, the more
        the penalization.

    fit_intercept : bool
        Whether or not to fit the intercept, that is to add a intercept
        term to the decision function.

    intercept_scaling : float
        LibLinear internally penalizes the intercept and this term is subject
        to regularization just like the other terms of the feature vector.
        In order to avoid this, one should increase the intercept_scaling.
        such that the feature vector becomes [x, intercept_scaling].

    class_weight : dict or 'balanced', default=None
        Weights associated with classes in the form ``{class_label: weight}``.
        If not given, all classes are supposed to have weight one. For
        multi-output problems, a list of dicts can be provided in the same
        order as the columns of y.

        The "balanced" mode uses the values of y to automatically adjust
        weights inversely proportional to class frequencies in the input data
        as ``n_samples / (n_classes * np.bincount(y))``

    penalty : {'l1', 'l2'}
        The norm of the penalty used in regularization.

    dual : bool
        Dual or primal formulation,

    verbose : int
        Set verbose to any positive number for verbosity.

    max_iter : int
        Number of iterations.

    tol : float
        Stopping condition.

    random_state : int, RandomState instance or None, default=None
        Controls the pseudo random number generation for shuffling the data.
        Pass an int for reproducible output across multiple function calls.
        See :term:`Glossary <random_state>`.

    multi_class : {'ovr', 'crammer_singer'}, default='ovr'
        `ovr` trains n_classes one-vs-rest classifiers, while `crammer_singer`
        optimizes a joint objective over all classes.
        While `crammer_singer` is interesting from an theoretical perspective
        as it is consistent it is seldom used in practice and rarely leads to
        better accuracy and is more expensive to compute.
        If `crammer_singer` is chosen, the options loss, penalty and dual will
        be ignored.

    loss : {'logistic_regression', 'hinge', 'squared_hinge', \
            'epsilon_insensitive', 'squared_epsilon_insensitive}, \
            default='logistic_regression'
        The loss function used to fit the model.

    epsilon : float, default=0.1
        Epsilon parameter in the epsilon-insensitive loss function. Note
        that the value of this parameter depends on the scale of the target
        variable y. If unsure, set epsilon=0.

    sample_weight : array-like of shape (n_samples,), default=None
        Weights assigned to each sample.

    Returns
    -------
    coef_ : ndarray of shape (n_features, n_features + 1)
        The coefficient vector got by minimizing the objective function.

    intercept_ : float
        The intercept term added to the vector.

    n_iter_ : array of int
        Number of iterations run across for each class.
    

## _fit_liblinear#assign:bias {lead}
LinearSVC breaks when intercept_scaling is <= 0

## _fit_liblinear#if:sp.issparse(X) {lead}
Liblinear doesn't support 64bit sparse matrix indices yet

## _fit_liblinear#assign:y_ind~1 {lead}
LibLinear wants targets as doubles, even for classification

## _fit_liblinear#assign:n_iter_max {lead}
Regarding rnd.randint(..) in the above signature:
seed for srand in range [0..INT_MAX); due to limitations in Numpy
on 32-bit platforms, we can't get to the UINT_MAX limit that
srand supports
