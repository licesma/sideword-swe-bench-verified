---
style: plain
---

## <module> {doc}

===============================================================
Partial Dependence and Individual Conditional Expectation Plots
===============================================================

Partial dependence plots show the dependence between the target function [2]_
and a set of features of interest, marginalizing over the values of all other
features (the complement features). Due to the limits of human perception, the
size of the set of features of interest must be small (usually, one or two)
thus they are usually chosen among the most important features.

Similarly, an individual conditional expectation (ICE) plot [3]_
shows the dependence between the target function and a feature of interest.
However, unlike partial dependence plots, which show the average effect of the
features of interest, ICE plots visualize the dependence of the prediction on a
feature for each :term:`sample` separately, with one line per sample.
Only one feature of interest is supported for ICE plots.

This example shows how to obtain partial dependence and ICE plots from a
:class:`~sklearn.neural_network.MLPRegressor` and a
:class:`~sklearn.ensemble.HistGradientBoostingRegressor` trained on the
bike sharing dataset. The example is inspired by [1]_.

.. [1] `Molnar, Christoph. "Interpretable machine learning.
       A Guide for Making Black Box Models Explainable",
       2019. <https://christophm.github.io/interpretable-ml-book/>`_

.. [2] For classification you can think of it as the regression score before
       the link function.

.. [3] :arxiv:`Goldstein, A., Kapelner, A., Bleich, J., and Pitkin, E. (2015).
       "Peeking Inside the Black Box: Visualizing Statistical Learning With Plots of
       Individual Conditional Expectation". Journal of Computational and
       Graphical Statistics, 24(1): 44-65 <1309.6392>`


## <module>#import:sklearn.datasets {lead}
Bike sharing dataset preprocessing
----------------------------------

We will use the bike sharing dataset. The goal is to predict the number of bike
rentals using weather and season data as well as the datetime information.

## <module>#assign:X, y {lead}
Make an explicit copy to avoid "SettingWithCopyWarning" from pandas

## <module>#call:X["weather"].value_counts {lead}
The feature `"weather"` has a particularity: the category `"heavy_rain"` is a rare
category.

## <module>#call:X["weather"].replace {lead}
Because of this rare category, we collapse it into `"rain"`.

## <module>#call:X["year"].value_counts {lead}
We now have a closer look at the `"year"` feature:

## mask_training {lead}
We see that we have data from two years. We use the first year to train the
model and the second year to test the model.

## <module>#call:X_train.info {lead}
We can check the dataset information to see that we have heterogeneous data types. We
have to preprocess the different columns accordingly.

## numerical_features {lead}
From the previous information, we will consider the `category` columns as nominal
categorical features. In addition, we will consider the date and time information as
categorical features as well.

We manually define the columns containing numerical and categorical
features.

## <module>#import:itertools {lead}
Before we go into the details regarding the preprocessing of the different machine
learning pipelines, we will try to get some additional intuition regarding the dataset
that will be helpful to understand the model's statistical performance and results of
the partial dependence analysis.

We plot the average number of bike rentals by grouping the data by season and
by year.

## <module>#for:ax, (idx, df) in zip(axs, average_bike_rentals.groupby("year"))/call:ax.set_xticks {lead}
decorate the plot

## <module>#import:sklearn.compose {lead}
The first striking difference between the train and test set is that the number of
bike rentals is higher in the test set. For this reason, it will not be surprising to
get a machine learning model that underestimates the number of bike rentals. We
also observe that the number of bike rentals is lower during the spring season. In
addition, we see that during working days, there is a specific pattern around 6-7
am and 5-6 pm with some peaks of bike rentals. We can keep in mind these different
insights and use them to understand the partial dependence plot.

Preprocessor for machine-learning models
----------------------------------------

Since we later use two different models, a
:class:`~sklearn.neural_network.MLPRegressor` and a
:class:`~sklearn.ensemble.HistGradientBoostingRegressor`, we create two different
preprocessors, specific for each model.

Preprocessor for the neural network model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

We will use a :class:`~sklearn.preprocessing.QuantileTransformer` to scale the
numerical features and encode the categorical features with a
:class:`~sklearn.preprocessing.OneHotEncoder`.

## <module>#import:sklearn.preprocessing~3 {lead}
Preprocessor for the gradient boosting model
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For the gradient boosting model, we leave the numerical features as-is and only
encode the categorical features using a
:class:`~sklearn.preprocessing.OrdinalEncoder`.

## <module>#import:time {lead}
1-way partial dependence with different models
----------------------------------------------

In this section, we will compute 1-way partial dependence with two different
machine-learning models: (i) a multi-layer perceptron and (ii) a
gradient-boosting model. With these two models, we illustrate how to compute and
interpret both partial dependence plot (PDP) for both numerical and categorical
features and individual conditional expectation (ICE).

Multi-layer perceptron
""""""""""""""""""""""

Let's fit a :class:`~sklearn.neural_network.MLPRegressor` and compute
single-variable partial dependence plots.

## <module>#import:matplotlib.pyplot~2 {lead}
We configured a pipeline using the preprocessor that we created specifically for the
neural network and tuned the neural network size and learning rate to get a reasonable
compromise between training time and predictive performance on a test set.

Importantly, this tabular dataset has very different dynamic ranges for its
features. Neural networks tend to be very sensitive to features with varying
scales and forgetting to preprocess the numeric feature would lead to a very
poor model.

It would be possible to get even higher predictive performance with a larger
neural network but the training would also be significantly more expensive.

Note that it is important to check that the model is accurate enough on a
test set before plotting the partial dependence since there would be little
use in explaining the impact of a given feature on the prediction function of
a model with poor predictive performance. In this regard, our MLP model works
reasonably well.

We will plot the averaged partial dependence.

## features_info#key:features {lead}
features of interest

## features_info#key:kind {lead}
type of partial dependence plot

## features_info#key:categorical_features {lead}
information regarding categorical features

## <module>#import:sklearn.ensemble {lead}
Gradient boosting
"""""""""""""""""

