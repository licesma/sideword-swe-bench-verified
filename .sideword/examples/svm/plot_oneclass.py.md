---
style: plain
---

## <module> {doc}

==========================================
One-class SVM with non-linear kernel (RBF)
==========================================

An example using a one-class SVM for novelty detection.

:ref:`One-class SVM <svm_outlier_detection>` is an unsupervised
algorithm that learns a decision function for novelty detection:
classifying new data as similar or different to the training set.



## X {lead}
Generate train data

## <module>#assign:X~2 {lead}
Generate some regular novel observations

## X_outliers {lead}
Generate some abnormal novel observations

## clf {lead}
fit the model

## Z {lead}
plot the line, the points, and the nearest vectors to the plane
