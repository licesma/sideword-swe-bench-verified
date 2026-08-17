---
style: plain
---

## <module> {doc}

========================================================================
Benchmark for explicit feature map approximation of polynomial kernels
========================================================================

An example illustrating the approximation of the feature map
of an Homogeneous Polynomial kernel.

.. currentmodule:: sklearn.kernel_approximation

It shows how to use :class:`PolynomialCountSketch` and :class:`Nystroem` to
approximate the feature map of a polynomial kernel for
classification with an SVM on the digits dataset. Results using a linear
SVM in the original space, a linear SVM using the approximate mappings
and a kernelized SVM are compared.

The first plot shows the classification accuracy of Nystroem [2] and
PolynomialCountSketch [1] as the output dimension (n_components) grows.
It also shows the accuracy of a linear SVM and a polynomial kernel SVM
on the same data.

The second plot explores the scalability of PolynomialCountSketch
and Nystroem. For a sufficiently large output dimension,
PolynomialCountSketch should be faster as it is O(n(d+klog k))
while Nystroem is O(n(dk+k^2)). In addition, Nystroem requires
a time-consuming training phase, while training is almost immediate
for PolynomialCountSketch, whose training phase boils down to
initializing some random variables (because is data-independent).

[1] Pham, N., & Pagh, R. (2013, August). Fast and scalable polynomial
kernels via explicit feature maps. In Proceedings of the 19th ACM SIGKDD
international conference on Knowledge discovery and data mining (pp. 239-247)
(http://chbrown.github.io/kdd-2013-usb/kdd/p239.pdf)

[2] Charikar, M., Chen, K., & Farach-Colton, M. (2002, July). Finding frequent
items in data streams. In International Colloquium on Automata, Languages, and
Programming (pp. 693-703). Springer, Berlin, Heidelberg.
(http://www.vldb.org/pvldb/1/1454225.pdf)



## <module> {lead}
Author: Daniel Lopez-Sanchez <lope@usal.es>
License: BSD 3 clause

## <module>#import:sklearn.datasets {lead}
Load data manipulation functions

## <module>#import:matplotlib.pyplot {lead}
Some common libraries

## <module>#import:time {lead}
Will use this for timing results

## <module>#import:sklearn.svm {lead}
Import SVM classifiers and feature map approximation algorithms

## <module>#assign:X, y {lead}
Split data in train and test sets

## out_dims {lead}
Set the range of n_components for our experiments

## lsvm {lead}
Evaluate Linear SVM

## ksvm {lead}
Evaluate kernelized SVM

## ps_svm_scores {lead}
Evaluate PolynomialCountSketch + LinearSVM

## <module>#for:k in out_dims~1 {lead}
To compensate for the stochasticity of the method, we make n_tets runs

## ny_svm_scores {lead}
Evaluate Nystroem + LinearSVM

## <module>#assign:fig, ax~1 {lead}
Show results

## fakeData {lead}
Now lets evaluate the scalability of PolynomialCountSketch vs Nystroem
First we generate some fake data with a lot of samples

## ps_svm_times {lead}
Evaluate scalability of PolynomialCountSketch as n_components grows

## ny_svm_times {lead}
Evaluate scalability of Nystroem as n_components grows
This can take a while due to the inefficient training phase

## <module>#assign:fig, ax~2 {lead}
Show results
