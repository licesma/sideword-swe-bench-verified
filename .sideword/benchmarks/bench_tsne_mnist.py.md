---
style: plain
---

## <module> {doc}

=============================
MNIST dataset T-SNE benchmark
=============================



## <module>#import:os {lead}
License: BSD 3 clause

## load_data {doc}
Load the data, then cache and memmap the train/test split

## load_data#assign:X~2 {lead}
Normalize features

## nn_accuracy {doc}
Accuracy of the first nearest neighbor

## tsne {lead}
Put TSNE in methods

## bhtsne {doc}
Wrapper for the reference lvdmaaten/bhtsne implementation.

## bhtsne#assign:n_iter {lead}
PCA preprocessing is done elsewhere in the benchmark script

## bhtsne#assign:n_iter {trail}
TODO find a way to report the number of iterations
