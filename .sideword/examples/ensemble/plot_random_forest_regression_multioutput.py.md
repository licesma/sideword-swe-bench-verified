---
style: plain
---

## <module> {doc}

============================================================
Comparing random forests and the multi-output meta estimator
============================================================

An example to compare multi-output regression with random forest and
the :ref:`multioutput.MultiOutputRegressor <multiclass>` meta-estimator.

This example illustrates the use of the
:ref:`multioutput.MultiOutputRegressor <multiclass>` meta-estimator
to perform multi-output regression. A random forest regressor is used,
which supports multi-output regression natively, so the results can be
compared.

The random forest regressor will only ever predict values within the
range of observations or closer to zero for each of the targets. As a
result the predictions are biased towards the centre of the circle.

Using a single underlying feature the model learns both the
x and y coordinate as output.



## <module>#import:numpy {lead}
Author: Tim Head <betatim@gmail.com>

License: BSD 3 clause

## rng {lead}
Create a random dataset

## y_multirf {lead}
Predict on new data

## <module>#call:plt.figure {lead}
Plot the results
