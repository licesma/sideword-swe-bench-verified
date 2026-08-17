---
style: plain
---

## <module> {doc}

==================================================
Multiclass Receiver Operating Characteristic (ROC)
==================================================

This example describes the use of the Receiver Operating Characteristic (ROC)
metric to evaluate the quality of multiclass classifiers.

ROC curves typically feature true positive rate (TPR) on the Y axis, and false
positive rate (FPR) on the X axis. This means that the top left corner of the
plot is the "ideal" point - a FPR of zero, and a TPR of one. This is not very
realistic, but it does mean that a larger area under the curve (AUC) is usually
better. The "steepness" of ROC curves is also important, since it is ideal to
maximize the TPR while minimizing the FPR.

ROC curves are typically used in binary classification, where the TPR and FPR
can be defined unambiguously. In the case of multiclass classification, a notion
of TPR or FPR is obtained only after binarizing the output. This can be done in
2 different ways:

- the One-vs-Rest scheme compares each class against all the others (assumed as
  one);
- the One-vs-One scheme compares every unique pairwise combination of classes.

In this example we explore both schemes and demo the concepts of micro and macro
averaging as different ways of summarizing the information of the multiclass ROC
curves.

.. note::

    See :ref:`sphx_glr_auto_examples_model_selection_plot_roc_crossval.py` for
    an extension of the present example estimating the variance of the ROC
    curves and their respective AUC.


## <module>#import:numpy {lead}
Load and prepare data
=====================

We import the :ref:`iris_dataset` which contains 3 classes, each one
corresponding to a type of iris plant. One class is linearly separable from
the other 2; the latter are **not** linearly separable from each other.

Here we binarize the output and add noisy features to make the problem harder.

## <module>#import:sklearn.linear_model {lead}
We train a :class:`~sklearn.linear_model.LogisticRegression` model which can
naturally handle multiclass problems, thanks to the use of the multinomial
formulation.

## <module>#import:sklearn.preprocessing {lead}
One-vs-Rest multiclass ROC
==========================

The One-vs-the-Rest (OvR) multiclass strategy, also known as one-vs-all,
consists in computing a ROC curve per each of the `n_classes`. In each step, a
given class is regarded as the positive class and the remaining classes are
regarded as the negative class as a bulk.

.. note:: One should not confuse the OvR strategy used for the **evaluation**
    of multiclass classifiers with the OvR strategy used to **train** a
    multiclass classifier by fitting a set of binary classifiers (for instance
    via the :class:`~sklearn.multiclass.OneVsRestClassifier` meta-estimator).
    The OvR ROC evaluation can be used to scrutinize any kind of classification
    models irrespectively of how they were trained (see :ref:`multiclass`).

In this section we use a :class:`~sklearn.preprocessing.LabelBinarizer` to
binarize the target by one-hot-encoding in a OvR fashion. This means that the
target of shape (`n_samples`,) is mapped to a target of shape (`n_samples`,
`n_classes`).

## <module>#expr:y_onehot_test.shape {trail}
(n_samples, n_classes)

## <module>#call:label_binarizer.transform {lead}
We can as well easily check the encoding of a specific class:

## class_of_interest {lead}
ROC curve showing a specific class
----------------------------------

In the following plot we show the resulting ROC curve when regarding the iris
flowers as either "virginica" (`class_id=2`) or "non-virginica" (the rest).

## <module>#call:print~1 {lead}
ROC curve using micro-averaged OvR
----------------------------------

Micro-averaging aggregates the contributions from all the classes (using
:func:`np.ravel`) to compute the average metrics as follows:

:math:`TPR=\frac{\sum_{c}TP_c}{\sum_{c}(TP_c + FN_c)}` ;

:math:`FPR=\frac{\sum_{c}FP_c}{\sum_{c}(FP_c + TN_c)}` .

We can briefly demo the effect of :func:`np.ravel`:

## <module>#call:RocCurveDisplay.from_predictions~2 {lead}
In a multi-class classification setup with highly imbalanced classes,
micro-averaging is preferable over macro-averaging. In such cases, one can
alternatively use a weighted macro-averaging, not demoed here.

