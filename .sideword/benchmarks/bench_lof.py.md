---
style: plain
---

## <module> {doc}

============================
LocalOutlierFactor benchmark
============================

A test of LocalOutlierFactor on classical anomaly detection datasets.

Note that LocalOutlierFactor is not meant to predict on a test set and its
performance is assessed in an outlier detection context:
1. The model is trained on the whole dataset which is assumed to contain
outliers.
2. The ROC curve is computed on the same dataset using the knowledge of the
labels.
In this context there is no need to shuffle the dataset because the model
is trained and tested on the whole dataset. The randomness of this benchmark
is only caused by the random selection of anomalies in the SA dataset.



## random_state {trail}
to control the random selection of anomalies in SA

## datasets {lead}
datasets available: ['http', 'smtp', 'SA', 'SF', 'shuttle', 'forestcover']

## <module>#for:dataset_name in datasets/call:print~1 {lead}
loading and vectorization

## s {lead}
we remove data with label 4
normal data are then those of class 1

## <module>#for:dataset_name in datasets/if:dataset_name == 'forestcover'/assign:s {lead}
normal data are those with attribute 2
abnormal those with attribute 4

## scoring {trail}
the lower, the more normal
