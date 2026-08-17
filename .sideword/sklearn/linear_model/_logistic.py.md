---
style: numpy
---

## <module> {doc}

Logistic Regression


## <module>#import:numbers~1 {lead}
Author: Gael Varoquaux <gael.varoquaux@normalesup.org>
        Fabian Pedregosa <f@bianp.net>
        Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
        Manoj Kumar <manojkumarsivaraj334@gmail.com>
        Lars Buitinck
        Simon Wu <s8wu@uwaterloo.ca>
        Arthur Mensch <arthur.mensch@m4x.org

## _check_solver#if:solver not in ["liblinear", "saga"] and penalty not in ("l2", "none", None) {lead}
TODO(1.4): Remove "none" option

## _check_multi_class {doc}
Computes the multi class type, either "multinomial" or "ovr".

    For `n_classes` > 2 and a solver that supports it, returns "multinomial".
    For all other cases, in particular binary classification, return "ovr".
    

## _logistic_regression_path {doc}
Compute a Logistic Regression model for a list of regularization
    parameters.

    This is an implementation that uses the result of the previous model
    to speed up computations along the set of solutions, making it faster
    than sequentially calling LogisticRegression for the different parameters.
    Note that there will be no speedup with liblinear solver, since it does
    not handle warm-starting.

    Read more in the :ref:`User Guide <logistic_regression>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Input data.

    y : array-like of shape (n_samples,) or (n_samples, n_targets)
        Input data, target values.

    pos_class : int, default=None
        The class with respect to which we perform a one-vs-all fit.
        If None, then it is assumed that the given problem is binary.

    Cs : int or array-like of shape (n_cs,), default=10
        List of values for the regularization parameter or integer specifying
        the number of regularization parameters that should be used. In this
        case, the parameters will be chosen in a logarithmic scale between
        1e-4 and 1e4.

    fit_intercept : bool, default=True
        Whether to fit an intercept for the model. In this case the shape of
        the returned array is (n_cs, n_features + 1).

    max_iter : int, default=100
        Maximum number of iterations for the solver.

    tol : float, default=1e-4
        Stopping criterion. For the newton-cg and lbfgs solvers, the iteration
        will stop when ``max{|g_i | i = 1, ..., n} <= tol``
        where ``g_i`` is the i-th component of the gradient.

    verbose : int, default=0
        For the liblinear and lbfgs solvers set verbose to any positive
        number for verbosity.

    solver : {'lbfgs', 'liblinear', 'newton-cg', 'newton-cholesky', 'sag', 'saga'}, \
            default='lbfgs'
        Numerical solver to use.

    coef : array-like of shape (n_features,), default=None
        Initialization value for coefficients of logistic regression.
        Useless for liblinear solver.

    class_weight : dict or 'balanced', default=None
        Weights associated with classes in the form ``{class_label: weight}``.
        If not given, all classes are supposed to have weight one.

        The "balanced" mode uses the values of y to automatically adjust
        weights inversely proportional to class frequencies in the input data
        as ``n_samples / (n_classes * np.bincount(y))``.

        Note that these weights will be multiplied with sample_weight (passed
        through the fit method) if sample_weight is specified.

    dual : bool, default=False
        Dual or primal formulation. Dual formulation is only implemented for
        l2 penalty with liblinear solver. Prefer dual=False when
        n_samples > n_features.

    penalty : {'l1', 'l2', 'elasticnet'}, default='l2'
        Used to specify the norm used in the penalization. The 'newton-cg',
        'sag' and 'lbfgs' solvers support only l2 penalties. 'elasticnet' is
        only supported by the 'saga' solver.

    intercept_scaling : float, default=1.
        Useful only when the solver 'liblinear' is used
        and self.fit_intercept is set to True. In this case, x becomes
        [x, self.intercept_scaling],
        i.e. a "synthetic" feature with constant value equal to
        intercept_scaling is appended to the instance vector.
        The intercept becomes ``intercept_scaling * synthetic_feature_weight``.

        Note! the synthetic feature weight is subject to l1/l2 regularization
        as all other features.
        To lessen the effect of regularization on synthetic feature weight
        (and therefore on the intercept) intercept_scaling has to be increased.

    multi_class : {'ovr', 'multinomial', 'auto'}, default='auto'
        If the option chosen is 'ovr', then a binary problem is fit for each
        label. For 'multinomial' the loss minimised is the multinomial loss fit
        across the entire probability distribution, *even when the data is
        binary*. 'multinomial' is unavailable when solver='liblinear'.
        'auto' selects 'ovr' if the data is binary, or if solver='liblinear',
        and otherwise selects 'multinomial'.

        .. versionadded:: 0.18
           Stochastic Average Gradient descent solver for 'multinomial' case.
        .. versionchanged:: 0.22
            Default changed from 'ovr' to 'auto' in 0.22.

    random_state : int, RandomState instance, default=None
        Used when ``solver`` == 'sag', 'saga' or 'liblinear' to shuffle the
        data. See :term:`Glossary <random_state>` for details.

    check_input : bool, default=True
        If False, the input arrays X and y will not be checked.

    max_squared_sum : float, default=None
        Maximum squared sum of X over samples. Used only in SAG solver.
        If None, it will be computed, going through all the samples.
        The value should be precomputed to speed up cross validation.

    sample_weight : array-like of shape(n_samples,), default=None
        Array of weights that are assigned to individual samples.
        If not provided, then each sample is given unit weight.

    l1_ratio : float, default=None
        The Elastic-Net mixing parameter, with ``0 <= l1_ratio <= 1``. Only
        used if ``penalty='elasticnet'``. Setting ``l1_ratio=0`` is equivalent
        to using ``penalty='l2'``, while setting ``l1_ratio=1`` is equivalent
        to using ``penalty='l1'``. For ``0 < l1_ratio <1``, the penalty is a
        combination of L1 and L2.

    n_threads : int, default=1
       Number of OpenMP threads to use.

    Returns
    -------
    coefs : ndarray of shape (n_cs, n_features) or (n_cs, n_features + 1)
        List of coefficients for the Logistic Regression model. If
        fit_intercept is set to True then the second dimension will be
        n_features + 1, where the last item represents the intercept. For
        ``multiclass='multinomial'``, the shape is (n_classes, n_cs,
        n_features) or (n_classes, n_cs, n_features + 1).

    Cs : ndarray
        Grid of Cs used for cross-validation.

    n_iter : array of shape (n_cs,)
        Actual number of iteration for each Cs.

    Notes
    -----
    You might get slightly different results with the solver liblinear than
    with the others since this uses LIBLINEAR which penalizes the intercept.

    .. versionchanged:: 0.19
        The "copy" parameter was removed.
    

## _logistic_regression_path#if:check_input {lead}
Preprocessing.

## _logistic_regression_path#if:pos_class is None and multi_class != "multinomial"/assign:pos_class {lead}
np.unique(y) gives labels in sorted order.

## _logistic_regression_path#assign:sample_weight {lead}
If sample weights exist, convert them to array (support for lists)
and check length
Otherwise set them to 1 for all examples

## _logistic_regression_path#if:solver == "newton-cholesky"/assign:sw_sum {lead}
IMPORTANT NOTE: Rescaling of sample_weight:
Same as in _GeneralizedLinearRegressor.fit().
We want to minimize
    obj = 1/(2*sum(sample_weight)) * sum(sample_weight * deviance)
        + 1/2 * alpha * L2,
with
    deviance = 2 * log_loss.
The objective is invariant to multiplying sample_weight by a constant. We
choose this constant such that sum(sample_weight) = 1. Thus, we end up with
    obj = sum(sample_weight * loss) + 1/2 * alpha * L2.
Note that LinearModelLoss.loss() computes sum(sample_weight * loss).

This rescaling has to be done before multiplying by class_weights.

## _logistic_regression_path#if:solver == "newton-cholesky"/assign:sw_sum {trail}
needed to rescale penalty, nasty matter!

## _logistic_regression_path#assign:le {lead}
If class_weights is a dict (provided by the user), the weights
are assigned to the original labels. If it is "balanced", then
the class_weights are assigned after masking the labels with a OvR.

## _logistic_regression_path#if:multi_class == "ovr" {lead}
For doing a ovr, we need to mask the labels first. For the
multinomial case this is not necessary.

## _logistic_regression_path#if:multi_class == "ovr"/if:solver in ["lbfgs", "newton-cg", "newton-cholesky"]/assign:mask_classes {lead}
HalfBinomialLoss, used for those solvers, represents y in [0, 1] instead
of in [-1, 1].

## _logistic_regression_path#if:multi_class == "ovr"/if:class_weight == "balanced" {lead}
for compute_class_weight

## _logistic_regression_path#if:multi_class == "ovr"/else/if:solver in ["sag", "saga", "lbfgs", "newton-cg"]/assign:le {lead}
SAG, lbfgs and newton-cg multinomial solvers need LabelEncoder,
not LabelBinarizer, i.e. y as a 1d-array of integers.
LabelEncoder also saves memory compared to LabelBinarizer, especially
when n_classes is large.

## _logistic_regression_path#if:multi_class == "ovr"/else/if:solver in ["sag", "saga", "lbfgs", "newton-cg"]/else/assign:lbin {lead}
For liblinear solver, apply LabelBinarizer, i.e. y is one-hot encoded.

## _logistic_regression_path#if:coef is not None/if:multi_class == "ovr" {lead}
it must work both giving the bias term and not

## _logistic_regression_path#if:coef is not None/if:multi_class == "ovr"/else/assign:n_classes {lead}
For binary problems coef.shape[0] should be 1, otherwise it
should be classes.size.

## _logistic_regression_path#if:multi_class == "multinomial"/if:solver in ["lbfgs", "newton-cg"]/assign:w0 {lead}
scipy.optimize.minimize and newton-cg accept only ravelled parameters,
i.e. 1d-arrays. LinearModelLoss expects classes to be contiguous and
reconstructs the 2d-array via w0.reshape((n_classes, -1), order="F").
As w0 is F-contiguous, ravel(order="F") also avoids a copy.

## _logistic_regression_path#if:multi_class == "multinomial"/if:solver in "lbfgs"/elif:solver == "newton-cg"/assign:hess {trail}
hess = [gradient, hessp]

## _logistic_regression_path#if:multi_class == "multinomial"/else/if:solver == "lbfgs"/elif:solver == "newton-cg"/assign:hess {trail}
hess = [gradient, hessp]

## _logistic_regression_path#for:i, C in enumerate(Cs)/if:solver == "lbfgs"/elif:solver == "newton-cholesky"/assign:l2_reg_strength {lead}
The division by sw_sum is a consequence of the rescaling of
sample_weight, see comment above.

## _logistic_regression_path#for:i, C in enumerate(Cs)/if:solver == "lbfgs"/elif:solver in ["sag", "saga"]/if:penalty == "l1" {lead}
alpha is for L2-norm, beta is for L1-norm

## _logistic_regression_path#for:i, C in enumerate(Cs)/if:solver == "lbfgs"/elif:solver in ["sag", "saga"]/if:penalty == "l1"/else {trail}
Elastic-Net penalty

## _log_reg_scoring_path {lead}
helper function for LogisticCV

## _log_reg_scoring_path {doc}
Computes scores across logistic_regression_path

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Training data.

    y : array-like of shape (n_samples,) or (n_samples, n_targets)
        Target labels.

    train : list of indices
        The indices of the train set.

    test : list of indices
        The indices of the test set.

    pos_class : int, default=None
        The class with respect to which we perform a one-vs-all fit.
        If None, then it is assumed that the given problem is binary.

    Cs : int or list of floats, default=10
        Each of the values in Cs describes the inverse of
        regularization strength. If Cs is as an int, then a grid of Cs
        values are chosen in a logarithmic scale between 1e-4 and 1e4.
        If not provided, then a fixed set of values for Cs are used.

    scoring : callable, default=None
        A string (see model evaluation documentation) or
        a scorer callable object / function with signature
        ``scorer(estimator, X, y)``. For a list of scoring functions
        that can be used, look at :mod:`sklearn.metrics`. The
        default scoring option used is accuracy_score.

    fit_intercept : bool, default=False
        If False, then the bias term is set to zero. Else the last
        term of each coef_ gives us the intercept.

    max_iter : int, default=100
        Maximum number of iterations for the solver.

    tol : float, default=1e-4
        Tolerance for stopping criteria.

    class_weight : dict or 'balanced', default=None
        Weights associated with classes in the form ``{class_label: weight}``.
        If not given, all classes are supposed to have weight one.

        The "balanced" mode uses the values of y to automatically adjust
        weights inversely proportional to class frequencies in the input data
        as ``n_samples / (n_classes * np.bincount(y))``

        Note that these weights will be multiplied with sample_weight (passed
        through the fit method) if sample_weight is specified.

    verbose : int, default=0
        For the liblinear and lbfgs solvers set verbose to any positive
        number for verbosity.

    solver : {'lbfgs', 'liblinear', 'newton-cg', 'newton-cholesky', 'sag', 'saga'}, \
            default='lbfgs'
        Decides which solver to use.

    penalty : {'l1', 'l2', 'elasticnet'}, default='l2'
        Used to specify the norm used in the penalization. The 'newton-cg',
        'sag' and 'lbfgs' solvers support only l2 penalties. 'elasticnet' is
        only supported by the 'saga' solver.

    dual : bool, default=False
        Dual or primal formulation. Dual formulation is only implemented for
        l2 penalty with liblinear solver. Prefer dual=False when
        n_samples > n_features.

    intercept_scaling : float, default=1.
        Useful only when the solver 'liblinear' is used
        and self.fit_intercept is set to True. In this case, x becomes
        [x, self.intercept_scaling],
        i.e. a "synthetic" feature with constant value equals to
        intercept_scaling is appended to the instance vector.
        The intercept becomes intercept_scaling * synthetic feature weight
        Note! the synthetic feature weight is subject to l1/l2 regularization
        as all other features.
        To lessen the effect of regularization on synthetic feature weight
        (and therefore on the intercept) intercept_scaling has to be increased.

    multi_class : {'auto', 'ovr', 'multinomial'}, default='auto'
        If the option chosen is 'ovr', then a binary problem is fit for each
        label. For 'multinomial' the loss minimised is the multinomial loss fit
        across the entire probability distribution, *even when the data is
        binary*. 'multinomial' is unavailable when solver='liblinear'.

    random_state : int, RandomState instance, default=None
        Used when ``solver`` == 'sag', 'saga' or 'liblinear' to shuffle the
        data. See :term:`Glossary <random_state>` for details.

    max_squared_sum : float, default=None
        Maximum squared sum of X over samples. Used only in SAG solver.
        If None, it will be computed, going through all the samples.
        The value should be precomputed to speed up cross validation.

    sample_weight : array-like of shape(n_samples,), default=None
        Array of weights that are assigned to individual samples.
        If not provided, then each sample is given unit weight.

    l1_ratio : float, default=None
        The Elastic-Net mixing parameter, with ``0 <= l1_ratio <= 1``. Only
        used if ``penalty='elasticnet'``. Setting ``l1_ratio=0`` is equivalent
        to using ``penalty='l2'``, while setting ``l1_ratio=1`` is equivalent
        to using ``penalty='l1'``. For ``0 < l1_ratio <1``, the penalty is a
        combination of L1 and L2.

    Returns
    -------
    coefs : ndarray of shape (n_cs, n_features) or (n_cs, n_features + 1)
        List of coefficients for the Logistic Regression model. If
        fit_intercept is set to True then the second dimension will be
        n_features + 1, where the last item represents the intercept.

    Cs : ndarray
        Grid of Cs used for cross-validation.

    scores : ndarray of shape (n_cs,)
        Scores obtained for each Cs.

    n_iter : ndarray of shape(n_cs,)
        Actual number of iteration for each Cs.
    

## _log_reg_scoring_path#if:multi_class == "ovr" {lead}
The score method of Logistic Regression has a classes_ attribute.

## LogisticRegression._parameter_constraints#key:penalty {lead}
TODO(1.4): Remove "none" option

## LogisticRegression.fit {doc}

        Fit the model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target vector relative to X.

        sample_weight : array-like of shape (n_samples,) default=None
            Array of weights that are assigned to individual samples.
            If not provided, then each sample is given unit weight.

            .. versionadded:: 0.17
               *sample_weight* support to LogisticRegression.

        Returns
        -------
        self
            Fitted estimator.

        Notes
        -----
        The SAGA solver supports both float64 and float32 bit arrays.
        

## LogisticRegression.fit#if:self.penalty == "none" {lead}
TODO(1.4): Remove "none" option

## LogisticRegression.fit#if:self.penalty is None or self.penalty == "none"/if:self.C != 1.0 {trail}
default values

## LogisticRegression.fit#if:self.penalty is None or self.penalty == "none"/if:self.C != 1.0/call:warnings.warn {post}
Note that check for l1_ratio is done right above

## LogisticRegression.fit#if:multi_class == "multinomial"~1 {lead}
Hack so that we iterate only once for the multinomial case.

## LogisticRegression.fit#if:solver in ["sag", "saga"]~2 {lead}
The SAG solver releases the GIL so it's more efficient to use
threads for this solver.

## LogisticRegression.fit#if:solver in ["lbfgs", "newton-cg", "newton-cholesky"] and len(classes_) == 1 and effective_n_jobs(self.n_jobs) == 1 {lead}
TODO: Refactor this to avoid joblib parallelism entirely when doing binary
and multinomial multiclass classification and use joblib only for the
one-vs-rest multiclass case.

## LogisticRegression.fit#if:solver in ["lbfgs", "newton-cg", "newton-cholesky"] and len(classes_) == 1 and effective_n_jobs(self.n_jobs) == 1/assign:n_threads {lead}
In the future, we would like n_threads = _openmp_effective_n_threads()
For the time being, we just do

## LogisticRegression.predict_proba {doc}

        Probability estimates.

        The returned estimates for all classes are ordered by the
        label of classes.

        For a multi_class problem, if multi_class is set to be "multinomial"
        the softmax function is used to find the predicted probability of
        each class.
        Else use a one-vs-rest approach, i.e calculate the probability
        of each class assuming it to be positive using the logistic function.
        and normalize these values across all the classes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Vector to be scored, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        T : array-like of shape (n_samples, n_classes)
            Returns the probability of the sample for each class in the model,
            where classes are ordered as they are in ``self.classes_``.
        

## LogisticRegression.predict_proba#if:ovr/else/if:decision.ndim == 1/assign:decision_2d {lead}
Workaround for multi_class="multinomial" and binary outcomes
which requires softmax prediction with only a 1D decision.

## LogisticRegression.predict_log_proba {doc}

        Predict logarithm of probability estimates.

        The returned estimates for all classes are ordered by the
        label of classes.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Vector to be scored, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        Returns
        -------
        T : array-like of shape (n_samples, n_classes)
            Returns the log-probability of the sample for each class in the
            model, where classes are ordered as they are in ``self.classes_``.
        

## LogisticRegressionCV.fit {doc}
Fit the model according to the given training data.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vector, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target vector relative to X.

        sample_weight : array-like of shape (n_samples,) default=None
            Array of weights that are assigned to individual samples.
            If not provided, then each sample is given unit weight.

        Returns
        -------
        self : object
            Fitted LogisticRegressionCV estimator.
        

## LogisticRegressionCV.fit#assign:label_encoder {lead}
Encode for string labels

## LogisticRegressionCV.fit#assign:classes {lead}
The original class labels

## LogisticRegressionCV.fit#assign:cv {lead}
init cross-validation generator

## LogisticRegressionCV.fit#assign:n_classes {lead}
Use the label encoded classes

## LogisticRegressionCV.fit#if:n_classes == 2/assign:n_classes {lead}
OvR in case of binary problems is as good as fitting
the higher label

## LogisticRegressionCV.fit#if:multi_class == "multinomial"~1 {lead}
We need this hack to iterate only once over labels, in the case of
multi_class = multinomial, without changing the value of the labels.

## LogisticRegressionCV.fit#if:class_weight == "balanced" {lead}
compute the class weights for the entire dataset y

## LogisticRegressionCV.fit#if:self.solver in ["sag", "saga"] {lead}
The SAG solver releases the GIL so it's more efficient to use
threads for this solver.

## LogisticRegressionCV.fit#assign:coefs_paths, Cs, scores, n_iter_ {lead}
_log_reg_scoring_path will output different shapes depending on the
multi_class param, so we need to reshape the outputs accordingly.
Cs is of shape (n_classes . n_folds . n_l1_ratios, n_Cs) and all the
rows are equal, so we just take the first one.
After reshaping,
- scores is of shape (n_classes, n_folds, n_Cs . n_l1_ratios)
- coefs_paths is of shape
 (n_classes, n_folds, n_Cs . n_l1_ratios, n_features)
- n_iter is of shape
 (n_classes, n_folds, n_Cs . n_l1_ratios) or
 (1, n_folds, n_Cs . n_l1_ratios)

## LogisticRegressionCV.fit#if:multi_class == "multinomial"~2/assign:coefs_paths~2 {lead}
equiv to coefs_paths = np.moveaxis(coefs_paths, (0, 1, 2, 3),
                                                (1, 2, 0, 3))

## LogisticRegressionCV.fit#if:multi_class == "multinomial"~2/assign:scores {lead}
repeat same scores across all classes

## LogisticRegressionCV.fit#for:index, (cls, encoded_label) in enumerate( zip(iter_classes, iter_encoded_labels) )/if:multi_class == "ovr"/else/assign:scores {lead}
For multinomial, all scores are the same across classes

## LogisticRegressionCV.fit#for:index, (cls, encoded_label) in enumerate( zip(iter_classes, iter_encoded_labels) )/if:multi_class == "ovr"/else/assign:scores {post}
coefs_paths will keep its original shape because
logistic_regression_path expects it this way

## LogisticRegressionCV.fit#for:index, (cls, encoded_label) in enumerate( zip(iter_classes, iter_encoded_labels) )/if:self.refit/assign:best_index {lead}
best_index is between 0 and (n_Cs . n_l1_ratios - 1)
for example, with n_cs=2 and n_l1_ratios=3
the layout of scores is
[c1, c2, c1, c2, c1, c2]
  l1_1 ,  l1_2 ,  l1_3

## LogisticRegressionCV.fit#for:index, (cls, encoded_label) in enumerate( zip(iter_classes, iter_encoded_labels) )/if:self.refit/assign:w, _, _ {lead}
Note that y is label encoded and hence pos_class must be
the encoded label / None (for 'multinomial')

## LogisticRegressionCV.fit#for:index, (cls, encoded_label) in enumerate( zip(iter_classes, iter_encoded_labels) )/if:self.refit/else/assign:best_indices {lead}
Take the best scores across every fold and the average of
all coefficients corresponding to the best scores.

## LogisticRegressionCV.fit#if:self.l1_ratios is not None {lead}
if elasticnet was used, add the l1_ratios dimension to some
attributes

## LogisticRegressionCV.fit#if:self.l1_ratios is not None/for:cls, coefs_path in self.coefs_paths_.items() {lead}
with n_cs=2 and n_l1_ratios=3
the layout of scores is
[c1, c2, c1, c2, c1, c2]
  l1_1 ,  l1_2 ,  l1_3
To get a 2d array with the following layout
     l1_1, l1_2, l1_3
c1 [[ .  ,  .  ,  .  ],
c2  [ .  ,  .  ,  .  ]]
We need to first reshape and then transpose.
The same goes for the other arrays

## LogisticRegressionCV.score {doc}
Score using the `scoring` option on the given test data and labels.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Test samples.

        y : array-like of shape (n_samples,)
            True labels for X.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights.

        Returns
        -------
        score : float
            Score of self.predict(X) wrt. y.
        
