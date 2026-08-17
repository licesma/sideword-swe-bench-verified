---
style: plain
---

## <module> {doc}

==========================================
IsolationForest benchmark
==========================================
A test of IsolationForest on classical anomaly detection datasets.

The benchmark is run as follows:
1. The dataset is randomly split into a training set and a test set, both
assumed to contain outliers.
2. Isolation Forest is trained on the training set.
3. The ROC curve is computed on the test set using the knowledge of the labels.

Note that the smtp dataset contains a very small proportion of outliers.
Therefore, depending on the seed of the random number generator, randomly
splitting the data set might lead to a test set containing no outliers. In this
case a warning is raised when computing the ROC curve.


## print_outlier_ratio {doc}

    Helper function to show the distinct value count of element in the target.
    Useful indicator for the datasets used in bench_isolation_forest.py.
    

## with_decision_function_histograms {lead}
Set this to true for plotting score histograms for each dataset:

## datasets {lead}
datasets available = ['http', 'smtp', 'SA', 'SF', 'shuttle', 'forestcover']

## <module>#for:dat in datasets {lead}
Loop over all datasets for fitting and scoring the estimator:

## <module>#for:dat in datasets/call:print~1 {lead}
Loading and vectorizing the data:

## s {lead}
we remove data with label 4
normal data are then those of class 1

## <module>#for:dat in datasets/if:dat == "forestcover"/assign:s {lead}
normal data are those with attribute 2
abnormal those with attribute 4

## scoring {trail}
the lower, the more abnormal

## predict_time {lead}
Show ROC Curves

## <module>#for:dat in datasets/call:print~6 {lead}
Print AUC score and train/test time:
