---
style: plain
---

## <module> {doc}

====================================
Demonstration of k-means assumptions
====================================

This example is meant to illustrate situations where k-means will produce
unintuitive and possibly unexpected clusters. In the first three plots, the
input data does not conform to some implicit assumption that k-means makes and
undesirable clusters are produced as a result. In the last plot, k-means
returns intuitive clusters despite unevenly sized blobs.


## <module>#import:numpy {lead}
Author: Phil Roth <mr.phil.roth@gmail.com>
License: BSD 3 clause

## y_pred {lead}
Incorrect number of clusters

## transformation {lead}
Anisotropicly distributed data

## <module>#assign:X_varied, y_varied {lead}
Different variance

## X_filtered {lead}
Unevenly sized blobs
