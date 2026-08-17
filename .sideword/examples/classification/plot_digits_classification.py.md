---
style: plain
---

## <module> {doc}

================================
Recognizing hand-written digits
================================

This example shows how scikit-learn can be used to recognize images of
hand-written digits, from 0-9.



## <module>#import:matplotlib.pyplot {lead~1}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
License: BSD 3 clause

## <module>#import:matplotlib.pyplot {lead~2}
Standard scientific Python imports

## <module>#import:sklearn {lead}
Import datasets, classifiers and performance metrics

## digits {lead}
\##############################################################################
Digits dataset
--------------

The digits dataset consists of 8x8
pixel images of digits. The ``images`` attribute of the dataset stores
8x8 arrays of grayscale values for each image. We will use these arrays to
visualize the first 4 images. The ``target`` attribute of the dataset stores
the digit each image represents and this is included in the title of the 4
plots below.

Note: if we were working from image files (e.g., 'png' files), we would load
them using :func:`matplotlib.pyplot.imread`.

## n_samples {lead~1}
\##############################################################################
Classification
--------------

To apply a classifier on this data, we need to flatten the images, turning
each 2-D array of grayscale values from shape ``(8, 8)`` into shape
``(64,)``. Subsequently, the entire dataset will be of shape
``(n_samples, n_features)``, where ``n_samples`` is the number of images and
``n_features`` is the total number of pixels in each image.

We can then split the data into train and test subsets and fit a support
vector classifier on the train samples. The fitted classifier can
subsequently be used to predict the value of the digit for the samples
in the test subset.

## n_samples {lead~2}
flatten the images

## clf {lead}
Create a classifier: a support vector classifier

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split data into 50% train and 50% test subsets

## <module>#call:clf.fit {lead}
Learn the digits on the train subset

## predicted {lead}
Predict the value of the digit on the test subset

## <module>#assign:_, axes~2 {lead}
\##############################################################################
Below we visualize the first 4 test samples and show their predicted
digit value in the title.

## <module>#call:print~1 {lead}
\##############################################################################
:func:`~sklearn.metrics.classification_report` builds a text report showing
the main classification metrics.

## disp {lead}
\##############################################################################
We can also plot a :ref:`confusion matrix <confusion_matrix>` of the
true digit values and the predicted digit values.

## y_true {lead~1}
\##############################################################################
If the results from evaluating a classifier are stored in the form of a
:ref:`confusion matrix <confusion_matrix>` and not in terms of `y_true` and
`y_pred`, one can still build a :func:`~sklearn.metrics.classification_report`
as follows:

## y_true {lead~2}
The ground truth and predicted lists

## <module>#for:gt in range(len(cm)) {lead}
For each cell in the confusion matrix, add the corresponding ground truths
and predictions to the lists
