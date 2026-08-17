---
style: plain
---

## <module> {doc}

===================================================
Label Propagation digits: Demonstrating performance
===================================================

This example demonstrates the power of semisupervised learning by
training a Label Spreading model to classify handwritten digits
with sets of very few labels.

The handwritten digit dataset has 1797 total points. The model will
be trained using all points, but only 30 will be labeled. Results
in the form of a confusion matrix and a series of metrics over each
class will be very good.

At the end, the top 10 most uncertain predictions will be shown.



## <module>#import:sklearn {lead~1}
Authors: Clay Woolam <clay@woolam.org>
License: BSD

## <module>#import:sklearn {lead~2}
Data generation
---------------

We use the digits dataset. We only use a subset of randomly selected samples.

## X {lead}

We selected 340 samples of which only 40 will be associated with a known label.
Therefore, we store the indices of the 300 other samples for which we are not
supposed to know their labels.

## y_train {lead}
Shuffle everything around

## <module>#import:sklearn.semi_supervised {lead}
Semi-supervised learning
------------------------

We fit a :class:`~sklearn.semi_supervised.LabelSpreading` and use it to predict
the unknown labels.

## <module>#call:print~2 {lead}
Classification report

## <module>#import:sklearn.metrics~2 {lead}
Confusion matrix

## <module>#import:scipy {lead}
Plot the most uncertain predictions
-----------------------------------

Here, we will pick and show the 10 most uncertain predictions.

## uncertainty_index {lead}
Pick the top 10 most uncertain labels

## <module>#import:matplotlib.pyplot {lead}
Plot
