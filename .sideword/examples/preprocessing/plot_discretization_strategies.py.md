---
style: plain
---

## <module> {doc}

==========================================================
Demonstrating the different strategies of KBinsDiscretizer
==========================================================

This example presents the different strategies implemented in KBinsDiscretizer:

- 'uniform': The discretization is uniform in each feature, which means that
  the bin widths are constant in each dimension.
- quantile': The discretization is done on the quantiled values, which means
  that each bin has approximately the same number of samples.
- 'kmeans': The discretization is based on the centroids of a KMeans clustering
  procedure.

The plot shows the regions where the discretized encoding is constant.



## <module>#import:numpy {lead}
Author: Tom Dupré la Tour
License: BSD 3 clause

## random_state {lead}
construct the datasets

## <module>#for:ds_cnt, X in enumerate(X_list)/for:strategy in strategies {lead}
transform the dataset with KBinsDiscretizer

## horizontal {lead}
horizontal stripes

## vertical {lead}
vertical stripes
