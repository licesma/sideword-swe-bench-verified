---
style: numpy
---

## _yield_non_meta_checks#yield~10 {lead}
Check that all estimator yield informative messages when
trained on empty datasets

## _yield_non_meta_checks#if:name not in CROSS_DECOMPOSITION + ['SpectralEmbedding']/yield {lead}
SpectralEmbedding is non-deterministic,
see issue #4236
cross-decomposition's "transform" returns X and Y

## _yield_non_meta_checks#if:name not in ALLOW_NAN/yield {lead}
Test that all estimators check their input for NaN's and infs

## _yield_non_meta_checks#yield~13 {lead}
Test that estimators can be pickled, and once pickled
give the same answer as before.

## _yield_classifier_checks#yield~1 {lead}
test classifiers can handle non-array data

## _yield_classifier_checks#yield~2 {lead}
test classifiers trained on a single label always return this label

## _yield_classifier_checks#yield~5 {lead}
basic consistency testing

## _yield_classifier_checks#yield~7 {post~1}
TODO some complication with -1 label

## _yield_classifier_checks#yield~7 {post~2}
We don't raise a warning in these classifiers, as
the column y interface is used by the forests.

## _yield_classifier_checks#yield~11 {lead}
test if predict_proba is a monotonic transformation of decision_function

## check_supervised_y_no_nan#assign:estimator {lead}
Checks that the Estimator targets are not NaN.

## _yield_regressor_checks#yield~1 {lead}
TODO: test with intercept
TODO: test with multiple responses
basic testing

## _yield_regressor_checks#if:name != 'CCA'/yield {lead}
check that the regressor handles int input

## _yield_regressor_checks#if:name != "GaussianProcessRegressor"/yield {lead}
test if NotFittedError is raised

## _yield_transformer_checks#if:name not in ['AdditiveChi2Sampler', 'Binarizer', 'Normalizer', 'PLSCanonical', 'PLSRegression', 'CCA', 'PLSSVD'] {lead}
All transformers should either deal with sparse data or raise an
exception with type TypeError and an intelligible error message

## _yield_transformer_checks#if:name not in ['AdditiveChi2Sampler', 'Binarizer', 'FunctionTransformer', 'Normalizer'] {lead}
these don't actually fit the data, so don't raise errors

## _yield_transformer_checks#if:name not in ['AdditiveChi2Sampler', 'Binarizer', 'FunctionTransformer', 'Normalizer']/yield~1 {lead}
basic tests

## _yield_transformer_checks#assign:external_solver {lead}
Dependent on external solvers and hence accessing the iter
param is non-trivial.

## _yield_clustering_checks#if:name not in ('WardAgglomeration', "FeatureAgglomeration")/yield~1 {lead}
this is clustering on the features
let's not test that here.

## _yield_outliers_checks#if:hasattr(estimator, 'fit_predict') {lead}
checks for outlier detectors that have a fit_predict method

## _yield_outliers_checks#if:hasattr(estimator, 'predict') {lead}
checks for estimators that can be used on a test set

## _yield_outliers_checks#if:hasattr(estimator, 'predict')/yield~3 {lead}
test outlier detectors can handle non-array data

## _yield_outliers_checks#if:hasattr(estimator, 'predict')/yield~4 {lead}
test if NotFittedError is raised

## check_estimator {doc}
Check if estimator adheres to scikit-learn conventions.

    This estimator will run an extensive test-suite for input validation,
    shapes, etc.
    Additional tests for classifiers, regressors, clustering or transformers
    will be run if the Estimator class inherits from the corresponding mixin
    from sklearn.base.

    This test can be applied to classes or instances.
    Classes currently have some additional tests that related to construction,
    while passing instances allows the testing of multiple options.

    Parameters
    ----------
    estimator : estimator object or class
        Estimator to check. Estimator is a class object or instance.

    

## check_estimator#if:isinstance(Estimator, type)/assign:name {lead}
got a class

