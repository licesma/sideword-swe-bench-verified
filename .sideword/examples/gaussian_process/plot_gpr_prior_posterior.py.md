---
style: plain
---

## <module> {doc}

==========================================================================
Illustration of prior and posterior Gaussian process for different kernels
==========================================================================

This example illustrates the prior and posterior of a GPR with different
kernels. Mean, standard deviation, and 10 samples are shown for both prior
and posterior.


## <module>#import:numpy {lead}
Authors: Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>

License: BSD 3 clause

## gp {lead}
Specify Gaussian Process

## <module>#for:fig_index, kernel in enumerate(kernels)/call:plt.figure {lead}
Plot prior

## rng {lead}
Generate data and fit GP

## <module>#for:fig_index, kernel in enumerate(kernels)/call:plt.subplot~2 {lead}
Plot posterior
