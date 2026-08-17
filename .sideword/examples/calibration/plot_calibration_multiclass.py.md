---
style: plain
---

## <module> {doc}

==================================================
Probability Calibration for 3-class classification
==================================================

This example illustrates how sigmoid calibration changes predicted
probabilities for a 3-class classification problem. Illustrated is the
standard 2-simplex, where the three corners correspond to the three classes.
Arrows point from the probability vectors predicted by an uncalibrated
classifier to the probability vectors predicted by the same classifier after
sigmoid calibration on a hold-out validation set. Colors indicate the true
class of an instance (red: class 1, green: class 2, blue: class 3).

The base classifier is a random forest classifier with 25 base estimators
(trees). If this classifier is trained on all 800 training datapoints, it is
overly confident in its predictions and thus incurs a large log-loss.
Calibrating an identical classifier, which was trained on 600 datapoints, with
method='sigmoid' on the remaining 200 datapoints reduces the confidence of the
predictions, i.e., moves the probability vectors from the edges of the simplex
towards the center. This calibration results in a lower log-loss. Note that an
alternative would have been to increase the number of base estimators which
would have resulted in a similar decrease in log-loss.


## <module>#import:matplotlib.pyplot {lead}
Author: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD Style.

## <module>#assign:X, y {lead}
Generate data

## clf {lead}
Train uncalibrated random forest classifier on whole train and validation
data and evaluate on test data

## <module>#assign:clf~2 {lead}
Train random forest classifier, calibrate on validation data and evaluate
on test data

## <module>#call:plt.figure~1 {lead}
Plot changes in predicted probabilities via arrows

## <module>#call:plt.plot~1 {lead}
Plot perfect predictions

## <module>#call:plt.plot~4 {lead}
Plot boundaries of unit simplex

## <module>#call:plt.annotate~1 {lead}
Annotate points on the simplex

## <module>#call:plt.grid~1 {lead}
Add grid

## <module>#call:plt.figure~2 {lead}
Illustrate calibrator

## p1d {lead}
generate grid over 2-simplex

## <module>#for:i in range(prediction.shape[0]) {lead}
Plot modifications of calibrator

## <module>#call:plt.plot~6 {lead}
Plot boundaries of unit simplex