## check_estimator#if:isinstance(Estimator, type)/else/assign:estimator {lead}
got an instance

## check_estimator#for:check in _yield_all_checks(name, estimator)/try/except:SkipTest/call:warnings.warn {lead}
the only SkipTest thrown currently results from not
being able to import pandas.

## set_checking_parameters#assign:params {lead}
set parameters to speed up some estimators and
avoid deprecated behaviour

## set_checking_parameters#if:"max_iter" in params/if:estimator.__class__.__name__ in ['LinearSVR', 'LinearSVC'] {lead}
LinearSVR, LinearSVC

## set_checking_parameters#if:"max_iter" in params/if:estimator.__class__.__name__ == 'NMF' {lead}
NMF

## set_checking_parameters#if:"max_iter" in params/if:estimator.__class__.__name__ in ['MLPClassifier', 'MLPRegressor'] {lead}
MLP

## set_checking_parameters#if:"n_resampling" in params/call:estimator.set_params {lead}
randomized lasso

## set_checking_parameters#if:"n_estimators" in params/if:estimator.n_estimators == 'warn' {lead}
especially gradient boosting with default 100
FIXME: The default number of trees was changed and is set to 'warn'
for some of the ensemble methods. We need to catch this case to avoid
an error during the comparison. To be reverted in 0.22.

## set_checking_parameters#if:"max_trials" in params/call:estimator.set_params {lead}
RANSAC

## set_checking_parameters#if:"n_init" in params/call:estimator.set_params {lead}
K-Means

## set_checking_parameters#if:"decision_function_shape" in params/call:estimator.set_params {lead}
SVC

## set_checking_parameters#if:estimator.__class__.__name__ == "SelectFdr"/call:estimator.set_params {lead}
be tolerant of noisy datasets (not actually speed)

## set_checking_parameters#if:estimator.__class__.__name__ == "IsolationForest"/call:estimator.set_params {lead}
XXX to be removed in 0.22.
this is used because the old IsolationForest does not
respect the outlier detection API and thus and does not
pass the outlier detection common tests.

## set_checking_parameters#if:isinstance(estimator, BaseRandomProjection)/call:estimator.set_params {lead}
Due to the jl lemma and often very few samples, the number
of components of the random matrix projection will be probably
greater than the number of features.
So we impose a smaller number (avoid "auto" mode)

## set_checking_parameters#if:isinstance(estimator, SelectKBest)/call:estimator.set_params {lead}
SelectKBest has a default of k=10
which is more feature than we have in most case.

## NotAnArray {doc}
An object that is convertible to an array

    Parameters
    ----------
    data : array_like
        The data.
    

## _is_pairwise {doc}
Returns True if estimator has a _pairwise attribute set to True.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if _pairwise is set to True and False otherwise.
    

## _is_pairwise_metric {doc}
Returns True if estimator accepts pairwise metric.

    Parameters
    ----------
    estimator : object
        Estimator object to test.

    Returns
    -------
    out : bool
        True if _pairwise is set to True and False otherwise.
    

## _generate_sparse_matrix {doc}
Generate sparse matrices with {32,64}bit indices of diverse format

        Parameters
        ----------
        X_csr: CSR Matrix
            Input matrix in CSR format

        Returns
        -------
        out: iter(Matrices)
            In format['dok', 'lil', 'dia', 'bsr', 'csr', 'csc', 'coo',
             'coo_64', 'csc_64', 'csr_64']
    

## _generate_sparse_matrix#assign:X_coo {lead}
Generate large indices matrix only if its supported by scipy

## check_estimator_sparse_data#with:ignore_warnings(category=DeprecationWarning) {lead}
catch deprecation warnings

## check_estimator_sparse_data#for:matrix_format, X in _generate_sparse_matrix(X_csr)/with:ignore_warnings(category=(DeprecationWarning, FutureWarning)) {lead}
catch deprecation warnings

