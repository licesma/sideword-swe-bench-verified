---
style: numpy
---

## <module> {doc}
Univariate features selection.

## <module> {lead}
Authors: V. Michel, B. Thirion, G. Varoquaux, A. Gramfort, E. Duchesnay.
         L. Buitinck, A. Joly
License: BSD 3 clause

## _clean_nans {doc}

    Fixes Issue #1240: NaNs can't be properly compared, so change them to the
    smallest value of scores's dtype. -inf seems to be unreliable.
    

## _clean_nans#assign:scores {lead}
XXX where should this function be called? fit? scoring functions
themselves?

## f_oneway {lead~1}
\#####################################################################
Scoring functions

## f_oneway {lead~2}
The following function is a rewriting of scipy.stats.f_oneway
Contrary to the scipy.stats.f_oneway implementation it does not
copy the data while keeping the inputs unchanged.

## f_oneway {doc}
Performs a 1-way ANOVA.

    The one-way ANOVA tests the null hypothesis that 2 or more groups have
    the same population mean. The test is applied to samples from two or
    more groups, possibly with differing sizes.

    Read more in the :ref:`User Guide <univariate_feature_selection>`.

    Parameters
    ----------
    *args : array_like, sparse matrices
        sample1, sample2... The sample measurements should be given as
        arguments.

    Returns
    -------
    F-value : float
        The computed F-value of the test.
    p-value : float
        The associated p-value from the F-distribution.

    Notes
    -----
    The ANOVA test has important assumptions that must be satisfied in order
    for the associated p-value to be valid.

    1. The samples are independent
    2. Each sample is from a normally distributed population
    3. The population standard deviations of the groups are all equal. This
       property is known as homoscedasticity.

    If these assumptions are not true for a given set of data, it may still be
    possible to use the Kruskal-Wallis H-test (`scipy.stats.kruskal`_) although
    with some loss of power.

    The algorithm is from Heiman[2], pp.394-7.

    See ``scipy.stats.f_oneway`` that should give the same results while
    being less efficient.

    References
    ----------

    .. [1] Lowry, Richard.  "Concepts and Applications of Inferential
           Statistics". Chapter 14.
           http://faculty.vassar.edu/lowry/ch14pt1.html

    .. [2] Heiman, G.W.  Research Methods in Statistics. 2002.

    

## f_oneway#assign:f~2 {lead}
flatten matrix to vector in sparse case

## f_classif {doc}
Compute the ANOVA F-value for the provided sample.

    Read more in the :ref:`User Guide <univariate_feature_selection>`.

    Parameters
    ----------
    X : {array-like, sparse matrix} shape = [n_samples, n_features]
        The set of regressors that will be tested sequentially.

    y : array of shape(n_samples)
        The data matrix.

    Returns
    -------
    F : array, shape = [n_features,]
        The set of F values.

    pval : array, shape = [n_features,]
        The set of p-values.

    See also
    --------
    chi2: Chi-squared stats of non-negative features for classification tasks.
    f_regression: F-value between label/feature for regression tasks.
    

## _chisquare {doc}
Fast replacement for scipy.stats.chisquare.

    Version from https://github.com/scipy/scipy/pull/2525 with additional
    optimizations.
    

## _chisquare#assign:chisq~1 {lead}
Reuse f_obs for chi-squared statistics

## chi2 {doc}
Compute chi-squared stats between each non-negative feature and class.

    This score can be used to select the n_features features with the
    highest values for the test chi-squared statistic from X, which must
    contain only non-negative features such as booleans or frequencies
    (e.g., term counts in document classification), relative to the classes.

    Recall that the chi-square test measures dependence between stochastic
    variables, so using this function "weeds out" the features that are the
    most likely to be independent of class and therefore irrelevant for
    classification.

    Read more in the :ref:`User Guide <univariate_feature_selection>`.

    Parameters
    ----------
    X : {array-like, sparse matrix}, shape = (n_samples, n_features_in)
        Sample vectors.

    y : array-like, shape = (n_samples,)
        Target vector (class labels).

    Returns
    -------
    chi2 : array, shape = (n_features,)
        chi2 statistics of each feature.
    pval : array, shape = (n_features,)
        p-values of each feature.

    Notes
    -----
    Complexity of this algorithm is O(n_classes * n_features).

    See also
    --------
    f_classif: ANOVA F-value between label/feature for classification tasks.
    f_regression: F-value between label/feature for regression tasks.
    

