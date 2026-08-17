---
style: plain
---

## <module> {doc}

========================================
Label Propagation digits active learning
========================================

Demonstrates an active learning technique to learn handwritten digits
using label propagation.

We start by training a label propagation model with only 10 labeled points,
then we select the top five most uncertain points to label. Next, we train
with 15 labeled points (original 10 + 5 new ones). We repeat this process
four times to have a model trained with 30 labeled examples. Note you can
increase this to label more than 30 by changing `max_iterations`. Labeling
more than 30 can be useful to get a sense for the speed of convergence of
this active learning technique.

A plot will appear showing the top 5 most uncertain digits for each iteration
of training. These may or may not contain mistakes, but we will train the next
model with their true labels.



## <module>#import:numpy {lead}
Authors: Clay Woolam <clay@woolam.org>
License: BSD

## pred_entropies {lead}
compute the entropies of transduced label distributions

## uncertainty_index {lead}
select up to 5 digit examples that the classifier is most uncertain about

## delete_indices {lead}
keep track of indices that we get labels for

## <module>#for:i in range(max_iterations)/if:i < 5 {lead}
for more than 5 iterations, visualize the gain only on the first 5

## <module>#for:i in range(max_iterations)/for:index, image_index in enumerate(uncertainty_index)/if:i < 5 {lead}
for more than 5 iterations, visualize the gain only on the first 5

## <module>#for:i in range(max_iterations)/for:index, image_index in enumerate(uncertainty_index)/assign:(delete_index,) {lead}
labeling 5 points, remote from labeled set
