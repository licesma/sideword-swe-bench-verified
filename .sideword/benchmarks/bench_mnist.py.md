---
style: plain
---

## <module> {doc}

=======================
MNIST dataset benchmark
=======================

Benchmark on the MNIST dataset.  The dataset comprises 70,000 samples
and 784 features. Here, we consider the task of predicting
10 classes -  digits from 0 to 9 from their raw images. By contrast to the
covertype dataset, the feature space is homogeneous.

Example of output :
    [..]

    Classification performance:
    ===========================
    Classifier               train-time   test-time   error-rate
    ------------------------------------------------------------
    MLP_adam                     53.46s       0.11s       0.0224
    Nystroem-SVM                112.97s       0.92s       0.0228
    MultilayerPerceptron         24.33s       0.14s       0.0287
    ExtraTrees                   42.99s       0.57s       0.0294
    RandomForest                 42.70s       0.49s       0.0318
    SampledRBF-SVM              135.81s       0.56s       0.0486
    LinearRegression-SAG         16.67s       0.06s       0.0824
    CART                         20.69s       0.02s       0.1219
    dummy                         0.00s       0.01s       0.8973


## <module>#import:os {lead}
Author: Issam H. Laradji
        Arnaud Joly <arnaud.v.joly@gmail.com>
License: BSD 3 clause

## memory {lead}
Memoize the data extraction and memory map the resulting
train / test splits in readonly mode

## load_data {doc}
Load the data, then cache and memmap the train/test split

## load_data#call:print~1 {lead}
\#####################################################################
Load dataset

## load_data#assign:X~2 {lead}
Normalize features

## load_data#call:print~2 {lead}
Create train-test split (as [Joachims, 2006])
