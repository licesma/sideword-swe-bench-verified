---
style: plain
---

## <module> {doc}

==================
Pipeline ANOVA SVM
==================

This example shows how a feature selection can be easily integrated within
a machine learning pipeline.

We also show that you can easily inspect part of the pipeline.



## <module>#import:sklearn.datasets {lead}
We will start by generating a binary classification dataset. Subsequently, we
will divide the dataset into two subsets.

## <module>#import:sklearn.feature_selection {lead}
A common mistake done with feature selection is to search a subset of
discriminative features on the full dataset, instead of only using the
training set. The usage of scikit-learn :func:`~sklearn.pipeline.Pipeline`
prevents to make such mistake.

Here, we will demonstrate how to build a pipeline where the first step will
be the feature selection.

When calling `fit` on the training data, a subset of feature will be selected
and the index of these selected features will be stored. The feature selector
will subsequently reduce the number of features, and pass this subset to the
classifier which will be trained.

## <module>#import:sklearn.metrics {lead}
Once the training is complete, we can predict on new unseen samples. In this
case, the feature selector will only select the most discriminative features
based on the information stored during training. Then, the data will be
passed to the classifier which will make the prediction.

Here, we show the final metrics via a classification report.

## <module>#expr:anova_svm[-1].coef_ {lead}
Be aware that you can inspect a step in the pipeline. For instance, we might
be interested about the parameters of the classifier. Since we selected
three features, we expect to have three coefficients.

## <module>#call:anova_svm[:-1].inverse_transform {lead}
However, we do not know which features were selected from the original
dataset. We could proceed by several manners. Here, we will invert the
transformation of these coefficients to get information about the original
space.

## <module> {post}
We can see that the features with non-zero coefficients are the selected
features by the first step.
