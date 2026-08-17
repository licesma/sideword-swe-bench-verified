---
style: plain
---

## <module> {doc}

=============================================
Comparison of kernel ridge regression and SVR
=============================================

Both kernel ridge regression (KRR) and SVR learn a non-linear function by
employing the kernel trick, i.e., they learn a linear function in the space
induced by the respective kernel which corresponds to a non-linear function in
the original space. They differ in the loss functions (ridge versus
epsilon-insensitive loss). In contrast to SVR, fitting a KRR can be done in
closed-form and is typically faster for medium-sized datasets. On the other
hand, the learned model is non-sparse and thus slower than SVR at
prediction-time.

This example illustrates both methods on an artificial dataset, which
consists of a sinusoidal target function and strong noise added to every fifth
datapoint.



## <module> {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD 3 clause

## <module>#import:numpy {lead}
Generate sample data
--------------------

## <module>#assign:y[::5] {lead}
Add noise to targets

## <module>#import:sklearn.model_selection~1 {lead}
Construct the kernel-based regression models
--------------------------------------------

## <module>#import:time {lead}
Compare times of SVR and Kernel Ridge Regression
------------------------------------------------

## <module>#import:matplotlib.pyplot {lead}
Look at the results
-------------------

## <module>#call:plt.figure {lead~1}
The previous figure compares the learned model of KRR and SVR when both
complexity/regularization and bandwidth of the RBF kernel are optimized using
grid-search. The learned functions are very similar; however, fitting KRR is
approximatively 3-4 times faster than fitting SVR (both with grid-search).

Prediction of 100000 target values could be in theory approximately three
times faster with SVR since it has learned a sparse model using only
approximately 1/3 of the training datapoints as support vectors. However, in
practice, this is not necessarily the case because of implementation details
in the way the kernel function is computed for each model that can make the
KRR model as fast or even faster despite computing more arithmetic
operations.

## <module>#call:plt.figure {lead~2}
Visualize training and prediction times
---------------------------------------

## <module>#import:sklearn.model_selection~2 {lead~1}
This figure compares the time for fitting and prediction of KRR and SVR for
different sizes of the training set. Fitting KRR is faster than SVR for
medium-sized training sets (less than a few thousand samples); however, for
larger training sets SVR scales better. With regard to prediction time, SVR
should be faster than KRR for all sizes of the training set because of the
learned sparse solution, however this is not necessarily the case in practice
because of implementation details. Note that the degree of sparsity and thus
the prediction time depends on the parameters epsilon and C of the SVR.

## <module>#import:sklearn.model_selection~2 {lead~2}
Visualize the learning curves
-----------------------------