## check_estimator_sparse_data#for:matrix_format, X in _generate_sparse_matrix(X_csr)/try {lead}
fit and predict

## check_sample_weights_pandas_series#assign:estimator {lead}
check that estimators will accept a 'sample_weight' parameter of
type pandas.Series in the 'fit' function.

## check_sample_weights_list#if:has_fit_parameter(estimator_orig, "sample_weight") {lead}
check that estimators will accept a 'sample_weight' parameter of
type list in the 'fit' function.

## check_sample_weights_list#if:has_fit_parameter(estimator_orig, "sample_weight")/call:estimator.fit {lead}
Test that estimators don't raise any exception

## check_sample_weights_invariance#if:has_fit_parameter(estimator_orig, "sample_weight") and not (hasattr(estimator_orig, "_pairwise") and estimator_orig._pairwise) {lead}
check that the estimators yield same results for
unit weights and no weights

## check_sample_weights_invariance#param:name {post}
We skip pairwise because the data is not pairwise

## check_dtype_object#assign:rng {lead}
check that estimators treat dtype object as numeric if possible

## check_dtype_object#if:name not in SUPPORT_STRING/else/call:estimator.fit {lead}
Estimators supporting string will not call np.asarray to convert the
data to numeric and therefore, the error will not be raised.
Checking for each element dtype in the input array will be costly.
Refer to #11401 for full discussion.

## check_complex_data#assign:X~1 {lead}
check that estimators raise an exception on providing complex data

## check_dict_unchanged#if:name in ['SpectralCoclustering'] {lead}
this estimator raises
ValueError: Found array with 0 feature(s) (shape=(23, 0))
while a minimum of 1 is required.
error

## check_dont_overwrite_parameters#if:hasattr(estimator_orig.__init__, "deprecated_original") {lead}
check that fit method only changes or sets private attributes

## check_dont_overwrite_parameters#if:hasattr(estimator_orig.__init__, "deprecated_original")/return {lead}
to not check deprecated classes

## check_dont_overwrite_parameters#assert:not attrs_added_by_fit {lead}
check that fit doesn't add any public attribute

## check_dont_overwrite_parameters#assign:attrs_changed_by_fit {lead}
check that fit doesn't change any public attribute

## check_fit2d_predict1d#assign:rnd {lead}
check by fitting a 2d array and predicting with a 1d array

## _apply_on_subsets#assign:result_full {lead}
apply function on the whole set and on mini batches

## _apply_on_subsets#if:type(result_full) == tuple {lead}
func can output tuple (e.g. score_samples)

## check_methods_subset_invariance#assign:rnd {lead}
check that method gives invariant results if applied
on mini bathes or the whole set

## check_methods_subset_invariance#for:method in ["predict", "transform", "decision_function", "score_samples", "predict_proba"]/if:(name, method) in [('SVC', 'decision_function'), ('SparsePCA', 'transform'), ('MiniBatchSparsePCA', 'transform'), ('BernoulliRBM', 'score_samples')] {lead}
TODO remove cases when corrected

## check_fit2d_1sample#assign:rnd {lead}
Check that fitting a 2d array with only one sample either works or
returns an informative message. The error message should either mention
the number of samples or the number of classes.

## check_fit2d_1feature#assign:rnd {lead}
check fitting a 2d array with only 1 feature either works or returns
informative message

## check_fit2d_1feature#if:name == 'RandomizedLogisticRegression' {lead}
ensure two labels in subsample for RandomizedLogisticRegression

## check_fit2d_1feature#if:name == 'RANSACRegressor' {lead}
ensure non skipped trials for RANSACRegressor

## check_fit1d#assign:rnd {lead}
check fitting 1d X array raises a ValueError

## check_transformer_data_not_an_array#assign:X~2 {lead}
We need to make sure that we have non negative data, for things
like NMF

