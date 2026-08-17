---
style: plain
---

## <module> {doc}

================
Confusion matrix
================

Example of confusion matrix usage to evaluate the quality
of the output of a classifier on the iris data set. The
diagonal elements represent the number of points for which
the predicted label is equal to the true label, while
off-diagonal elements are those that are mislabeled by the
classifier. The higher the diagonal values of the confusion
matrix the better, indicating many correct predictions.

The figures show the confusion matrix with and without
normalization by class support size (number of elements
in each class). This kind of normalization can be
interesting in case of class imbalance to have a more
visual interpretation of which class is being misclassified.

Here the results are not as good as they could be as our
choice for the regularization parameter C was not the best.
In real life applications this parameter is usually chosen
using :ref:`grid_search`.



## iris {lead}
import some data to play with

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split the data into a training set and a test set

## classifier {lead}
Run classifier, using a model that is too regularized (C too low) to see
the impact on the results

## plot_confusion_matrix {doc}

    This function prints and plots the confusion matrix.
    Normalization can be applied by setting `normalize=True`.
    

## plot_confusion_matrix#assign:cm {lead}
Compute confusion matrix

## plot_confusion_matrix#assign:classes {lead}
Only use the labels that appear in the data

## plot_confusion_matrix#call:ax.set {lead}
We want to show all ticks...

## plot_confusion_matrix#call:ax.set/arg:xticklabels {lead}
... and label them with the respective list entries

## plot_confusion_matrix#call:plt.setp {lead}
Rotate the tick labels and set their alignment.

## plot_confusion_matrix#assign:fmt {lead}
Loop over data dimensions and create text annotations.

## <module>#call:plot_confusion_matrix~1 {lead}
Plot non-normalized confusion matrix

## <module>#call:plot_confusion_matrix~2 {lead}
Plot normalized confusion matrix
