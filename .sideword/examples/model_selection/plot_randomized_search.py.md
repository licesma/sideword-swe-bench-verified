---
style: plain
---

## <module> {doc}

=========================================================================
Comparing randomized search and grid search for hyperparameter estimation
=========================================================================

Compare randomized search and grid search for optimizing hyperparameters of a
linear SVM with SGD training.
All parameters that influence the learning are searched simultaneously
(except for the number of estimators, which poses a time / quality tradeoff).

The randomized search and the grid search explore exactly the same space of
parameters. The result in parameter settings is quite similar, while the run
time for randomized search is drastically lower.

The performance is may slightly worse for the randomized search, and is likely
due to a noise effect and would not carry over to a held-out test set.

Note that in practice, one would not search over this many different parameters
simultaneously using grid search, but pick only the ones deemed most important.



## <module>#assign:X, y {lead}
get some data

## clf {lead}
build a classifier

## report {lead}
Utility function to report best scores

## param_dist {lead}
specify parameters and distributions to sample from

## n_iter_search {lead}
run randomized search

## param_grid {lead}
use a full grid over all parameters

## grid_search {lead}
run grid search
