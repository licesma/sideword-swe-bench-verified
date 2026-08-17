---
style: plain
---

## <module> {doc}

==============================
Probability Calibration curves
==============================

When performing classification one often wants to predict not only the class
label, but also the associated probability. This probability gives some
kind of confidence on the prediction. This example demonstrates how to
visualize how well calibrated the predicted probabilities are using calibration
curves, also known as reliability diagrams. Calibration of an uncalibrated
classifier will also be demonstrated.



## <module>#import:sklearn.datasets {lead~1}
Author: Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD 3 clause.

## <module>#import:sklearn.datasets {lead~2}
Dataset
-------

We will use a synthetic binary classification dataset with 100,000 samples
and 20 features. Of the 20 features, only 2 are informative, 10 are
redundant (random combinations of the informative features) and the
remaining 8 are uninformative (random numbers). Of the 100,000 samples, 1,000
will be used for model fitting and the rest for testing.

## <module>#import:matplotlib.pyplot {lead}
Calibration curves
------------------

Gaussian Naive Bayes
^^^^^^^^^^^^^^^^^^^^

First, we will compare:

* :class:`~sklearn.linear_model.LogisticRegression` (used as baseline
  since very often, properly regularized logistic regression is well
  calibrated by default thanks to the use of the log-loss)
* Uncalibrated :class:`~sklearn.naive_bayes.GaussianNB`
* :class:`~sklearn.naive_bayes.GaussianNB` with isotonic and sigmoid
  calibration (see :ref:`User Guide <calibration>`)

Calibration curves for all 4 conditions are plotted below, with the average
predicted probability for each bin on the x-axis and the fraction of positive
classes in each bin on the y-axis.

## grid_positions {lead}
Add histogram

## <module>#import:collections {lead}
Uncalibrated :class:`~sklearn.naive_bayes.GaussianNB` is poorly calibrated
because of
the redundant features which violate the assumption of feature-independence
and result in an overly confident classifier, which is indicated by the
typical transposed-sigmoid curve. Calibration of the probabilities of
:class:`~sklearn.naive_bayes.GaussianNB` with :ref:`isotonic` can fix
this issue as can be seen from the nearly diagonal calibration curve.
:ref:`Sigmoid regression <sigmoid_regressor>` also improves calibration
slightly,
albeit not as strongly as the non-parametric isotonic regression. This can be
attributed to the fact that we have plenty of calibration data such that the
greater flexibility of the non-parametric model can be exploited.

Below we will make a quantitative analysis considering several classification
metrics: :ref:`brier_score_loss`, :ref:`log_loss`,
:ref:`precision, recall, F1 score <precision_recall_f_measure_metrics>` and
:ref:`ROC AUC <roc_metrics>`.

## <module>#import:numpy {lead}
Notice that although calibration improves the :ref:`brier_score_loss` (a
metric composed
of calibration term and refinement term) and :ref:`log_loss`, it does not
significantly alter the prediction accuracy measures (precision, recall and
F1 score).
This is because calibration should not significantly change prediction
probabilities at the location of the decision threshold (at x = 0.5 on the
graph). Calibration should however, make the predicted probabilities more
accurate and thus more useful for making allocation decisions under
uncertainty.
Further, ROC AUC, should not change at all because calibration is a
monotonic transformation. Indeed, no rank metrics are affected by
calibration.

Linear support vector classifier
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Next, we will compare:

* :class:`~sklearn.linear_model.LogisticRegression` (baseline)
* Uncalibrated :class:`~sklearn.svm.LinearSVC`. Since SVC does not output
  probabilities by default, we naively scale the output of the
  :term:`decision_function` into [0, 1] by applying min-max scaling.
* :class:`~sklearn.svm.LinearSVC` with isotonic and sigmoid
  calibration (see :ref:`User Guide <calibration>`)

## NaivelyCalibratedLinearSVC {doc}
LinearSVC with `predict_proba` method that naively scales
    `decision_function` output for binary classification.

## NaivelyCalibratedLinearSVC.predict_proba {doc}
Min-max scale output of `decision_function` to [0, 1].

## <module>#assign:grid_positions~2 {lead}
Add histogram

## <module>#assign:scores~2 {lead}
:class:`~sklearn.svm.LinearSVC` shows the opposite
behavior to :class:`~sklearn.naive_bayes.GaussianNB`; the calibration
curve has a sigmoid shape, which is typical for an under-confident
classifier. In the case of :class:`~sklearn.svm.LinearSVC`, this is caused
by the margin property of the hinge loss, which focuses on samples that are
close to the decision boundary (support vectors). Samples that are far
away from the decision boundary do not impact the hinge loss. It thus makes
sense that :class:`~sklearn.svm.LinearSVC` does not try to separate samples
in the high confidence region regions. This leads to flatter calibration
curves near 0 and 1 and is empirically shown with a variety of datasets
in Niculescu-Mizil & Caruana [1]_.

Both kinds of calibration (sigmoid and isotonic) can fix this issue and
yield similar results.

As before, we show the :ref:`brier_score_loss`, :ref:`log_loss`,
:ref:`precision, recall, F1 score <precision_recall_f_measure_metrics>` and
:ref:`ROC AUC <roc_metrics>`.

## <module> {post}
As with :class:`~sklearn.naive_bayes.GaussianNB` above, calibration improves
both :ref:`brier_score_loss` and :ref:`log_loss` but does not alter the
prediction accuracy measures (precision, recall and F1 score) much.

Summary
-------

Parametric sigmoid calibration can deal with situations where the calibration
curve of the base classifier is sigmoid (e.g., for
:class:`~sklearn.svm.LinearSVC`) but not where it is transposed-sigmoid
(e.g., :class:`~sklearn.naive_bayes.GaussianNB`). Non-parametric
isotonic calibration can deal with both situations but may require more
data to produce good results.

References
----------

.. [1] `Predicting Good Probabilities with Supervised Learning
       <https://dl.acm.org/doi/pdf/10.1145/1102351.1102430>`_,
       A. Niculescu-Mizil & R. Caruana, ICML 2005
