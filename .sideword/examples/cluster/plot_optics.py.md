---
style: plain
---

## <module> {doc}

===================================
Demo of OPTICS clustering algorithm
===================================

.. currentmodule:: sklearn

Finds core samples of high density and expands clusters from them.
This example uses data that is generated so that the clusters have
different densities.
The :class:`~cluster.OPTICS` is first used with its Xi cluster detection
method, and then setting specific thresholds on the reachability, which
corresponds to :class:`~cluster.DBSCAN`. We can see that the different
clusters of OPTICS's Xi method can be recovered with different choices of
thresholds in DBSCAN.



## <module>#import:sklearn.cluster {lead}
Authors: Shane Grigsby <refuge@rocktalus.com>
         Adrin Jalali <adrin.jalali@gmail.com>
License: BSD 3 clause

## <module>#call:np.random.seed {lead}
Generate sample data

## <module>#call:clust.fit {lead}
Run the fit

## colors {lead}
Reachability plot

## <module>#assign:colors~2 {lead}
OPTICS

## <module>#assign:colors~3 {lead}
DBSCAN at 0.5

## <module>#assign:colors~4 {lead}
DBSCAN at 2.
