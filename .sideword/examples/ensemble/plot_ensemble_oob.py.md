---
style: plain
---

## <module> {doc}

=============================
OOB Errors for Random Forests
=============================

The ``RandomForestClassifier`` is trained using *bootstrap aggregation*, where
each new tree is fit from a bootstrap sample of the training observations
:math:`z_i = (x_i, y_i)`. The *out-of-bag* (OOB) error is the average error for
each :math:`z_i` calculated using predictions from the trees that do not
contain :math:`z_i` in their respective bootstrap sample. This allows the
``RandomForestClassifier`` to be fit and validated whilst being trained [1]_.

The example below demonstrates how the OOB error can be measured at the
addition of each new tree during training. The resulting plot allows a
practitioner to approximate a suitable value of ``n_estimators`` at which the
error stabilizes.

.. [1] T. Hastie, R. Tibshirani and J. Friedman, "Elements of Statistical
       Learning Ed. 2", p592-593, Springer, 2009.



## <module>#import:matplotlib.pyplot {lead}
Author: Kian Ho <hui.kian.ho@gmail.com>
        Gilles Louppe <g.louppe@gmail.com>
        Andreas Mueller <amueller@ais.uni-bonn.de>

License: BSD 3 Clause

## <module>#assign:X, y {lead}
Generate a binary classification dataset.

## ensemble_clfs {lead}
NOTE: Setting the `warm_start` construction parameter to `True` disables
support for parallelized ensembles but is necessary for tracking the OOB
error trajectory during training.

## error_rate {lead}
Map a classifier name to a list of (<n_estimators>, <error rate>) pairs.

## min_estimators {lead}
Range of `n_estimators` values to explore.

## oob_error {lead}
Record the OOB error for each `n_estimators=i` setting.

## <module>#for:label, clf_err in error_rate.items() {lead}
Generate the "OOB error rate" vs. "n_estimators" plot.