## _check_transformer#if:name in ('CCA', 'LocallyLinearEmbedding', 'KernelPCA') and _IS_32BIT/assign:msg {lead}
Those transformers yield non-deterministic output when executed on
a 32bit Python. The same transformers are stable on 64bit Python.
FIXME: try to isolate a minimalistic reproduction case only depending
on numpy & scipy and/or maybe generate a test dataset that does not
cause such unstable behaviors.

## _check_transformer#if:name in CROSS_DECOMPOSITION {lead}
fit

## _check_transformer#assign:transformer_clone {lead}
fit_transform method should work on non fitted estimator

## _check_transformer#if:isinstance(X_pred, tuple)/else/call:assert_equal {lead}
check for consistent n_samples

## _check_transformer#if:hasattr(transformer, 'transform')/if:hasattr(X, 'T') {lead}
raises error on malformed input for transform

## _check_transformer#if:hasattr(transformer, 'transform')/if:hasattr(X, 'T')/with:assert_raises(ValueError, msg="The transformer {} does " "not raise an error when the number of " "features in transform is different from" " the number of features in " "fit.".format(name)) {lead}
If it's not an array, it does not have a 'T' property

## check_pipeline_consistency#if:name in ('CCA', 'LocallyLinearEmbedding', 'KernelPCA') and _IS_32BIT/assign:msg {lead}
Those transformers yield non-deterministic output when executed on
a 32bit Python. The same transformers are stable on 64bit Python.
FIXME: try to isolate a minimalistic reproduction case only depending
scipy and/or maybe generate a test dataset that does not
cause such unstable behaviors.

## check_pipeline_consistency#assign:X, y {lead}
check that make_pipeline(est) gives same score as est

## check_fit_score_takes_y#assign:rnd {lead}
check that all estimators accept an optional y
in fit and score so they can be used in pipelines

## check_fit_score_takes_y#for:func_name in funcs/if:func is not None/if:args[0] == "self"/assign:args {lead}
if_delegate_has_method makes methods into functions
with an explicit "self", so need to shift arguments

## check_estimators_empty_data_messages#with:assert_raises(ValueError, msg="The estimator {} does not" " raise an error when an empty data is used " "to train. Perhaps use " "check_array in train.".format(name)) {lead}
The precise message can change depending on whether X or y is
validated first. Let us test the type of exception only:

## check_estimators_empty_data_messages#assign:y {lead}
the following y should be accepted by both classifiers and regressors
and ignored by unsupervised models

## check_estimators_nan_inf#assign:rnd {lead}
Checks that Estimator X's do not contain NaN or inf.

## check_estimators_nan_inf#for:X_train in [X_train_nan, X_train_inf]/with:ignore_warnings(category=(DeprecationWarning, FutureWarning)) {lead}
catch deprecation warnings

## check_estimators_nan_inf#for:X_train in [X_train_nan, X_train_inf]/with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/try {lead}
try to fit

## check_estimators_nan_inf#for:X_train in [X_train_nan, X_train_inf]/with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/call:estimator.fit {lead}
actually fit

## check_estimators_nan_inf#for:X_train in [X_train_nan, X_train_inf]/with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/if:hasattr(estimator, "predict") {lead}
predict

## check_estimators_nan_inf#for:X_train in [X_train_nan, X_train_inf]/with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/if:hasattr(estimator, "transform") {lead}
transform

## check_estimators_pickle {doc}
Test that we can pickle all estimators

## check_estimators_pickle#assign:X~1 {lead}
some estimators can't do features less than 0

## check_estimators_pickle#if:name in ALLOW_NAN {lead}
include NaN values when the estimator should deal with them

## check_estimators_pickle#if:name in ALLOW_NAN/assign:rng {lead}
set randomly 10 elements to np.nan

## check_estimators_pickle#assign:y {lead}
some estimators only take multioutputs

## check_estimators_pickle#assign:pickled_estimator {lead}
pickle and unpickle!

## check_estimators_partial_fit_n_features#if:not hasattr(estimator_orig, 'partial_fit') {lead}
check if number of features changes between calls to partial_fit.

