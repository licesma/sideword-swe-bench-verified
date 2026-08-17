---
style: plain
---

## <module> {doc}

===================================
Column Transformer with Mixed Types
===================================

This example illustrates how to apply different preprocessing and
feature extraction pipelines to different subsets of features,
using :class:`sklearn.compose.ColumnTransformer`.
This is particularly handy for the case of datasets that contain
heterogeneous data types, since we may want to scale the
numeric features and one-hot encode the categorical ones.

In this example, the numeric data is standard-scaled after
mean-imputation, while the categorical data is one-hot
encoded after imputing missing values with a new category
(``'missing'``).

Finally, the preprocessing pipeline is integrated in a
full prediction pipeline using :class:`sklearn.pipeline.Pipeline`,
together with a simple classification model.


## <module>#import:numpy {lead}
Author: Pedro Morales <part.morales@gmail.com>

License: BSD 3 clause

## <module>#assign:X, y {lead}
Load data from https://www.openml.org/d/40945

## numeric_features {lead~1}
Alternatively X and y can be obtained directly from the frame attribute:
X = titanic.frame.drop('survived', axis=1)
y = titanic.frame['survived']

## numeric_features {lead~2}
We will train our classifier with the following features:
Numeric Features:
- age: float.
- fare: float.
Categorical Features:
- embarked: categories encoded as strings {'C', 'S', 'Q'}.
- sex: categories encoded as strings {'female', 'male'}.
- pclass: ordinal integers {1, 2, 3}.

## numeric_features {lead~3}
We create the preprocessing pipelines for both numeric and categorical data.

## clf {lead}
Append classifier to preprocessing pipeline.
Now we have a full prediction pipeline.

## param_grid {lead}
\##############################################################################
Using the prediction pipeline in a grid search
\##############################################################################
Grid search can also be performed on the different preprocessing steps
defined in the ``ColumnTransformer`` object, together with the classifier's
hyperparameters as part of the ``Pipeline``.
We will search for both the imputer strategy of the numeric preprocessing
and the regularization parameter of the logistic regression using
:class:`sklearn.model_selection.GridSearchCV`.
