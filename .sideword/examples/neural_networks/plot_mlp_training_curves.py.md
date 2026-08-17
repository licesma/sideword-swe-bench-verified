---
style: plain
---

## <module> {doc}

========================================================
Compare Stochastic learning strategies for MLPClassifier
========================================================

This example visualizes some training loss curves for different stochastic
learning strategies, including SGD and Adam. Because of time-constraints, we
use several small datasets, for which L-BFGS might be more suitable. The
general trend shown in these examples seems to carry over to larger datasets,
however.

Note that those results can be highly dependent on the value of
``learning_rate_init``.



## params {lead}
different learning rate schedules and momentum parameters

## plot_on_dataset#call:print {lead}
for each dataset, plot learning for each learning strategy

## plot_on_dataset#if:name == "digits"/assign:max_iter {lead}
digits is larger but converges fairly quickly

## plot_on_dataset#for:label, param in zip(labels, params)/with:warnings.catch_warnings() {lead}
some parameter combinations will not converge as can be seen on the
plots so they are ignored here

## iris {lead}
load / generate some toy datasets