## check_clustering#if:hasattr(clusterer, "n_clusters") {lead}
catch deprecation and neighbors warnings

## check_clustering#call:clusterer.fit~1 {lead}
fit

## check_clustering#call:clusterer.fit~2 {lead}
with lists

## check_clustering#if:name == 'SpectralClustering' {lead}
fit another time with ``fit_predict`` and compare results

## check_clustering#if:name == 'SpectralClustering'/return {lead}
there is no way to make Spectral clustering deterministic :(

## check_clustering#call:assert_in~1 {lead}
fit_predict(X) and labels_ should be of type int

## check_clustering#assign:labels {lead}
Add noise to X to test the possible values of the labels

## check_clustering#assign:labels_sorted {lead}
There should be at least one sample in every cluster. Equivalently
labels_ should contain all the consecutive values between its
min and its max.

## check_clustering#assert:labels_sorted[0] in [0, -1] {lead}
Labels are expected to start at 0 (no noise) or -1 (if noise)

## check_clustering#if:hasattr(clusterer, 'n_clusters') {lead}
Labels should be less than n_clusters - 1

## check_clustering#if:hasattr(clusterer, 'n_clusters') {post}
else labels should be less than max(labels_) which is necessarily true

## check_clusterer_compute_labels_predict {doc}
Check that predict is invariant of compute_labels

## check_clusterer_compute_labels_predict#if:hasattr(clusterer, "compute_labels")/if:hasattr(clusterer, "random_state") {lead}
MiniBatchKMeans

## check_classifiers_one_label#with:ignore_warnings(category=(DeprecationWarning, FutureWarning)) {lead}
catch deprecation warnings

## check_classifiers_one_label#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/try~1 {lead}
try to fit

## check_classifiers_one_label#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/try~2 {lead}
predict

## check_classifiers_train#decorator:ignore_warnings {trail}
Warnings are raised by decision function

## check_classifiers_train#assign:y_b {lead}
generate binary problem from multi-class one

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/with:assert_raises(ValueError, msg="The classifier {} does not" " raise an error when incorrect/malformed input " "data for fit is passed. The number of training " "examples is not the same as the number of labels." " Perhaps use check_X_y in fit.".format(name)) {lead}
raises error on malformed input for fit

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/call:classifier.fit~1 {lead}
fit

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/call:classifier.fit~2 {lead}
with lists

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:name not in ['BernoulliNB', 'MultinomialNB', 'ComplementNB'] {lead}
training set performance

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:_is_pairwise(classifier) {lead}
raises error on malformed input for predict

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "decision_function")/try/assign:decision {lead}
decision_function agrees with predict

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "decision_function")/try/if:n_classes == 2/call:assert_array_equal/arg:dec_pred {post}
1on1 of LibSVM works differently

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "decision_function")/try/if:_is_pairwise(classifier) {lead}
raises error on malformed input for decision_function

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "predict_proba")/assign:y_prob {lead}
predict_proba agrees with predict

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "predict_proba")/call:assert_allclose {lead}
check that probas for all classes sum to one

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "predict_proba")/if:_is_pairwise(classifier_orig) {lead}
raises error on malformed input for predict_proba

## check_classifiers_train#for:(X, y) in [(X_m, y_m), (X_b, y_b)]/if:hasattr(classifier, "predict_proba")/if:hasattr(classifier, "predict_log_proba")/assign:y_log_prob {lead}
predict_log_proba is a transformation of predict_proba

## check_outliers_train#call:estimator.fit~1 {lead}
fit

## check_outliers_train#call:estimator.fit~2 {lead}
with lists

## check_outliers_train#call:assert_raises~1 {lead}
raises error on malformed input for predict

## check_outliers_train#assign:decision~2 {lead}
decision_function agrees with predict

## check_outliers_train#call:assert_raises~2 {lead}
raises error on malformed input for decision_function

## check_outliers_train#assign:y_scores {lead}
decision_function is a translation of score_samples

