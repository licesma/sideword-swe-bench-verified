---
style: plain
---

## <module> {doc}

==========================
Model Complexity Influence
==========================

Demonstrate how model complexity influences both prediction accuracy and
computational performance.

The dataset is the Boston Housing dataset (resp. 20 Newsgroups) for
regression (resp. classification).

For each class of models we make the model complexity vary through the choice
of relevant model parameters and measure the influence on both computational
performance (latency) and predictive power (MSE or Hamming Loss).


## <module>#import:time {lead}
Author: Eustache Diemert <eustache@diemert.fr>
License: BSD 3 clause

## <module>#call:np.random.seed {lead~1}
\#############################################################################
Routines

## <module>#call:np.random.seed {lead~2}
Initialize random generator

## generate_data {doc}
Generate regression/classification data.

## benchmark_influence {doc}

    Benchmark influence of :changing_param: on both MSE and latency.
    

## plot_influence {doc}

    Plot influence of model complexity on both accuracy and latency.
    

## regression_data {lead}
\#############################################################################
Main code
