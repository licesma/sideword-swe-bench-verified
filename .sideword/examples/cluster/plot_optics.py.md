---
style: plain
---

## <module> {doc}

===================================
Demo of OPTICS clustering algorithm
===================================

Finds core samples of high density and expands clusters from them.
This example uses data that is generated so that the clusters have
different densities.

The clustering is first used in its automatic settings, which is the
:class:`sklearn.cluster.OPTICS` algorithm, and then setting specific
thresholds on the reachability, which corresponds to DBSCAN.

We can see that the different clusters of OPTICS can be recovered with
different choices of thresholds in DBSCAN.



## <module> {lead}
Authors: Shane Grigsby <refuge@rocktalus.com>
         Amy X. Zhang <axz@mit.edu>
License: BSD 3 clause

## <module>#call:np.random.seed {lead}
Generate sample data

## <module>#call:clust.fit {lead}
Run the fit

## color {lead}
Reachability plot

## <module>#assign:color~2 {lead}
OPTICS

## <module>#assign:color~3 {lead}
DBSCAN at 0.25

## <module>#assign:color~4 {lead}
DBSCAN at 0.75
