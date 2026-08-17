---
style: plain
---

## <module> {doc}

====================================================================
One-Class SVM versus One-Class SVM using Stochastic Gradient Descent
====================================================================

This example shows how to approximate the solution of
:class:`sklearn.svm.OneClassSVM` in the case of an RBF kernel with
:class:`sklearn.linear_model.SGDOneClassSVM`, a Stochastic Gradient Descent
(SGD) version of the One-Class SVM. A kernel approximation is first used in
order to apply :class:`sklearn.linear_model.SGDOneClassSVM` which implements a
linear One-Class SVM using SGD.

Note that :class:`sklearn.linear_model.SGDOneClassSVM` scales linearly with
the number of samples whereas the complexity of a kernelized
:class:`sklearn.svm.OneClassSVM` is at best quadratic with respect to the
number of samples. It is not the purpose of this example to illustrate the
benefits of such an approximation in terms of computation time but rather to
show that we obtain similar results on a toy dataset.



## X {lead}
Generate train data

## <module>#assign:X~2 {lead}
Generate some regular novel observations

## X_outliers {lead}
Generate some abnormal novel observations

## nu {lead}
OCSVM hyperparameters

## clf {lead}
Fit the One-Class SVM

## transform {lead}
Fit the One-Class SVM using a kernel approximation and SGD

## <module>#call:plt.figure~1 {lead}
plot the level sets of the decision function