## check_outliers_train#call:assert_raises~3 {lead}
raises error on malformed input for score_samples

## check_outliers_train#if:hasattr(estimator, 'contamination') and not hasattr(estimator, 'novelty') {lead}
contamination parameter (not for OneClassSVM which has the nu parameter)

## check_outliers_train#if:hasattr(estimator, 'contamination') and not hasattr(estimator, 'novelty')/assign:contamination {lead}
proportion of outliers equal to contamination parameter when not
set to 'auto'. This is true for the training set and cannot thus be
checked as follows for estimators with a novelty parameter such as
LocalOutlierFactor (tested in check_outliers_fit_predict)

## check_outliers_train#if:hasattr(estimator, 'contamination') and not hasattr(estimator, 'novelty')/for:contamination in [-0.5, 2.3] {lead}
raises error when contamination is a scalar and not in [0,1]

## check_estimators_fit_returns_self {doc}
Check if self is returned when calling fit

## check_estimators_fit_returns_self#assign:X~1 {lead}
some want non-negative input

## check_estimators_unfitted {doc}
Check that predict raises an exception in an unfitted estimator.

    Unfitted estimators should raise either AttributeError or ValueError.
    The specific exception type NotFittedError inherits from both and can
    therefore be adequately raised for that purpose.
    

## check_estimators_unfitted#assign:X, y {lead}
Common test for Regressors, Classifiers and Outlier detection estimators

## check_supervised_y_2d#if:"MultiTask" in name/return {lead}
These only work on 2d, so this test makes no sense

## check_supervised_y_2d#call:estimator.fit {lead}
fit

## check_supervised_y_2d#with:warnings.catch_warnings(record=True) {lead}
Check that when a 2D y is given, a DataConversionWarning is
raised

## check_supervised_y_2d#if:name not in MULTI_OUTPUT/call:assert_greater {lead}
check that we warned if we don't support multi-output

## check_classifiers_predictions#if:name != "ComplementNB" {lead}
training set performance

## check_classifiers_predictions#if:name != "ComplementNB"/call:assert_array_equal {lead}
This is a pathological data set for ComplementNB.
For some specific cases 'ComplementNB' predicts less classes
than expected

## check_classifiers_classes#assign:X_multiclass~2 {lead}
We need to make sure that we have non negative data, for things
like NMF

## check_regressors_int#assign:regressor_1 {lead}
separate estimators to control random seeds

## check_regressors_int#call:regressor_1.fit {lead}
fit

## check_regressors_train#assign:y~1/arg:y.reshape(-1, 1)/arg:-1 {trail}
X is already scaled

## check_regressors_train#if:not hasattr(regressor, 'alphas') and hasattr(regressor, 'alpha')/assign:regressor.alpha {lead}
linear regressors need to set alpha, but not generalized CV ones

## check_regressors_train#with:assert_raises(ValueError, msg="The classifier {} does not" " raise an error when incorrect/malformed input " "data for fit is passed. The number of training " "examples is not the same as the number of " "labels. Perhaps use check_X_y in fit.".format(name)) {lead}
raises error on malformed input for fit

## check_regressors_train#call:set_random_state {lead}
fit

## check_regressors_train#if:name not in ('PLSCanonical', 'CCA', 'RANSACRegressor') {lead}
TODO: find out why PLS and CCA fail. RANSAC is random
and furthermore assumes the presence of outliers, hence
skipped

## check_regressors_no_decision_function#assign:rng {lead}
checks whether regressors have decision_function or predict_proba

## check_regressors_no_decision_function#if:hasattr(regressor, "n_components")/assign:regressor.n_components {lead}
FIXME CCA, PLS is not robust to rank 1 effects

## check_regressors_no_decision_function#for:func_name in funcs/if:func is None/continue {lead}
doesn't have function

## check_regressors_no_decision_function#for:func_name in funcs/assign:msg {lead}
has function. Should raise deprecation warning

