---
style: plain
---

## <module> {doc}

=========================
Kernel Density Estimation
=========================

This example shows how kernel density estimation (KDE), a powerful
non-parametric density estimation technique, can be used to learn
a generative model for a dataset.  With this generative model in place,
new samples can be drawn.  These new samples reflect the underlying model
of the data.



## digits {lead}
load the data

## pca {lead}
project the 64-dimensional data to a lower dimension

## params {lead}
use grid search cross-validation to optimize the bandwidth

## kde {lead}
use the best estimator to compute the kernel density estimate

## new_data {lead}
sample 44 new points from the data

## <module>#assign:new_data~3 {lead}
turn data into a 4x11 grid

## <module>#assign:fig, ax {lead}
plot real digits and resampled digits
