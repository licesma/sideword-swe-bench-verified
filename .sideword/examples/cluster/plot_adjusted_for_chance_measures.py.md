---
style: plain
---

## <module> {doc}

==========================================================
Adjustment for chance in clustering performance evaluation
==========================================================

The following plots demonstrate the impact of the number of clusters and
number of samples on various clustering performance evaluation metrics.

Non-adjusted measures such as the V-Measure show a dependency between
the number of clusters and the number of samples: the mean V-Measure
of random labeling increases significantly as the number of clusters is
closer to the total number of samples used to compute the measure.

Adjusted for chance measure such as ARI display some random variations
centered around a mean score of 0.0 for any number of samples and
clusters.

Only adjusted measures can hence safely be used as a consensus index
to evaluate the average stability of clustering algorithms for a given
value of k on various overlapping sub-samples of the dataset.



## <module>#import:numpy {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## uniform_labelings_scores {doc}
Compute score for 2 random uniform cluster labelings.

    Both random labelings have the same number of clusters for each value
    possible value in ``n_clusters_range``.

    When fixed_n_classes is not None the first labeling is considered a ground
    truth class assignment with fixed number of classes.
    

## n_samples {lead}
2 independent random clusterings with equal cluster number

## <module>#assign:n_samples~2 {lead}
Random labeling with varying n_clusters against ground class labels
with fixed number of clusters