## check_class_weight_classifiers#if:name == "NuSVC"/raise:SkipTest {lead}
the sparse version has a parameter that doesn't do anything

## check_class_weight_classifiers#if:name.endswith("NB")/raise:SkipTest {lead}
NaiveBayes classifiers have a somewhat different interface.
FIXME SOON!

## check_class_weight_classifiers#for:n_centers in [2, 3]/assign:X, y {lead}
create a very noisy dataset

## check_class_weight_classifiers#for:n_centers in [2, 3]/if:_is_pairwise(classifier_orig) {lead}
can't use gram_if_pairwise() here, setting up gram matrix manually

## check_class_weight_classifiers#for:n_centers in [2, 3]/call:assert_greater {lead}
XXX: Generally can use 0.89 here. On Windows, LinearSVC gets
     0.88 (Issue #9111)

## check_class_weight_balanced_linear_classifier {doc}
Test class weights with non-contiguous class labels.

## check_class_weight_balanced_linear_classifier#assign:X {lead}
this is run on classes, not instances, though this should be changed

## check_class_weight_balanced_linear_classifier#if:hasattr(classifier, "n_iter")/call:classifier.set_params {lead}
This is a very small dataset, default n_iter are likely to prevent
convergence

## check_class_weight_balanced_linear_classifier#call:classifier.set_params~1 {lead}
Let the model compute the class frequencies

## check_class_weight_balanced_linear_classifier#assign:n_samples {lead}
Count each label occurrence to reweight manually

## check_estimators_overwrite_params#assign:X~1 {lead}
some want non-negative input

## check_estimators_overwrite_params#assign:params {lead}
Make a physical copy of the original estimator parameters before fitting.

## check_estimators_overwrite_params#call:estimator.fit {lead}
Fit the model

## check_estimators_overwrite_params#assign:new_params {lead}
Compare the state of the model parameters with the original parameters

## check_estimators_overwrite_params#for:param_name, original_value in original_params.items()/call:assert_equal {lead}
We should never change or mutate the internal state of input
parameters by default. To check this we use the joblib.hash function
that introspects recursively any subobjects to compute a checksum.
The only exception to this rule of immutable constructor parameters
is possible RandomState instance but in this check we explicitly
fixed the random_state params recursively to be integer seeds.

## check_no_attributes_set_in_init {doc}
Check setting during init. 

## check_no_attributes_set_in_init#if:IS_PYPY/for:key in ['obj'] {lead}
__init__ signature has additional objects in PyPy

## check_no_attributes_set_in_init#assign:invalid_attr~1 {lead}
Test for no setting apart from parameters during init

## check_no_attributes_set_in_init#assign:invalid_attr~2 {lead}
Ensure that each parameter is set in init

## check_sparsify_coefficients#call:est.sparsify {lead}
test sparsify with dense inputs

## check_sparsify_coefficients#assign:est~2 {lead}
pickle and unpickle with sparse coef_

## check_estimators_data_not_an_array#assign:estimator_1 {lead}
separate estimators to control random seeds

## check_estimators_data_not_an_array#call:estimator_1.fit {lead}
fit

## check_parameters_default_constructible#assign:classifier {lead}
this check works on classes, not instances

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning)) {lead}
test default-constructibility
get rid of deprecation warnings

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/call:clone {lead}
test cloning

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/call:repr {lead}
test __repr__

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/assert:estimator.set_params() is estimator {lead}
test that set_params returns self

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/assign:init {lead~1}
test if init does nothing but set parameters
this is important for grid_search etc.
We get the default parameters from init and then
compare these against the actual values of the attributes.

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/assign:init {lead~2}
this comes from getattr. Gets rid of deprecation decorator.

