---
style: plain
---

## <module> {doc}

===============================================================================
Decision boundary of semi-supervised classifiers versus SVM on the Iris dataset
===============================================================================

A comparison for the decision boundaries generated on the iris dataset
by Label Spreading, Self-training and SVM.

This example demonstrates that Label Spreading and Self-training can learn
good boundaries even when small amounts of labeled data are available.

Note that Self-training with 100% of the data is omitted as it is functionally
identical to training the SVC on 100% of the data.



## <module>#import:numpy {lead}
Authors: Clay Woolam   <clay@woolam.org>
         Oliver Rausch <rauscho@ethz.ch>
License: BSD

## h {lead}
step size in the mesh

## <module>#assign:y_30[y_rand < 0.3] {trail}
set random samples to be unlabeled

## ls30 {lead}
we create an instance of SVM and fit out data. We do not scale our
data since we want to plot the support vectors

## base_classifier {lead}
the base classifier for self-training is identical to the SVC

## <module>#assign:x_min, x_max {lead}
create a mesh to plot in

## <module>#for:i, (clf, y_train, title) in enumerate(classifiers)/call:plt.subplot {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#for:i, (clf, y_train, title) in enumerate(classifiers)/assign:Z~2 {lead}
Put the result into a color plot

## colors {lead}
Plot also the training points
