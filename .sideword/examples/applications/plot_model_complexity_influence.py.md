---
style: plain
---

## <module> {doc}

==========================
Model Complexity Influence
==========================

Demonstrate how model complexity influences both prediction accuracy and
computational performance.

We will be using two datasets:
    - :ref:`diabetes_dataset` for regression.
      This dataset consists of 10 measurements taken from diabetes patients.
      The task is to predict disease progression;
    - :ref:`20newsgroups_dataset` for classification. This dataset consists of
      newsgroup posts. The task is to predict on which topic (out of 20 topics)
      the post is written about.

We will model the complexity influence on three different estimators:
    - :class:`~sklearn.linear_model.SGDClassifier` (for classification data)
      which implements stochastic gradient descent learning;

    - :class:`~sklearn.svm.NuSVR` (for regression data) which implements
      Nu support vector regression;

    - :class:`~sklearn.ensemble.GradientBoostingRegressor` builds an additive
      model in a forward stage-wise fashion. Notice that
      :class:`~sklearn.ensemble.HistGradientBoostingRegressor` is much faster
      than :class:`~sklearn.ensemble.GradientBoostingRegressor` starting with
      intermediate datasets (`n_samples >= 10_000`), which is not the case for
      this example.


We make the model complexity vary through the choice of relevant model
parameters in each of our selected models. Next, we will measure the influence
on both computational performance (latency) and predictive power (MSE or
Hamming Loss).



## <module>#import:time {lead}
Authors: Eustache Diemert <eustache@diemert.fr>
         Maria Telenczuk <https://github.com/maikia>
         Guillaume Lemaitre <g.lemaitre58@gmail.com>
License: BSD 3 clause

## <module>#call:np.random.seed {lead}
Initialize random generator

## generate_data {lead}
\#############################################################################
Load the data
-------------

First we load both datasets.

.. note:: We are using
   :func:`~sklearn.datasets.fetch_20newsgroups_vectorized` to download 20
   newsgroups dataset. It returns ready-to-use features.

.. note:: ``X`` of the 20 newsgroups dataset is a sparse matrix while ``X``
   of diabetes dataset is a numpy array.


## generate_data {doc}
Generate regression/classification data.

## generate_data#if:case == "regression"/elif:case == "classification"/assign:train_size {trail}
to make the example run faster

## benchmark_influence {lead}
\#############################################################################
Benchmark influence
-------------------
Next, we can calculate the influence of the parameters on the given
estimator. In each round, we will set the estimator with the new value of
``changing_param`` and we will be collecting the prediction times, prediction
performance and complexities to see how those changes affect the estimator.
We will calculate the complexity using ``complexity_computer`` passed as a
parameter.


## benchmark_influence {doc}

    Benchmark influence of `changing_param` on both MSE and latency.
    

## _count_nonzero_coefficients {lead}
\#############################################################################
Choose parameters
-----------------

We choose the parameters for each of our estimators by making
a dictionary with all the necessary values.
``changing_param`` is the name of the parameter which will vary in each
estimator.
Complexity will be defined by the ``complexity_label`` and calculated using
`complexity_computer`.
Also note that depending on the estimator type we are passing
different data.


## plot_influence {lead}
\#############################################################################
Run the code and plot the results
---------------------------------

We defined all the functions required to run our benchmark. Now, we will loop
over the different configurations that we defined previously. Subsequently,
we can analyze the plots obtained from the benchmark:
Relaxing the `L1` penalty in the SGD classifier reduces the prediction error
but leads to an increase in the training time.
We can draw a similar analysis regarding the training time which increases
with the number of support vectors with a Nu-SVR. However, we observed that
there is an optimal number of support vectors which reduces the prediction
error. Indeed, too few support vectors lead to an under-fitted model while
too many support vectors lead to an over-fitted model.
The exact same conclusion can be drawn for the gradient-boosting model. The
only the difference with the Nu-SVR is that having too many trees in the
ensemble is not as detrimental.


## plot_influence {doc}

    Plot influence of model complexity on both accuracy and latency.
    

## plot_influence#assign:ax1 {lead}
first axes (prediction error)

## plot_influence#assign:ax2 {lead}
second axes (latency)

## <module> {post}
\#############################################################################
Conclusion
----------

As a conclusion, we can deduce the following insights:

* a model which is more complex (or expressive) will require a larger
  training time;
* a more complex model does not guarantee to reduce the prediction error.

These aspects are related to model generalization and avoiding model
under-fitting or over-fitting.