## check_parameters_default_constructible.param_filter {doc}
Identify hyper parameters of an estimator

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/try/except:(TypeError, ValueError)/return {lead}
init is not a python function.
true for mixins

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/if:name in META_ESTIMATORS~2/assign:init_params {lead}
they can need a non-default argument

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/for:init_param in init_params/if:init_param.name not in params.keys()/assert:init_param.default is None {lead}
deprecated parameter, not in get_params

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/for:init_param in init_params/if:issubclass(Estimator, BaseSGD) and init_param.name in ['tol', 'max_iter']/continue {lead}
To remove in 0.21, when they get their future default values

## check_parameters_default_constructible#with:ignore_warnings(category=(DeprecationWarning, FutureWarning))/for:init_param in init_params/if:isinstance(param_value, np.ndarray)/else/if:is_scalar_nan(param_value)/assert:param_value is init_param.default {lead}
Allows to set default parameters to np.nan

## multioutput_estimator_convert_y_2d#if:"MultiTask" in estimator.__class__.__name__ {lead}
Estimators in mono_output_task_error raise ValueError if y is of 1-D
Convert into a 2-D y for those estimators.

## check_non_transformer_estimators_n_iter#param:name {post}
Test that estimators that are not transformers with a parameter
max_iter, return the attribute of n_iter_ at least 1.

## check_non_transformer_estimators_n_iter#assign:not_run_check_n_iter~1 {lead}
These models are dependent on external solvers like
libsvm and accessing the iter parameter is non-trivial.

## check_non_transformer_estimators_n_iter#assign:not_run_check_n_iter~2 {lead}
Tested in test_transformer_n_iter

## check_non_transformer_estimators_n_iter#if:name == 'LassoLars' {lead}
LassoLars stops early for the default alpha=1.0 the iris dataset.

## check_transformer_n_iter#assign:estimator {lead}
Test that transformers with a parameter max_iter, return the
attribute of n_iter_ at least 1.

## check_transformer_n_iter#if:hasattr(estimator, "max_iter")/if:name in CROSS_DECOMPOSITION~1/assign:X {lead}
Check using default data

## check_transformer_n_iter#if:hasattr(estimator, "max_iter")/if:name in CROSS_DECOMPOSITION~2 {lead}
These return a n_iter per component.

## check_get_params_invariance#assign:e {lead}
Checks if get_params(deep=False) is a subset of get_params(deep=True)

## check_set_params#assign:estimator {lead}
Check that get_params() returns the same thing
before and after set_params() with some fuzz

## check_set_params#assign:test_values {lead}
some fuzz values

## check_set_params#for:param_name in orig_params.keys()/for:value in test_values/try/except:(TypeError, ValueError)/call:warnings.warn {lead}
Exception occurred, possibly parameter validation

## check_classifiers_regression_target#param:name {post}
Check if classifier throws an exception when fed regression targets

## check_decision_proba_consistency#param:name {post}
Check whether an estimator having both decision_function and
predict_proba methods has outputs with perfect rank correlation.

## check_outliers_fit_predict#param:name {post}
Check fit_predict for outlier detectors.

## check_outliers_fit_predict#if:hasattr(estimator, 'predict') {lead}
check fit_predict = fit.predict when the estimator has both a predict and
a fit_predict method. recall that it is already assumed here that the
estimator has a fit_predict method

## check_outliers_fit_predict#if:hasattr(estimator, "contamination")/assign:contamination {lead}
proportion of outliers equal to contamination parameter when not
set to 'auto'

## check_outliers_fit_predict#if:hasattr(estimator, "contamination")/for:contamination in [-0.5, 2.3] {lead}
raises error when contamination is a scalar and not in [0,1]

## check_fit_idempotent#param:name {post}
Check that est.fit(X) is the same as est.fit(X).fit(X). Ideally we would
check that the estimated parameters during training (e.g. coefs_) are
the same, but having a universal comparison function for those
attributes is difficult and full of edge cases. So instead we check that
predict(), predict_proba(), decision_function() and transform() return
the same results.

## check_fit_idempotent#call:estimator.fit~1 {lead}
Fit for the first time

## check_fit_idempotent#call:estimator.fit~2 {lead}
Fit again
