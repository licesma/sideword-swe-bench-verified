---
style: plain
---

## <module> {doc}

==============================================
L1 Penalty and Sparsity in Logistic Regression
==============================================

Comparison of the sparsity (percentage of zero coefficients) of solutions when
L1, L2 and Elastic-Net penalty are used for different values of C. We can see
that large values of C give more freedom to the model.  Conversely, smaller
values of C constrain the model more. In the L1 penalty case, this leads to
sparser solutions. As expected, the Elastic-Net penalty sparsity is between
that of L1 and L2.

We classify 8x8 images of digits into two classes: 0-4 against 5-9.
The visualization shows coefficients of the models for varying C.



## <module>#import:numpy {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Andreas Mueller <amueller@ais.uni-bonn.de>
License: BSD 3 clause

## y {lead}
classify small against large digits

## l1_ratio {trail}
L1 weight in the Elastic-Net regularization

## <module>#for:i, (C, axes_row) in enumerate(zip((1, 0.1, 0.01), axes)) {lead}
Set regularization parameter

## clf_l1_LR {lead}
turn down tolerance for short training time

## sparsity_l1_LR {lead}
coef_l1_LR contains zeros due to the
L1 sparsity inducing norm
