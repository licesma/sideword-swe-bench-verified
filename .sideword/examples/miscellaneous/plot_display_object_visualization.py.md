---
style: plain
---

## <module> {doc}

===================================
Visualizations with Display Objects
===================================

.. currentmodule:: sklearn.metrics

In this example, we will construct display objects,
:class:`ConfusionMatrixDisplay`, :class:`RocCurveDisplay`, and
:class:`PrecisionRecallDisplay` directly from their respective metrics. This
is an alternative to using their corresponding plot functions when
a model's predictions are already computed or expensive to compute. Note that
this is advanced usage, and in general we recommend using their respective
plot functions.



## <module>#import:sklearn.datasets {lead}
Load Data and train model
-------------------------
For this example, we load a blood transfusion service center data set from
`OpenML <https://www.openml.org/d/1464>`. This is a binary classification
problem where the target is whether an individual donated blood. Then the
data is split into a train and test dataset and a logistic regression is
fitted with the train dataset.

## <module>#import:sklearn.metrics~1 {lead}
Create :class:`ConfusionMatrixDisplay`
\#############################################################################
With the fitted model, we compute the predictions of the model on the test
dataset. These predictions are used to compute the confustion matrix which
is plotted with the :class:`ConfusionMatrixDisplay`

## <module>#import:sklearn.metrics~3 {lead}
Create :class:`RocCurveDisplay`
\#############################################################################
The roc curve requires either the probabilities or the non-thresholded
decision values from the estimator. Since the logistic regression provides
a decision function, we will use it to plot the roc curve:

## <module>#import:sklearn.metrics~5 {lead}
Create :class:`PrecisionRecallDisplay`
\#############################################################################
Similarly, the precision recall curve can be plotted using `y_score` from
the prevision sections.

## <module>#import:matplotlib.pyplot {lead}
Combining the display objects into a single plot
\#############################################################################
The display objects store the computed values that were passed as arguments.
This allows for the visualizations to be easliy combined using matplotlib's
API. In the following example, we place the displays next to each other in a
row.
