---
style: numpy
---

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
Base class for estimators that use libsvm as backing library

    This implements support vector machine classification and regression.

    Parameter documentation is in the derived `SVC` class.
    

## BaseLibSVM._sparse_kernels {lead}
The order of these must match the integer values in LibSVM.
XXX These are actually the same in the dense case. Need to factor
this out.

## BaseLibSVM._pairwise#return {lead}
Used by cross_val_score.

## BaseLibSVM.fit {doc}
Fit the SVM model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            Training vectors, where n_samples is the number of samples
            and n_features is the number of features.
            For kernel="precomputed", the expected shape of X is
            (n_samples, n_samples).

        y : array-like, shape (n_samples,)
            Target values (class labels in classification, real numbers in
            regression)

        sample_weight : array-like, shape (n_samples,)
            Per-sample weights. Rescale C per sample. Higher weights
            force the classifier to put more emphasis on these points.

        Returns
        -------
        self : object

        Notes
        ------
        If X and y are not C-ordered and contiguous arrays of np.float64 and
        X is not a scipy.sparse.csr_matrix, X and/or y may be copied.

        If X is a dense array, then the other methods will not support sparse
        matrices as input.
        

## BaseLibSVM.fit#if:solver_type != 2 and X.shape[0] != y.shape[0] {lead}
input validation

## BaseLibSVM.fit#if:self.gamma in ('scale', 'auto_deprecated')/if:sparse/assign:X_std {lead}
std = sqrt(E[X^2] - E[X]^2)

## BaseLibSVM.fit#if:self.gamma in ('scale', 'auto_deprecated')/if:self.gamma == 'scale'/else/if:kernel_uses_gamma and not np.isclose(X_std, 1.0)/call:warnings.warn {lead}
NOTE: when deprecation ends we need to remove explicitly
setting `gamma` in examples (also in tests). See
https://github.com/scikit-learn/scikit-learn/pull/10331
for the examples/tests that need to be reverted.

## BaseLibSVM.fit#call:fit/arg:X {post}
see comment on the other call to np.iinfo in this file

## BaseLibSVM._intercept_ {lead}
In binary case, we need to flip the sign of coef, intercept and
decision function. Use self._intercept_ and self._dual_coef_
internally.

## BaseLibSVM._validate_targets {doc}
Validation of y and class_weight.

        Default implementation for SVR and one-class; overridden in BaseSVC.
        

## BaseLibSVM.class_weight_ {lead}
XXX this is ugly.
Regression models should not have a class_weight_ attribute.

## BaseLibSVM.__Xfit {lead}
you must store a reference to X to compute the kernel in predict
TODO: add keyword copy to copy on demand

## BaseLibSVM._dense_fit#assign:self.support_, self.support_vectors_, self.n_support_, self.dual_coef_, self.intercept_, self.probA_, self.probB_, self.fit_status_ {lead}
we don't pass **self.get_params() to allow subclasses to
add other parameters to __init__

## BaseLibSVM._sparse_fit#if:hasattr(self, "classes_")/else {trail}
regression

## BaseLibSVM.predict {doc}
Perform regression on samples in X.

        For an one-class model, +1 (inlier) or -1 (outlier) is returned.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            (n_samples_test, n_samples_train).

        Returns
        -------
        y_pred : array, shape (n_samples,)
        

## BaseLibSVM._sparse_predict#assign:kernel {lead}
Precondition: X is a csr_matrix of dtype np.float64.

## BaseLibSVM._sparse_predict#assign:C {trail}
C is not useful here

## BaseLibSVM._compute_kernel {doc}
Return the data transformed by a callable kernel

## BaseLibSVM._compute_kernel#if:callable(self.kernel)/assign:kernel {lead}
in the case of precomputed kernel given as a function, we
have to compute explicitly the kernel matrix

## BaseLibSVM._decision_function {doc}
Evaluates the decision function for the samples in X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        Returns
        -------
        X : array-like, shape (n_samples, n_class * (n_class-1) / 2)
            Returns the decision function of the sample for each class
            in the model.
        

## BaseLibSVM._decision_function#assign:X~1 {lead}
NOTE: _validate_for_predict contains check for is_fitted
hence must be placed before any other attributes are used.

## BaseLibSVM._decision_function#if:self._impl in ['c_svc', 'nu_svc'] and len(self.classes_) == 2 {lead}
In binary case, we need to flip the sign of coef, intercept and
decision function.

## BaseLibSVM.coef_#if:sp.issparse(coef) {lead}
coef_ being a read-only property, it's better to mark the value as
immutable to avoid hiding potential bugs for the unsuspecting user.

## BaseLibSVM.coef_#if:sp.issparse(coef)/assign:coef.data.flags.writeable {lead}
sparse matrix do not have global flags

## BaseLibSVM.coef_#if:sp.issparse(coef)/else/assign:coef.flags.writeable {lead}
regular dense array

## BaseSVC {doc}
ABC for LibSVM-based classifiers.

