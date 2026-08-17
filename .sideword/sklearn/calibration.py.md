---
style: numpy
---

## <module> {doc}
Calibration of predicted probabilities.

## <module>#import:numbers {lead}
Author: Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
        Balazs Kegl <balazs.kegl@gmail.com>
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
        Mathieu Blondel <mathieu@mblondel.org>

License: BSD 3 clause

## CalibratedClassifierCV.fit {doc}
Fit the calibrated model.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training data.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.

        **fit_params : dict
            Parameters to pass to the `fit` method of the underlying
            classifier.

        Returns
        -------
        self : object
            Returns an instance of self.
        

## CalibratedClassifierCV.fit#if:self.base_estimator != "deprecated" {lead}
TODO(1.4): Remove when base_estimator is removed

## CalibratedClassifierCV.fit#if:estimator is None/assign:estimator {lead}
we want all classifiers that don't expose a random_state
to be deterministic (and we don't want to expose this one).

## CalibratedClassifierCV.fit#if:self.cv == "prefit"/call:check_is_fitted {lead}
`classes_` should be consistent with that of estimator

## CalibratedClassifierCV.fit#if:self.cv == "prefit"/else/assign:label_encoder_ {lead}
Set `classes_` using all `y`

## CalibratedClassifierCV.fit#if:self.cv == "prefit"/else/assign:fit_parameters {lead}
sample_weight checks

## CalibratedClassifierCV.fit#if:self.cv == "prefit"/else/if:isinstance(self.cv, int) {lead}
Check that each cross-validation fold can have at least one
example per class

## CalibratedClassifierCV.fit#if:self.cv == "prefit"/else/if:self.ensemble/else/assign:calibrated_classifier {lead}
Note: Here we don't pass on fit_params because the supported
calibrators don't support fit_params anyway

## CalibratedClassifierCV.predict_proba {doc}
Calibrated probabilities of classification.

        This function returns calibrated probabilities of classification
        according to each class on an array of test vectors X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The samples, as accepted by `estimator.predict_proba`.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            The predicted probas.
        

## CalibratedClassifierCV.predict_proba#assign:mean_proba~1 {lead}
Compute the arithmetic mean of the predictions of the calibrated
classifiers

## CalibratedClassifierCV.predict {doc}
Predict the target of new samples.

        The predicted class is the class that has the highest probability,
        and can thus be different from the prediction of the uncalibrated classifier.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The samples, as accepted by `estimator.predict`.

        Returns
        -------
        C : ndarray of shape (n_samples,)
            The predicted class.
        

## _fit_classifier_calibrator_pair {doc}
Fit a classifier/calibration pair on a given train/test split.

    Fit the classifier on the train set, compute its predictions on the test
    set and use the predictions as input to fit the calibrator along with the
    test labels.

    Parameters
    ----------
    estimator : estimator instance
        Cloned base estimator.

    X : array-like, shape (n_samples, n_features)
        Sample data.

    y : array-like, shape (n_samples,)
        Targets.

    train : ndarray, shape (n_train_indices,)
        Indices of the training subset.

    test : ndarray, shape (n_test_indices,)
        Indices of the testing subset.

    supports_sw : bool
        Whether or not the `estimator` supports sample weights.

    method : {'sigmoid', 'isotonic'}
        Method to use for calibration.

    classes : ndarray, shape (n_classes,)
        The target classes.

    sample_weight : array-like, default=None
        Sample weights for `X`.

    **fit_params : dict
        Parameters to pass to the `fit` method of the underlying
        classifier.

    Returns
    -------
    calibrated_classifier : _CalibratedClassifier instance
    

## _get_prediction_method {doc}
Return prediction method.

    `decision_function` method of `clf` returned, if it
    exists, otherwise `predict_proba` method returned.

    Parameters
    ----------
    clf : Estimator instance
        Fitted classifier to obtain the prediction method from.

    Returns
    -------
    prediction_method : callable
        The prediction method.
    method_name : str
        The name of the prediction method.
    

## _compute_predictions {doc}
Return predictions for `X` and reshape binary outputs to shape
    (n_samples, 1).

    Parameters
    ----------
    pred_method : callable
        Prediction method.

    method_name: str
        Name of the prediction method

    X : array-like or None
        Data used to obtain predictions.

    n_classes : int
        Number of classes present.

    Returns
    -------
    predictions : array-like, shape (X.shape[0], len(clf.classes_))
        The predictions. Note if there are 2 classes, array is of shape
        (X.shape[0], 1).
    

## _compute_predictions#if:method_name == "decision_function"/else/raise:ValueError {lead}
this branch should be unreachable.

## _fit_calibrator {doc}
Fit calibrator(s) and return a `_CalibratedClassifier`
    instance.

    `n_classes` (i.e. `len(clf.classes_)`) calibrators are fitted.
    However, if `n_classes` equals 2, one calibrator is fitted.

    Parameters
    ----------
    clf : estimator instance
        Fitted classifier.

    predictions : array-like, shape (n_samples, n_classes) or (n_samples, 1) \
                    when binary.
        Raw predictions returned by the un-calibrated base classifier.

    y : array-like, shape (n_samples,)
        The targets.

    classes : ndarray, shape (n_classes,)
        All the prediction classes.

    method : {'sigmoid', 'isotonic'}
        The method to use for calibration.

    sample_weight : ndarray, shape (n_samples,), default=None
        Sample weights. If None, then samples are equally weighted.

    Returns
    -------
    pipeline : _CalibratedClassifier instance
    

## _fit_calibrator#for:class_idx, this_pred in zip(pos_class_indices, predictions.T)/if:method == "isotonic"/else {trail}
"sigmoid"

## _CalibratedClassifier {doc}
Pipeline-like chaining a fitted classifier and its fitted calibrators.

    Parameters
    ----------
    estimator : estimator instance
        Fitted classifier.

    calibrators : list of fitted estimator instances
        List of fitted calibrators (either 'IsotonicRegression' or
        '_SigmoidCalibration'). The number of calibrators equals the number of
        classes. However, if there are 2 classes, the list contains only one
        fitted calibrator.

    classes : array-like of shape (n_classes,)
        All the prediction classes.

    method : {'sigmoid', 'isotonic'}, default='sigmoid'
        The method to use for calibration. Can be 'sigmoid' which
        corresponds to Platt's method or 'isotonic' which is a
        non-parametric approach based on isotonic regression.
    

## _CalibratedClassifier.predict_proba {doc}
Calculate calibrated probabilities.

        Calculates classification calibrated probabilities
        for each class, in a one-vs-all manner, for `X`.

        Parameters
        ----------
        X : ndarray of shape (n_samples, n_features)
            The sample data.

        Returns
        -------
        proba : array, shape (n_samples, n_classes)
            The predicted probabilities. Can be exact zeros.
        

## _CalibratedClassifier.predict_proba#for:class_idx, this_pred, calibrator in zip( pos_class_indices, predictions.T, self.calibrators )/if:n_classes == 2/assign:class_idx {lead}
When binary, `predictions` consists only of predictions for
clf.classes_[1] but `pos_class_indices` = 0

## _CalibratedClassifier.predict_proba#if:n_classes == 2 {lead}
Normalize the probabilities

## _CalibratedClassifier.predict_proba#if:n_classes == 2/else/assign:uniform_proba {lead}
In the edge case where for each class calibrator returns a null
probability for a given sample, use the uniform distribution
instead.

## _CalibratedClassifier.predict_proba#assign:proba[(1.0 < proba) & (proba <= 1.0 + 1e-5)] {lead}
Deal with cases where the predicted probability minimally exceeds 1.0

## _sigmoid_calibration {doc}
Probability Calibration with sigmoid method (Platt 2000)

    Parameters
    ----------
    predictions : ndarray of shape (n_samples,)
        The decision function or predict proba for the samples.

    y : ndarray of shape (n_samples,)
        The targets.

    sample_weight : array-like of shape (n_samples,), default=None
        Sample weights. If None, then samples are equally weighted.

    Returns
    -------
    a : float
        The slope.

    b : float
        The intercept.

    References
    ----------
    Platt, "Probabilistic Outputs for Support Vector Machines"
    

## _sigmoid_calibration#assign:F {trail}
F follows Platt's notations

## _sigmoid_calibration#assign:mask_negative_samples {lead}
Bayesian priors (see Platt end of section 2.2):
It corresponds to the number of samples, taking into account the
`sample_weight`.

## _sigmoid_calibration.objective#assign:P {lead}
From Platt (beginning of Section 2.2)

## _sigmoid_calibration.grad#assign:P {lead}
gradient of the objective function

## _SigmoidCalibration {doc}
Sigmoid regression model.

    Attributes
    ----------
    a_ : float
        The slope.

    b_ : float
        The intercept.
    

## _SigmoidCalibration.fit {doc}
Fit the model using X, y as training data.

        Parameters
        ----------
        X : array-like of shape (n_samples,)
            Training data.

        y : array-like of shape (n_samples,)
            Training target.

        sample_weight : array-like of shape (n_samples,), default=None
            Sample weights. If None, then samples are equally weighted.

        Returns
        -------
        self : object
            Returns an instance of self.
        

## _SigmoidCalibration.predict {doc}
Predict new data by linear interpolation.

        Parameters
        ----------
        T : array-like of shape (n_samples,)
            Data to predict from.

        Returns
        -------
        T_ : ndarray of shape (n_samples,)
            The predicted data.
        

## calibration_curve#if:normalize != "deprecated" {lead}
TODO(1.3): Remove normalize conditional block.

## calibration_curve#if:normalize != "deprecated"/if:normalize {trail}
Normalize predicted values into interval [0, 1]

## calibration_curve#if:strategy == "quantile" {trail}
Determine bin edges by distribution of data

## CalibrationDisplay.plot {doc}
Plot visualization.

        Extra keyword arguments will be passed to
        :func:`matplotlib.pyplot.plot`.

        Parameters
        ----------
        ax : Matplotlib Axes, default=None
            Axes object to plot on. If `None`, a new figure and axes is
            created.

        name : str, default=None
            Name for labeling curve. If `None`, use `estimator_name` if
            not `None`, otherwise no labeling is shown.

        ref_line : bool, default=True
            If `True`, plots a reference line representing a perfectly
            calibrated classifier.

        **kwargs : dict
            Keyword arguments to be passed to :func:`matplotlib.pyplot.plot`.

        Returns
        -------
        display : :class:`~sklearn.calibration.CalibrationDisplay`
            Object that stores computed values.
        

## CalibrationDisplay.plot#call:ax.legend {lead}
We always have to show the legend for at least the reference line
