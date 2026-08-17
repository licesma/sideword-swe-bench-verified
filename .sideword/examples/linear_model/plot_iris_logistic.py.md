---
style: plain
---

## <module> {doc}

=========================================================
Logistic Regression 3-class Classifier
=========================================================

Show below is a logistic-regression classifiers decision boundaries on the
first two dimensions (sepal length and width) of the `iris
<https://en.wikipedia.org/wiki/Iris_flower_data_set>`_ dataset. The datapoints
are colored according to their labels.



## <module>#import:matplotlib.pyplot {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## iris {lead}
import some data to play with

## X#item:: {trail}
we only take the first two features.

## logreg {lead}
Create an instance of Logistic Regression Classifier and fit the data.

## <module>#call:plt.scatter {lead}
Plot also the training points
