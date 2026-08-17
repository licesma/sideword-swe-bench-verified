---
style: plain
---

## <module> {doc}

=============================
Discrete versus Real AdaBoost
=============================

This example is based on Figure 10.2 from Hastie et al 2009 [1]_ and
illustrates the difference in performance between the discrete SAMME [2]_
boosting algorithm and real SAMME.R boosting algorithm. Both algorithms are
evaluated on a binary classification task where the target Y is a non-linear
function of 10 input features.

Discrete SAMME AdaBoost adapts based on errors in predicted class labels
whereas real SAMME.R uses the predicted class probabilities.

.. [1] T. Hastie, R. Tibshirani and J. Friedman, "Elements of Statistical
    Learning Ed. 2", Springer, 2009.

.. [2] J. Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost", 2009.



## <module>#import:numpy {lead}
Author: Peter Prettenhofer <peter.prettenhofer@gmail.com>,
        Noel Dawe <noel.dawe@gmail.com>

License: BSD 3 clause

## learning_rate {lead}
A learning rate of 1. may not be optimal for both SAMME and SAMME.R
