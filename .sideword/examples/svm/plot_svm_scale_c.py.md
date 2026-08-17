---
style: plain
---

## <module> {doc}

==============================================
Scaling the regularization parameter for SVCs
==============================================

The following example illustrates the effect of scaling the
regularization parameter when using :ref:`svm` for
:ref:`classification <svm_classification>`.
For SVC classification, we are interested in a risk minimization for the
equation:


.. math::

    C \sum_{i=1, n} \mathcal{L} (f(x_i), y_i) + \Omega (w)

where

    - :math:`C` is used to set the amount of regularization
    - :math:`\mathcal{L}` is a `loss` function of our samples
      and our model parameters.
    - :math:`\Omega` is a `penalty` function of our model parameters

If we consider the loss function to be the individual error per
sample, then the data-fit term, or the sum of the error for each sample, will
increase as we add more samples. The penalization term, however, will not
increase.

When using, for example, :ref:`cross validation <cross_validation>`, to
set the amount of regularization with `C`, there will be a
different amount of samples between the main problem and the smaller problems
within the folds of the cross validation.

Since our loss function is dependent on the amount of samples, the latter
will influence the selected value of `C`.
The question that arises is "How do we optimally adjust C to
account for the different amount of training samples?"

In the remainder of this example, we will investigate the effect of scaling
the value of the regularization parameter `C` in regards to the number of
samples for both L1 and L2 penalty. We will generate some synthetic datasets
that are appropriate for each type of regularization.


## <module>#import:sklearn.datasets {lead~1}
Author: Andreas Mueller <amueller@ais.uni-bonn.de>
        Jaques Grobler <jaques.grobler@inria.fr>
License: BSD 3 clause

## <module>#import:sklearn.datasets {lead~2}
L1-penalty case
---------------
In the L1 case, theory says that prediction consistency (i.e. that under
given hypothesis, the estimator learned predicts as well as a model knowing
the true distribution) is not possible because of the bias of the L1. It
does say, however, that model consistency, in terms of finding the right set
of non-zero parameters as well as their signs, can be achieved by scaling
`C`.

We will demonstrate this effect by using a synthetic dataset. This
dataset will be sparse, meaning that only a few features will be informative
and useful for the model.

## <module>#import:sklearn.svm {lead}
Now, we can define a linear SVC with the `l1` penalty.

## <module>#import:numpy {lead}
We will compute the mean test score for different values of `C`.

## <module>#call:results.plot~1 {lead}
plot results without scaling C

## <module>#for:train_size_idx, label in enumerate(labels)~1 {lead}
plot results by scaling C

## rng {lead}
Here, we observe that the cross-validation-error correlates best with the
test-error, when scaling our `C` with the number of samples, `n`.

L2-penalty case
---------------
We can repeat a similar experiment with the `l2` penalty. In this case, we
don't need to use a sparse dataset.

In this case, the theory says that in order to achieve prediction
consistency, the penalty parameter should be kept constant as the number of
samples grow.

So we will repeat the same experiment by creating a linear SVC classifier
with the `l2` penalty and check the test score via cross-validation and
plot the results with and without scaling the parameter `C`.

## <module>#call:results.plot~2 {lead}
plot results without scaling C

## <module>#for:train_size_idx, label in enumerate(labels)~2 {lead}
plot results by scaling C

## <module>#call:plt.show {lead}
So or the L2 penalty case, the best result comes from the case where `C` is
not scaled.
