---
style: plain
---

## <module> {doc}

=================================
Combine predictors using stacking
=================================

.. currentmodule:: sklearn

Stacking refers to a method to blend estimators. In this strategy, some
estimators are individually fitted on some training data while a final
estimator is trained using the stacked predictions of these base estimators.

In this example, we illustrate the use case in which different regressors are
stacked together and a final linear penalized regressor is used to output the
prediction. We compare the performance of each individual regressor with the
stacking strategy. Stacking slightly improves the overall performance.



## <module> {lead}
Authors: Guillaume Lemaitre <g.lemaitre58@gmail.com>
         Maria Telenczuk    <https://github.com/maikia>
License: BSD 3 clause

## <module>#import:numpy {lead}
Download the dataset
\#####################

We will use the `Ames Housing`_ dataset which was first compiled by Dean De Cock
and became better known after it was used in Kaggle challenge. It is a set
of 1460 residential homes in Ames, Iowa, each described by 80 features. We
will use it to predict the final logarithmic price of the houses. In this
example we will use only 20 most interesting features chosen using
GradientBoostingRegressor() and limit number of entries (here we won't go
into the details on how to select the most interesting features).

The Ames housing dataset is not shipped with scikit-learn and therefore we
will fetch it from `OpenML`_.

.. _`Ames Housing`: http://jse.amstat.org/v19n3/decock.pdf
.. _`OpenML`: https://www.openml.org/d/42165

## <module>#import:sklearn.compose~1 {lead}
Make pipeline to preprocess the data
\#####################################

Before we can use Ames dataset we still need to do some preprocessing.
First, we will select the categorical and numerical columns of the dataset to
construct the first step of the pipeline.

## <module>#import:sklearn.compose~2 {lead}
Then, we will need to design preprocessing pipelines which depends on the
ending regressor. If the ending regressor is a linear model, one needs to
one-hot encode the categories. If the ending regressor is a tree-based model
an ordinal encoder will be sufficient. Besides, numerical values need to be
standardized for a linear model while the raw numerical data can be treated
as is by a tree-based model. However, both models need an imputer to
handle missing values.

We will first design the pipeline required for the tree-based models.

## <module>#import:sklearn.preprocessing~2 {lead}
Then, we will now define the preprocessor used when the ending regressor
is a linear model.

## <module>#import:sklearn.linear_model~1 {lead}
Stack of predictors on a single data set
\#########################################

It is sometimes tedious to find the model which will best perform on a given
dataset. Stacking provide an alternative by combining the outputs of several
learners, without the need to choose a model specifically. The performance of
stacking is usually close to the best model and sometimes it can outperform
the prediction performance of each individual model.

Here, we combine 3 learners (linear and non-linear) and use a ridge regressor
to combine their outputs together.

.. note::
   Although we will make new pipelines with the processors which we wrote in
   the previous section for the 3 learners, the final estimator
   :class:`~sklearn.linear_model.RidgeCV()` does not need preprocessing of
   the data as it will be fed with the already preprocessed output from the 3
   learners.

## <module>#import:time {lead}
Measure and plot the results
\#############################

Now we can use Ames Housing dataset to make the predictions. We check the
performance of each individual predictor as well as of the stack of the
regressors.

## <module> {post}
The stacked regressor will combine the strengths of the different regressors.
However, we also see that training the stacked regressor is much more
computationally expensive.
