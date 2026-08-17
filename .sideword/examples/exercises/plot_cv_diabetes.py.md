---
style: plain
---

## <module> {doc}

===============================================
Cross-validation on diabetes Dataset Exercise
===============================================

A tutorial exercise which uses cross-validation with linear models.

This exercise is used in the :ref:`cv_estimators_tut` part of the
:ref:`model_selection_tut` section of the :ref:`stat_learn_tut_index`.



## <module>#import:matplotlib.pyplot {lead}
Load dataset and apply GridSearchCV
-----------------------------------

## <module>#call:plt.figure().set_size_inches {lead}
Plot error lines showing +/- std. errors of the scores
------------------------------------------------------

## <module>#call:plt.fill_between {lead}
alpha=0.2 controls the translucency of the fill color

## <module>#import:sklearn.linear_model~2 {lead~1}
Bonus: how much can you trust the selection of alpha?
-----------------------------------------------------

## <module>#import:sklearn.linear_model~2 {lead~2}
To answer this question we use the LassoCV object that sets its alpha
parameter automatically from the data by internal cross-validation (i.e. it
performs cross-validation on the training data it receives).
We use external cross-validation to see how much the automatically obtained
alphas differ across different cross-validation folds.
