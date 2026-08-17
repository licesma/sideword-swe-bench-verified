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



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## iris {lead}
import some data to play with

## X#item:: {trail}
we only take the first two features.

## <module>#call:logreg.fit {lead}
Create an instance of Logistic Regression Classifier and fit the data.

## <module>#assign:x_min, x_max {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## h {trail}
step size in the mesh

## <module>#assign:Z~2 {lead}
Put the result into a color plot

## <module>#call:plt.scatter {lead}
Plot also the training points
