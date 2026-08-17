---
style: plain
---

## <module> {doc}

=======================================
Receiver Operating Characteristic (ROC)
=======================================

Example of Receiver Operating Characteristic (ROC) metric to evaluate
classifier output quality.

ROC curves typically feature true positive rate on the Y axis, and false
positive rate on the X axis. This means that the top left corner of the plot is
the "ideal" point - a false positive rate of zero, and a true positive rate of
one. This is not very realistic, but it does mean that a larger area under the
curve (AUC) is usually better.

The "steepness" of ROC curves is also important, since it is ideal to maximize
the true positive rate while minimizing the false positive rate.

ROC curves are typically used in binary classification to study the output of
a classifier. In order to extend ROC curve and ROC area to multi-label
classification, it is necessary to binarize the output. One ROC
curve can be drawn per label, but one can also draw a ROC curve by considering
each element of the label indicator matrix as a binary prediction
(micro-averaging).

Another evaluation measure for multi-label classification is
macro-averaging, which gives equal weight to the classification of each
label.

.. note::

    See also :func:`sklearn.metrics.roc_auc_score`,
             :ref:`sphx_glr_auto_examples_model_selection_plot_roc_crossval.py`



## iris {lead}
Import some data to play with

## <module>#assign:y~2 {lead}
Binarize the output

## random_state {lead}
Add noisy features to make the problem harder

## <module>#assign:X_train, X_test, y_train, y_test {lead}
shuffle and split training and test sets

## classifier {lead}
Learn to predict each class against the other

## fpr {lead}
Compute ROC curve and ROC area for each class

## <module>#assign:fpr["micro"], tpr["micro"], _ {lead}
Compute micro-average ROC curve and ROC area

## <module>#call:plt.figure~1 {lead}
\#############################################################################
Plot of a ROC curve for a specific class

## all_fpr {lead~1}
\#############################################################################
Plot ROC curves for the multilabel problem
..........................................
Compute macro-average ROC curve and ROC area

## all_fpr {lead~2}
First aggregate all false positive rates

## mean_tpr {lead}
Then interpolate all ROC curves at this points

## <module>#assign:mean_tpr~2 {lead}
Finally average it and compute AUC

## <module>#call:plt.figure~2 {lead}
Plot all ROC curves

## y_prob {lead}
\#############################################################################
Area under ROC for the multiclass problem
.........................................
The :func:`sklearn.metrics.roc_auc_score` function can be used for
multi-class classification. The mutliclass One-vs-One scheme compares every
unique pairwise combination of classes. In this section, we calcuate the AUC
using the OvR and OvO schemes. We report a macro average, and a
prevalence-weighted average.