## <module>#import:sklearn.metrics~2 {lead}
In the case where the main interest is not the plot but the ROC-AUC score
itself, we can reproduce the value shown in the plot using
:class:`~sklearn.metrics.roc_auc_score`.

## <module>#import:sklearn.metrics~3 {lead}
This is equivalent to computing the ROC curve with
:class:`~sklearn.metrics.roc_curve` and then the area under the curve with
:class:`~sklearn.metrics.auc` for the raveled true and predicted classes.

## <module>#assign:fpr, tpr, roc_auc {lead}
store the fpr, tpr, and roc_auc for all averaging strategies

## <module>#assign:fpr["micro"], tpr["micro"], _ {lead}
Compute micro-average ROC curve and ROC area

## <module>#for:i in range(n_classes)~1 {lead}
.. note:: By default, the computation of the ROC curve adds a single point at
    the maximal false positive rate by using linear interpolation and the
    McClish correction [:doi:`Analyzing a portion of the ROC curve Med Decis
    Making. 1989 Jul-Sep; 9(3):190-5.<10.1177/0272989x8900900307>`].

ROC curve using the OvR macro-average
-------------------------------------

Obtaining the macro-average requires computing the metric independently for
each class and then taking the average over them, hence treating all classes
equally a priori. We first aggregate the true/false positive rates per class:

## mean_tpr {lead}
Interpolate all ROC curves at these points

## <module>#for:i in range(n_classes)~2/assign:mean_tpr/arg:fpr_grid {trail}
linear interpolation

## <module>#assign:mean_tpr~2 {lead}
Average it and compute AUC

## macro_roc_auc_ovr {lead}
This computation is equivalent to simply calling

## <module>#import:itertools~1 {lead}
Plot all OvR ROC curves together
--------------------------------

## <module>#import:itertools~2 {lead}
One-vs-One multiclass ROC
=========================

The One-vs-One (OvO) multiclass strategy consists in fitting one classifier
per class pair. Since it requires to train `n_classes` * (`n_classes` - 1) / 2
classifiers, this method is usually slower than One-vs-Rest due to its
O(`n_classes` ^2) complexity.

In this section, we demonstrate the macro-averaged AUC using the OvO scheme
for the 3 possible combinations in the :ref:`iris_dataset`: "setosa" vs
"versicolor", "versicolor" vs "virginica" and  "virginica" vs "setosa". Notice
that micro-averaging is not defined for the OvO scheme.

ROC curve using the OvO macro-average
-------------------------------------

In the OvO scheme, the first step is to identify all possible unique
combinations of pairs. The computation of scores is done by treating one of
the elements in a given pair as the positive class and the other element as
the negative class, then re-computing the score by inversing the roles and
taking the mean of both scores.

## macro_roc_auc_ovo {lead}
One can also assert that the macro-average we computed "by hand" is equivalent
to the implemented `average="macro"` option of the
:class:`~sklearn.metrics.roc_auc_score` function.

## ovo_tpr {lead}
Plot all OvO ROC curves together
--------------------------------

## <module> {post}
We confirm that the classes "versicolor" and "virginica" are not well
identified by a linear classifier. Notice that the "virginica"-vs-the-rest
ROC-AUC score (0.77) is between the OvO ROC-AUC scores for "versicolor" vs
"virginica" (0.64) and "setosa" vs "virginica" (0.90). Indeed, the OvO
strategy gives additional information on the confusion between a pair of
classes, at the expense of computational cost when the number of classes
is large.

The OvO strategy is recommended if the user is mainly interested in correctly
identifying a particular class or subset of classes, whereas evaluating the
global performance of a classifier can still be summarized via a given
averaging strategy.

Micro-averaged OvR ROC is dominated by the more frequent class, since the
counts are pooled. The macro-averaged alternative better reflects the
statistics of the less frequent classes, and then is more appropriate when
performance on all the classes is deemed equally important.
