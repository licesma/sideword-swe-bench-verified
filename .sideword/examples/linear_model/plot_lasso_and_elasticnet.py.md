---
style: plain
---

## <module> {doc}

========================================
Lasso and Elastic Net for Sparse Signals
========================================

Estimates Lasso and Elastic-Net regression models on a manually generated
sparse signal corrupted with an additive noise. Estimated coefficients are
compared with the ground-truth.



## <module>#call:np.random.seed {lead}
\#############################################################################
Generate some sparse data to play with

## <module>#assign:coef[inds[10:]] {trail}
sparsify coef

## <module>#assign:y~2 {lead}
add noise

## n_samples {lead}
Split data in train set and test set

## <module>#import:sklearn.linear_model~1 {lead}
\#############################################################################
Lasso

## <module>#import:sklearn.linear_model~2 {lead}
\#############################################################################
ElasticNet
