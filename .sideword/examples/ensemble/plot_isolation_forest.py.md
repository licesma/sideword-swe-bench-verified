---
style: plain
---

## <module> {doc}

==========================================
IsolationForest example
==========================================

An example using :class:`sklearn.ensemble.IsolationForest` for anomaly
detection.

The IsolationForest 'isolates' observations by randomly selecting a feature
and then randomly selecting a split value between the maximum and minimum
values of the selected feature.

Since recursive partitioning can be represented by a tree structure, the
number of splittings required to isolate a sample is equivalent to the path
length from the root node to the terminating node.

This path length, averaged over a forest of such random trees, is a measure
of normality and our decision function.

Random partitioning produces noticeable shorter paths for anomalies.
Hence, when a forest of random trees collectively produce shorter path lengths
for particular samples, they are highly likely to be anomalies.



## X {lead}
Generate train data

## <module>#assign:X~2 {lead}
Generate some regular novel observations

## X_outliers {lead}
Generate some abnormal novel observations

## clf {lead}
fit the model

## <module>#assign:xx, yy {lead}
plot the line, the samples, and the nearest vectors to the plane
