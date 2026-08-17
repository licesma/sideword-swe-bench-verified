---
style: plain
---

## <module> {doc}

=====================
SVM: Weighted samples
=====================

Plot decision function of a weighted dataset, where the size of points
is proportional to its weight.

The sample weighting rescales the C parameter, which means that the classifier
puts more emphasis on getting these points right. The effect might often be
subtle.
To emphasize the effect here, we particularly weight outliers, making the
deformation of the decision boundary very visible.



## plot_decision_function#assign:xx, yy {lead}
plot the decision function

## plot_decision_function#call:axis.contourf {lead}
plot the line, the points, and the nearest vectors to the plane

## <module>#call:np.random.seed {lead}
we create 20 points

## <module>#assign:sample_weight_last_ten[15:] {lead}
and bigger weights to some outliers

## clf_no_weights {lead~1}
Fit the models.

## clf_no_weights {lead~2}
This model does not take into account sample weights.

## clf_weights {lead}
This other model takes into account some dedicated sample weights.