## BaseSVC.decision_function {doc}
Evaluates the decision function for the samples in X.

        Parameters
        ----------
        X : array-like, shape (n_samples, n_features)

        Returns
        -------
        X : array-like, shape (n_samples, n_classes * (n_classes-1) / 2)
            Returns the decision function of the sample for each class
            in the model.
            If decision_function_shape='ovr', the shape is (n_samples,
            n_classes).

        Notes
        ------
        If decision_function_shape='ovo', the function values are proportional
        to the distance of the samples X to the separating hyperplane. If the
        exact distances are required, divide the function values by the norm of
        the weight vector (``coef_``). See also `this question
        <https://stats.stackexchange.com/questions/14876/
        interpreting-distance-from-hyperplane-in-svm>`_ for further details.
        

## BaseSVC.predict {doc}
Perform classification on samples in X.

        For an one-class model, +1 or -1 is returned.

        Parameters
        ----------
        X : {array-like, sparse matrix}, shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            [n_samples_test, n_samples_train]

        Returns
        -------
        y_pred : array, shape (n_samples,)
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
        X : array-like, shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            [n_samples_test, n_samples_train]

        Returns
        -------
        T : array-like, shape (n_samples, n_classes)
            Returns the probability of the sample for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute `classes_`.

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
        X : array-like, shape (n_samples, n_features)
            For kernel="precomputed", the expected shape of X is
            [n_samples_test, n_samples_train]

        Returns
        -------
        T : array-like, shape (n_samples, n_classes)
            Returns the log-probabilities of the sample for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute `classes_`.

        Notes
        -----
        The probability model is created using cross validation, so
        the results can be slightly different than those obtained by
        predict. Also, it will produce meaningless results on very small
        datasets.
        

## BaseSVC._get_coef#if:self.dual_coef_.shape[0] == 1/assign:coef {lead}
binary classifier

## BaseSVC._get_coef#if:self.dual_coef_.shape[0] == 1/else/assign:coef {lead}
1vs1 classifier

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
level3: wether the dual solver is available for the specified
combination of loss function and penalty

## _fit_liblinear {doc}
Used by Logistic Regression (and CV) and LinearSVC/LinearSVR.

    Preprocessing is done in this function before supplying it to liblinear.

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape (n_samples, n_features)
        Training vector, where n_samples in the number of samples and
        n_features is the number of features.

    y : array-like, shape (n_samples,)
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

    class_weight : {dict, 'balanced'}, optional
        Weights associated with classes in the form ``{class_label: weight}``.
        If not given, all classes are supposed to have weight one. For
        multi-output problems, a list of dicts can be provided in the same
        order as the columns of y.

        The "balanced" mode uses the values of y to automatically adjust
        weights inversely proportional to class frequencies in the input data
        as ``n_samples / (n_classes * np.bincount(y))``

    penalty : str, {'l1', 'l2'}
        The norm of the penalty used in regularization.

    dual : bool
        Dual or primal formulation,

    verbose : int
        Set verbose to any positive number for verbosity.

    max_iter : int
        Number of iterations.

    tol : float
        Stopping condition.

    random_state : int, RandomState instance or None, optional (default=None)
        The seed of the pseudo random number generator to use when shuffling
        the data.  If int, random_state is the seed used by the random number
        generator; If RandomState instance, random_state is the random number
        generator; If None, the random number generator is the RandomState
        instance used by `np.random`.

    multi_class : str, {'ovr', 'crammer_singer'}
        `ovr` trains n_classes one-vs-rest classifiers, while `crammer_singer`
        optimizes a joint objective over all classes.
        While `crammer_singer` is interesting from an theoretical perspective
        as it is consistent it is seldom used in practice and rarely leads to
        better accuracy and is more expensive to compute.
        If `crammer_singer` is chosen, the options loss, penalty and dual will
        be ignored.

    loss : str, {'logistic_regression', 'hinge', 'squared_hinge',
                 'epsilon_insensitive', 'squared_epsilon_insensitive}
        The loss function used to fit the model.

    epsilon : float, optional (default=0.1)
        Epsilon parameter in the epsilon-insensitive loss function. Note
        that the value of this parameter depends on the scale of the target
        variable y. If unsure, set epsilon=0.

    sample_weight : array-like, optional
        Weights assigned to each sample.

    Returns
    -------
    coef_ : ndarray, shape (n_features, n_features + 1)
        The coefficient vector got by minimizing the objective function.

    intercept_ : float
        The intercept term added to the vector.

    n_iter_ : int
        Maximum number of iterations run across all classes.
    

## _fit_liblinear#assign:bias {lead}
LinearSVC breaks when intercept_scaling is <= 0

## _fit_liblinear#if:sp.issparse(X) {lead}
Liblinear doesn't support 64bit sparse matrix indices yet

## _fit_liblinear#assign:y_ind~1 {lead}
LibLinear wants targets as doubles, even for classification

## _fit_liblinear#assign:n_iter_ {lead}
Regarding rnd.randint(..) in the above signature:
seed for srand in range [0..INT_MAX); due to limitations in Numpy
on 32-bit platforms, we can't get to the UINT_MAX limit that
srand supports