## chi2#assign:X {lead}
XXX: we might want to do some of the following in logspace instead for
numerical stability.

## chi2#assign:observed/arg:Y.T {trail}
n_classes * n_features

## f_regression {doc}
Univariate linear regression tests.

    Linear model for testing the individual effect of each of many regressors.
    This is a scoring function to be used in a feature selection procedure, not
    a free standing feature selection procedure.

    This is done in 2 steps:

    1. The correlation between each regressor and the target is computed,
       that is, ((X[:, i] - mean(X[:, i])) * (y - mean_y)) / (std(X[:, i]) *
       std(y)).
    2. It is converted to an F score then to a p-value.

    For more on usage see the :ref:`User Guide <univariate_feature_selection>`.

    Parameters
    ----------
    X : {array-like, sparse matrix}  shape = (n_samples, n_features)
        The set of regressors that will be tested sequentially.

    y : array of shape(n_samples).
        The data matrix

    center : True, bool,
        If true, X and y will be centered.

    Returns
    -------
    F : array, shape=(n_features,)
        F values of features.

    pval : array, shape=(n_features,)
        p-values of F-scores.


    See also
    --------
    mutual_info_regression: Mutual information for a continuous target.
    f_classif: ANOVA F-value between label/feature for classification tasks.
    chi2: Chi-squared stats of non-negative features for classification tasks.
    SelectKBest: Select features based on the k highest scores.
    SelectFpr: Select features based on a false positive rate test.
    SelectFdr: Select features based on an estimated false discovery rate.
    SelectFwe: Select features based on family-wise error rate.
    SelectPercentile: Select features based on percentile of the highest
        scores.
    

## f_regression#if:center {lead}
compute centered values
note that E[(x - mean(x))*(y - mean(y))] = E[x*(y - mean(y))], so we
need not center X

## f_regression#if:center/assign:X_norms {lead}
compute the scaled standard deviations via moments

## f_regression#assign:corr~1 {lead}
compute the correlation

## f_regression#assign:degrees_of_freedom {lead}
convert to p-value

## _BaseFilter {lead}
\#####################################################################
Base classes

## _BaseFilter {doc}
Initialize the univariate feature selection.

    Parameters
    ----------
    score_func : callable
        Function taking two arrays X and y, and returning a pair of arrays
        (scores, pvalues) or a single array with scores.
    

## _BaseFilter.fit {doc}
Run score function on (X, y) and get the appropriate features.

        Parameters
        ----------
        X : array-like, shape = [n_samples, n_features]
            The training input samples.

        y : array-like, shape = [n_samples]
            The target values (class labels in classification, real numbers in
            regression).

        Returns
        -------
        self : object
        

## SelectPercentile {lead}
\#####################################################################
Specific filters
\#####################################################################

## SelectPercentile._get_support_mask#if:self.percentile == 100 {lead}
Cater for NaNs

## SelectKBest._get_support_mask#if:self.k == 'all'/else/assign:mask[np.argsort(scores, kind="mergesort")[-self.k:]] {lead}
Request a stable sort. Mergesort takes more memory (~40MB per
megafeature on x86-64).

## GenericUnivariateSelect {lead~1}
\#####################################################################
Generic filter
\#####################################################################

## GenericUnivariateSelect {lead~2}
TODO this class should fit on either p-values or scores,
depending on the mode.

## GenericUnivariateSelect._make_selector#assign:possible_params {lead}
Now perform some acrobatics to set the right named parameter in
the selector
