---
style: plain
---

## <module> {doc}

==============================
Probability Calibration curves
==============================

When performing classification one often wants to predict not only the class
label, but also the associated probability. This probability gives some
kind of confidence on the prediction. This example demonstrates how to display
how well calibrated the predicted probabilities are and how to calibrate an
uncalibrated classifier.

The experiment is performed on an artificial dataset for binary classification
with 100,000 samples (1,000 of them are used for model fitting) with 20
features. Of the 20 features, only 2 are informative and 10 are redundant. The
first figure shows the estimated probabilities obtained with logistic
regression, Gaussian naive Bayes, and Gaussian naive Bayes with both isotonic
calibration and sigmoid calibration. The calibration performance is evaluated
with Brier score, reported in the legend (the smaller the better). One can
observe here that logistic regression is well calibrated while raw Gaussian
naive Bayes performs very badly. This is because of the redundant features
which violate the assumption of feature-independence and result in an overly
confident classifier, which is indicated by the typical transposed-sigmoid
curve.

Calibration of the probabilities of Gaussian naive Bayes with isotonic
regression can fix this issue as can be seen from the nearly diagonal
calibration curve. Sigmoid calibration also improves the brier score slightly,
albeit not as strongly as the non-parametric isotonic regression. This can be
attributed to the fact that we have plenty of calibration data such that the
greater flexibility of the non-parametric model can be exploited.

The second figure shows the calibration curve of a linear support-vector
classifier (LinearSVC). LinearSVC shows the opposite behavior as Gaussian
naive Bayes: the calibration curve has a sigmoid curve, which is typical for
an under-confident classifier. In the case of LinearSVC, this is caused by the
margin property of the hinge loss, which lets the model focus on hard samples
that are close to the decision boundary (the support vectors).

Both kinds of calibration can fix this issue and yield nearly identical
results. This shows that sigmoid calibration can deal with situations where
the calibration curve of the base classifier is sigmoid (e.g., for LinearSVC)
but not where it is transposed-sigmoid (e.g., Gaussian naive Bayes).


## <module>#import:matplotlib.pyplot {lead}
Author: Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD Style.

## <module>#assign:X, y {lead}
Create dataset of classification task with many redundant and few
informative features

## plot_calibration_curve {doc}
Plot calibration curve for est w/o and with calibration. 

## plot_calibration_curve#assign:isotonic {lead}
Calibrated with isotonic calibration

## plot_calibration_curve#assign:sigmoid {lead}
Calibrated with sigmoid calibration

## plot_calibration_curve#assign:lr {lead}
Logistic regression with no calibration as baseline

## plot_calibration_curve#for:clf, name in [(lr, 'Logistic'), (est, name), (isotonic, name + ' + Isotonic'), (sigmoid, name + ' + Sigmoid')]/if:hasattr(clf, "predict_proba")/else {trail}
use decision function

## <module>#call:plot_calibration_curve~1 {lead}
Plot calibration curve for Gaussian Naive Bayes

## <module>#call:plot_calibration_curve~2 {lead}
Plot calibration curve for Linear SVC
