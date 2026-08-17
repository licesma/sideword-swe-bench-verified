---
style: plain
---

## <module> {doc}

=====================================
SGDOneClassSVM benchmark
=====================================
This benchmark compares the :class:`SGDOneClassSVM` with :class:`OneClassSVM`.
The former is an online One-Class SVM implemented with a Stochastic Gradient
Descent (SGD). The latter is based on the LibSVM implementation. The
complexity of :class:`SGDOneClassSVM` is linear in the number of samples
whereas the one of :class:`OneClassSVM` is at best quadratic in the number of
samples. We here compare the performance in terms of AUC and training time on
classical anomaly detection datasets.

The :class:`OneClassSVM` is applied with a Gaussian kernel and we therefore
use a kernel approximation prior to the application of :class:`SGDOneClassSVM`.


## print_outlier_ratio {doc}

    Helper function to show the distinct value count of element in the target.
    Useful indicator for the datasets used in bench_isolation_forest.py.
    

## n_axis {lead}
for roc curve computation

## novelty_detection {trail}
if False, training set polluted by outliers

## <module>#for:dat, dataset_name in enumerate(datasets)/if:dataset_name in ["http", "smtp", "SA", "SF"] {lead}
Loading datasets

## s {lead}
normal data are those with attribute 2
abnormal those with attribute 4

## <module>#for:dat, dataset_name in enumerate(datasets)/if:dataset_name == "SF" {lead}
Vectorizing data

## lb {lead}
Casting type of X (object) as string is needed for string categorical
features to apply LabelBinarizer

## <module>#for:dat, dataset_name in enumerate(datasets)/if:dataset_name == "SA"~1/assign:x1 {lead}
Casting type of X (object) as string is needed for string categorical
features to apply LabelBinarizer

## <module>#for:dat, dataset_name in enumerate(datasets)/if:dataset_name == "SA"~2 {trail}
LibSVM too long with n_samples // 2

## gamma {trail}
OCSVM default parameter

## scoring {lead}
scoring such that the lower, the more normal

## <module>#for:dat, dataset_name in enumerate(datasets)/for:random_state in random_states/assign:scoring~2 {lead}
scoring such that the lower, the more normal

## fit_time_libsvm_all {lead}
-------- Plotting bar charts -------------

## autolabel_auc {doc}
Attach a text label above each bar displaying its height.

## autolabel_time {doc}
Attach a text label above each bar displaying its height.
