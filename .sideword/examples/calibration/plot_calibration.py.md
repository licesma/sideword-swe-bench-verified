---
style: plain
---

## <module> {doc}

======================================
Probability calibration of classifiers
======================================

When performing classification you often want to predict not only
the class label, but also the associated probability. This probability
gives you some kind of confidence on the prediction. However, not all
classifiers provide well-calibrated probabilities, some being over-confident
while others being under-confident. Thus, a separate calibration of predicted
probabilities is often desirable as a postprocessing. This example illustrates
two different methods for this calibration and evaluates the quality of the
returned probabilities using Brier's score
(see https://en.wikipedia.org/wiki/Brier_score).

Compared are the estimated probability using a Gaussian naive Bayes classifier
without calibration, with a sigmoid calibration, and with a non-parametric
isotonic calibration. One can observe that only the non-parametric model is
able to provide a probability calibration that returns probabilities close
to the expected 0.5 for most of the samples belonging to the middle
cluster with heterogeneous labels. This results in a significantly improved
Brier score.



## <module> {lead}
Authors:
Mathieu Blondel <mathieu@mblondel.org>
Alexandre Gramfort <alexandre.gramfort@telecom-paristech.fr>
Balazs Kegl <balazs.kegl@gmail.com>
Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD Style.

## <module>#import:numpy {lead}
Generate synthetic dataset
--------------------------

## n_bins {trail}
use 3 bins for calibration_curve as we have 3 clusters here

## centers {lead}
Generate 3 blobs with 2 classes where the second blob contains
half positive samples and half negative samples. Probability in this
blob is therefore 0.5.

## <module>#assign:X_train, X_test, y_train, y_test, sw_train, sw_test {lead}
split train, test for calibration

## <module>#import:sklearn.calibration {lead}
Gaussian Naive-Bayes
--------------------

## clf {lead}
With no calibration

## <module>#call:clf.fit/arg:X_train {trail}
GaussianNB itself does not support sample-weights

## clf_isotonic {lead}
With isotonic calibration

## clf_sigmoid {lead}
With sigmoid calibration

## <module>#import:matplotlib {lead}
Plot data and the predicted probabilities
-----------------------------------------
