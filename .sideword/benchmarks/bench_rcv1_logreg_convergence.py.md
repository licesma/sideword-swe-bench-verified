---
style: plain
---

## <module> {lead}
Authors: Tom Dupre la Tour <tom.dupre-la-tour@m4x.org>
         Olivier Grisel <olivier.grisel@ensta.org>

License: BSD 3 clause

## get_loss {lead}
compute logistic loss

## bench_one#decorator:m.cache {lead}
We use joblib to cache individual fits. Note that we do not pass the dataset
as argument as the hashing would be too slow, so we assume that the dataset
never changes.

## get_max_squared_sum {doc}
Get the maximum row-wise sum of squares

## ccat_idx {lead}
consider the binary classification problem 'CCAT' vs the rest

## C {lead}
parameters

## sgd_iter_range {lead}
max_iter range

## max_squared_sum {lead}
compute the same step_size than in LR-sag

## X_csc {lead}
We keep only 200 features, to have a dense dataset,
and compare to lightning SAG, which seems incorrect in the sparse case.

## n {lead}
Split training and testing. Switch train and test subset compared to
LYRL2004 split, to have a larger training dataset.
