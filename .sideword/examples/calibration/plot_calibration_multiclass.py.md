---
style: plain
---

## <module> {doc}

==================================================
Probability Calibration for 3-class classification
==================================================

This example illustrates how sigmoid :ref:`calibration <calibration>` changes
predicted probabilities for a 3-class classification problem. Illustrated is
the standard 2-simplex, where the three corners correspond to the three
classes. Arrows point from the probability vectors predicted by an uncalibrated
classifier to the probability vectors predicted by the same classifier after
sigmoid calibration on a hold-out validation set. Colors indicate the true
class of an instance (red: class 1, green: class 2, blue: class 3).



## <module> {lead}
Data
----
Below, we generate a classification dataset with 2000 samples, 2 features
and 3 target classes. We then split the data as follows:

* train: 600 samples (for training the classifier)
* valid: 400 samples (for calibrating predicted probabilities)
* test: 1000 samples

Note that we also create `X_train_valid` and `y_train_valid`, which consists
of both the train and valid subsets. This is used when we only want to train
the classifier but not calibrate the predicted probabilities.

## <module>#import:numpy {lead}
Author: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD Style.

## <module>#import:sklearn.ensemble {lead}
Fitting and calibration
-----------------------

First, we will train a :class:`~sklearn.ensemble.RandomForestClassifier`
with 25 base estimators (trees) on the concatenated train and validation
data (1000 samples). This is the uncalibrated classifier.

## <module>#import:sklearn.calibration {lead}
To train the calibrated classifier, we start with the same
:class:`~sklearn.ensemble.RandomForestClassifier` but train it using only
the train data subset (600 samples) then calibrate, with `method='sigmoid'`,
using the valid data subset (400 samples) in a 2-stage process.

## <module>#import:matplotlib.pyplot {lead}
Compare probabilities
---------------------
Below we plot a 2-simplex with arrows showing the change in predicted
probabilities of the test samples.

## <module>#for:i in range(clf_probs.shape[0]) {lead}
Plot arrows

## <module>#call:plt.plot~1 {lead}
Plot perfect predictions, at each vertex

## <module>#call:plt.plot~4 {lead}
Plot boundaries of unit simplex

## <module>#call:plt.annotate~1 {lead}
Annotate points 6 points around the simplex, and mid point inside simplex

## <module>#call:plt.grid~1 {lead}
Add grid

## <module>#import:sklearn.metrics {lead}
In the figure above, each vertex of the simplex represents
a perfectly predicted class (e.g., 1, 0, 0). The mid point
inside the simplex represents predicting the three classes with equal
probability (i.e., 1/3, 1/3, 1/3). Each arrow starts at the
uncalibrated probabilities and end with the arrow head at the calibrated
probability. The color of the arrow represents the true class of that test
sample.

The uncalibrated classifier is overly confident in its predictions and
incurs a large :ref:`log loss <log_loss>`. The calibrated classifier incurs
a lower :ref:`log loss <log_loss>` due to two factors. First, notice in the
figure above that the arrows generally point away from the edges of the
simplex, where the probability of one class is 0. Second, a large proportion
of the arrows point towards the true class, e.g., green arrows (samples where
the true class is 'green') generally point towards the green vertex. This
results in fewer over-confident, 0 predicted probabilities and at the same
time an increase in the predicted probabilities of the correct class.
Thus, the calibrated classifier produces more accurate predicted probabilities
that incur a lower :ref:`log loss <log_loss>`

We can show this objectively by comparing the :ref:`log loss <log_loss>` of
the uncalibrated and calibrated classifiers on the predictions of the 1000
test samples. Note that an alternative would have been to increase the number
of base estimators (trees) of the
:class:`~sklearn.ensemble.RandomForestClassifier` which would have resulted
in a similar decrease in :ref:`log loss <log_loss>`.

## <module>#call:plt.figure~2 {lead}
Finally we generate a grid of possible uncalibrated probabilities over
the 2-simplex, compute the corresponding calibrated probabilities and
plot arrows for each. The arrows are colored according the highest
uncalibrated probability. This illustrates the learned calibration map:

## p1d {lead}
Generate grid of probability values

## calibrated_classifier {lead}
Use the three class-wise calibrators to compute calibrated probabilities

## <module>#assign:prediction~2 {lead}
Re-normalize the calibrated predictions to make sure they stay inside the
simplex. This same renormalization step is performed internally by the
predict method of CalibratedClassifierCV on multiclass problems.

## <module>#for:i in range(prediction.shape[0]) {lead}
Plot changes in predicted probabilities induced by the calibrators

## <module>#call:plt.plot~6 {lead}
Plot the boundaries of the unit simplex
