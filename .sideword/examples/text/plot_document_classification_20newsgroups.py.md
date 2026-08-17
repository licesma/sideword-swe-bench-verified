---
style: plain
---

## <module> {doc}

======================================================
Classification of text documents using sparse features
======================================================

This is an example showing how scikit-learn can be used to classify documents
by topics using a bag-of-words approach. This example uses a scipy.sparse
matrix to store the features and demonstrates various classifiers that can
efficiently handle sparse matrices.

The dataset used in this example is the 20 newsgroups dataset. It will be
automatically downloaded, then cached.

The bar plot indicates the accuracy, training time (normalized) and test time
(normalized) of each classifier.



## <module>#import:__future__ {lead}
Author: Peter Prettenhofer <peter.prettenhofer@gmail.com>
        Olivier Grisel <olivier.grisel@ensta.org>
        Mathieu Blondel <mathieu@mblondel.org>
        Lars Buitinck
License: BSD 3 clause

## <module>#call:logging.basicConfig {lead}
Display progress logs on stdout

## op {lead}
parse commandline arguments

## argv {lead}
work-around for Jupyter notebook and IPython console

## <module>#if:opts.all_categories {lead}
\#############################################################################
Load some categories from the training set

## target_names {lead}
order of labels in `target_names` can be different from `categories`

## <module>#assign:y_train, y_test {lead}
split a training set and a test set

## <module>#if:opts.use_hashing~2 {lead}
mapping from integer feature name to original token string

## <module>#if:opts.select_chi2/if:feature_names/assign:feature_names {lead}
keep selected feature names

## trim {doc}
Trim string to fit on terminal (assuming 80-column display)

## benchmark {lead}
\#############################################################################
Benchmark classifiers

## <module>#for:penalty in ["l2", "l1"]/call:results.append~1 {lead}
Train Liblinear model

## <module>#for:penalty in ["l2", "l1"]/call:results.append~2 {lead}
Train SGD model

## <module>#call:print~18 {lead}
Train SGD with Elastic Net penalty

## <module>#call:print~20 {lead}
Train NearestCentroid without threshold

## <module>#call:print~22 {lead}
Train sparse Naive Bayes classifiers

## <module>#call:results.append~6 {lead}
The smaller C, the stronger the regularization.
The more regularization, the more sparsity.

## indices {lead}
make some plots
