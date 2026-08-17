---
style: plain
---

## <module> {doc}

=============================
Discrete versus Real AdaBoost
=============================

This notebook is based on Figure 10.2 from Hastie et al 2009 [1]_ and
illustrates the difference in performance between the discrete SAMME [2]_
boosting algorithm and real SAMME.R boosting algorithm. Both algorithms are
evaluated on a binary classification task where the target Y is a non-linear
function of 10 input features.

Discrete SAMME AdaBoost adapts based on errors in predicted class labels
whereas real SAMME.R uses the predicted class probabilities.

.. [1] T. Hastie, R. Tibshirani and J. Friedman, "Elements of Statistical
    Learning Ed. 2", Springer, 2009.

.. [2] J Zhu, H. Zou, S. Rosset, T. Hastie, "Multi-class AdaBoost",
    Statistics and Its Interface, 2009.



## <module> {lead}
Preparing the data and baseline models
--------------------------------------
We start by generating the binary classification dataset
used in Hastie et al. 2009, Example 10.2.

## <module>#import:sklearn {lead}
Authors: Peter Prettenhofer <peter.prettenhofer@gmail.com>,
         Noel Dawe <noel.dawe@gmail.com>

License: BSD 3 clause

## n_estimators {lead}
Now, we set the hyperparameters for our AdaBoost classifiers.
Be aware, a learning rate of 1.0 may not be optimal for both SAMME and SAMME.R

## <module>#import:sklearn.model_selection {lead}
We split the data into a training and a test set.
Then, we train our baseline classifiers, a `DecisionTreeClassifier` with `depth=9`
and a "stump" `DecisionTreeClassifier` with `depth=1` and compute the test error.

## <module>#import:sklearn.ensemble {lead}
Adaboost with discrete SAMME and real SAMME.R
---------------------------------------------
We now define the discrete and real AdaBoost classifiers
and fit them to the training set.

## <module>#import:numpy {lead}
Now, let's compute the test error of the discrete and
real AdaBoost classifiers for each new stump in `n_estimators`
added to the ensemble.

## <module>#import:matplotlib.pyplot {lead}
Plotting the results
--------------------
Finally, we plot the train and test errors of our baselines
and of the discrete and real AdaBoost classifiers

## <module>#call:plt.show {post}

Concluding remarks
------------------

We observe that the error rate for both train and test sets of real AdaBoost
is lower than that of discrete AdaBoost.
