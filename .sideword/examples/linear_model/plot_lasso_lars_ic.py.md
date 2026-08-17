---
style: plain
---

## <module> {doc}

==============================================
Lasso model selection via information criteria
==============================================

This example reproduces the example of Fig. 2 of [ZHT2007]_. A
:class:`~sklearn.linear_model.LassoLarsIC` estimator is fit on a
diabetes dataset and the AIC and the BIC criteria are used to select
the best model.

.. note::
    It is important to note that the optimization to find `alpha` with
    :class:`~sklearn.linear_model.LassoLarsIC` relies on the AIC or BIC
    criteria that are computed in-sample, thus on the training set directly.
    This approach differs from the cross-validation procedure. For a comparison
    of the two approaches, you can refer to the following example:
    :ref:`sphx_glr_auto_examples_linear_model_plot_lasso_model_selection.py`.

.. topic:: References

    .. [ZHT2007] :arxiv:`Zou, Hui, Trevor Hastie, and Robert Tibshirani.
       "On the degrees of freedom of the lasso."
       The Annals of Statistics 35.5 (2007): 2173-2192.
       <0712.0881>`


## <module>#import:sklearn.datasets {lead~1}
Author: Alexandre Gramfort
        Guillaume Lemaitre
License: BSD 3 clause

## <module>#import:sklearn.datasets {lead~2}
We will use the diabetes dataset.

## <module>#import:sklearn.preprocessing {lead}
Scikit-learn provides an estimator called
:class:`~sklearn.linear_model.LinearLarsIC` that uses either Akaike's
information criterion (AIC) or the Bayesian information criterion (BIC) to
select the best model. Before fitting
this model, we will scale the dataset.

In the following, we are going to fit two models to compare the values
reported by AIC and BIC.

## zou_et_al_criterion_rescaling {lead}
To be in line with the definition in [ZHT2007]_, we need to rescale the
AIC and the BIC. Indeed, Zou et al. are ignoring some constant terms
compared to the original definition of AIC derived from the maximum
log-likelihood of a linear model. You can refer to
:ref:`mathematical detail section for the User Guide <lasso_lars_ic>`.

## zou_et_al_criterion_rescaling {doc}
Rescale the information criterion to follow the definition of Zou et al.

## <module>#expr:index_alpha_path_aic == index_alpha_path_bic {lead}
Now that we collected the AIC and BIC, we can as well check that the minima
of both criteria happen at the same alpha. Then, we can simplify the
following plot.

## <module>#import:matplotlib.pyplot {lead}
Finally, we can plot the AIC and BIC criterion and the subsequent selected
regularization parameter.
