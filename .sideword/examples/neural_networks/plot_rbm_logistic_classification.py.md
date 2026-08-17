---
style: plain
---

## <module> {doc}

==============================================================
Restricted Boltzmann Machine features for digit classification
==============================================================

For greyscale image data where pixel values can be interpreted as degrees of
blackness on a white background, like handwritten digit recognition, the
Bernoulli Restricted Boltzmann machine model (:class:`BernoulliRBM
<sklearn.neural_network.BernoulliRBM>`) can perform effective non-linear
feature extraction.

In order to learn good latent representations from a small dataset, we
artificially generate more labeled data by perturbing the training data with
linear shifts of 1 pixel in each direction.

This example shows how to build a classification pipeline with a BernoulliRBM
feature extractor and a :class:`LogisticRegression
<sklearn.linear_model.LogisticRegression>` classifier. The hyperparameters
of the entire model (learning rate, hidden layer size, regularization)
were optimized by grid search, but the search is not reproduced here because
of runtime constraints.

Logistic regression on raw pixel values is presented for comparison. The
example shows that the features extracted by the BernoulliRBM help improve the
classification accuracy.


## <module>#import:numpy {lead}
Authors: Yann N. Dauphin, Vlad Niculae, Gabriel Synnaeve
License: BSD

## nudge_dataset {lead}
\#############################################################################
Setting up

## nudge_dataset {doc}

    This produces a dataset 5 times bigger than the original one,
    by moving the 8x8 images in X around by 1px to left, right, down, up
    

## <module>#assign:X, y {lead}
Load Data

## <module>#assign:X~2 {trail}
0-1 scaling

## logistic {lead}
Models we will use

## <module>#assign:rbm.learning_rate {lead~1}
\#############################################################################
Training

## <module>#assign:rbm.learning_rate {lead~2}
Hyper-parameters. These were set by cross-validation,
using a GridSearchCV. Here we are not performing cross-validation to
save time.

## <module>#assign:rbm.n_components {lead}
More components tend to give better prediction performance, but larger
fitting time

## <module>#call:rbm_features_classifier.fit {lead}
Training RBM-Logistic Pipeline

## raw_pixel_classifier {lead}
Training the Logistic regression classifier directly on the pixel

## Y_pred {lead}
\#############################################################################
Evaluation

## <module>#call:plt.figure {lead}
\#############################################################################
Plotting
