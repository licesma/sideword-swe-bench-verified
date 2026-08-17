---
style: plain
---

## <module> {doc}

To run this, you'll need to have installed.

  * glmnet-python
  * scikit-learn (of course)

Does two benchmarks

First, we fix a training set and increase the number of
samples. Then we plot the computation time as function of
the number of samples.

In the second benchmark, we increase the number of dimensions of the
training set. Then we plot the computation time as function of
the number of dimensions.

In both cases, only 10% of the features are informative.


## alpha {post}
alpha = 0.01

## bench#assign:tstart {lead}
start time

## bench#assign:delta {post}
stop time

## <module>#if:__name__ == "__main__"/import:matplotlib.pyplot {lead}
Delayed import of matplotlib.pyplot

## <module>#if:__name__ == "__main__"/assign:scikit_results~2 {lead}
now do a benchmark where the number of points is fixed
and the variable is the number of features