Let's now fit a :class:`~sklearn.ensemble.HistGradientBoostingRegressor` and
compute the partial dependence on the same features. We also use the
specific preprocessor we created for this model.

## <module>#call:print~9 {lead}
Here, we used the default hyperparameters for the gradient boosting model
without any preprocessing as tree-based models are naturally robust to
monotonic transformations of numerical features.

Note that on this tabular dataset, Gradient Boosting Machines are both
significantly faster to train and more accurate than neural networks. It is
also significantly cheaper to tune their hyperparameters (the defaults tend
to work well while this is not often the case for neural networks).

We will plot the partial dependence for some of the numerical and categorical
features.

## <module>#call:print~11 {lead}
Analysis of the plots
"""""""""""""""""""""

We will first look at the PDPs for the numerical features. For both models, the
general trend of the PDP of the temperature is that the number of bike rentals is
increasing with temperature. We can make a similar analysis but with the opposite
trend for the humidity features. The number of bike rentals is decreasing when the
humidity increases. Finally, we see the same trend for the wind speed feature. The
number of bike rentals is decreasing when the wind speed is increasing for both
models. We also observe that :class:`~sklearn.neural_network.MLPRegressor` has much
smoother predictions than :class:`~sklearn.ensemble.HistGradientBoostingRegressor`.

Now, we will look at the partial dependence plots for the categorical features.

We observe that the spring season is the lowest bar for the season feature. With the
weather feature, the rain category is the lowest bar. Regarding the hour feature,
we see two peaks around the 7 am and 6 pm. These findings are in line with the
the observations we made earlier on the dataset.

However, it is worth noting that we are creating potential meaningless
synthetic samples if features are correlated.

ICE vs. PDP
"""""""""""
PDP is an average of the marginal effects of the features. We are averaging the
response of all samples of the provided set. Thus, some effects could be hidden. In
this regard, it is possible to plot each individual response. This representation is
called the Individual Effect Plot (ICE). In the plot below, we plot 50 randomly
selected ICEs for the temperature and humidity features.

## <module>#import:sklearn.base {lead}
We see that the ICE for the temperature feature gives us some additional information:
Some of the ICE lines are flat while some others show a decrease of the dependence
for temperature above 35 degrees Celsius. We observe a similar pattern for the
humidity feature: some of the ICEs lines show a sharp decrease when the humidity is
above 80%.

Not all ICE lines are parallel, this indicates that the model finds
interactions between features. We can repeat the experiment by constraining the
gradient boosting model to not use any interactions between features using the
parameter `interaction_cst`:

## <module>#call:print~14 {lead}
2D interaction plots
--------------------

PDPs with two features of interest enable us to visualize interactions among them.
However, ICEs cannot be plotted in an easy manner and thus interpreted. We will show
the representation of available in
:meth:`~sklearn.inspection.PartialDependenceDisplay.from_estimator` that is a 2D
heatmap.

## <module>#call:print~16 {lead}
The two-way partial dependence plot shows the dependence of the number of bike rentals
on joint values of temperature and humidity.
We clearly see an interaction between the two features. For a temperature higher than
20 degrees Celsius, the humidity has a impact on the number of bike rentals
that seems independent on the temperature.

On the other hand, for temperatures lower than 20 degrees Celsius, both the
temperature and humidity continuously impact the number of bike rentals.

Furthermore, the slope of the of the impact ridge of the 20 degrees Celsius
threshold is very dependent on the humidity level: the ridge is steep under
dry conditions but much smoother under wetter conditions above 70% of humidity.

We now contrast those results with the same plots computed for the model
constrained to learn a prediction function that does not depend on such
non-linear feature interactions.

## <module>#call:print~18 {lead}
The 1D partial dependence plots for the model constrained to not model feature
interactions show local spikes for each features individually, in particular for
for the "humidity" feature. Those spikes might be reflecting a degraded behavior
of the model that attempts to somehow compensate for the forbidden interactions
by overfitting particular training points. Note that the predictive performance
of this model as measured on the test set is significantly worse than that of
the original, unconstrained model.

Also note that the number of local spikes visible on those plots is depends on
the grid resolution parameter of the PD plot itself.

Those local spikes result in a noisily gridded 2D PD plot. It is quite
challenging to tell whether or not there are no interaction between those
features because of the high frequency oscillations in the humidity feature.
However it can clearly be seen that the simple interaction effect observed when
the temperature crosses the 20 degrees boundary is no longer visible for this
model.

The partial dependence between categorical features will provide a discrete
representation that can be shown as a heatmap. For instance the interaction between
the season, the weather, and the target would be as follow:

## <module>#import:numpy~2 {lead}
3D representation
"""""""""""""""""

Let's make the same partial dependence plot for the 2 features interaction,
this time in 3 dimensions.

## <module>#import:mpl_toolkits.mplot3d {lead}
unused but required import for doing 3d projections with matplotlib < 3.2

## <module>#call:ax.view_init {lead}
pretty init view
