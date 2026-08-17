---
style: plain
---

## <module> {doc}

=====================================================
Multiclass sparse logisitic regression on newgroups20
=====================================================

Comparison of multinomial logistic L1 vs one-versus-rest L1 logistic regression
to classify documents from the newgroups20 dataset. Multinomial logistic
regression yields more accurate results and is faster to train on the larger
scale dataset.

Here we use the l1 sparsity that trims the weights of not informative
features to zero. This is good if the goal is to extract the strongly
discriminative vocabulary of each class. If the goal is to get the best
predictive accuracy, it is better to use the non sparsity-inducing l2 penalty
instead.

A more traditional (and possibly better) way to predict on a sparse subset of
input features would be to use univariate feature selection followed by a
traditional (l2-penalised) logistic regression model.


## <module>#call:print~1/arg:__doc__ {post}
Author: Arthur Mensch

## solver {lead}
We use SAGA solver

## n_samples {lead}
Turn down for faster run time

## <module>#assign:X, y {lead}
Memorized fetch_rcv1 for faster access

## accuracies {lead}
Add initial chance-level values for plotting purpose

## <module>#for:model in models~1/for:this_max_iter in model_params['iters'] {lead}
Small number of epochs for fast runtime
