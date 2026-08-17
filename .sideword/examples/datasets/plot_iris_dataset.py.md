---
style: plain
---

## <module> {doc}

=========================================================
The Iris Dataset
=========================================================
This data sets consists of 3 different types of irises'
(Setosa, Versicolour, and Virginica) petal and sepal
length, stored in a 150x4 numpy.ndarray

The rows being the samples and the columns being:
Sepal Length, Sepal Width, Petal Length and Petal Width.

The below plot uses the first two features.
See `here <https://en.wikipedia.org/wiki/Iris_flower_data_set>`_ for more
information on this dataset.



## <module>#import:matplotlib.pyplot {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#import:mpl_toolkits.mplot3d {lead}
unused but required import for doing 3d projections with matplotlib < 3.2

## iris {lead}
import some data to play with

## X#item:: {trail}
we only take the first two features.

## <module>#call:plt.scatter {lead}
Plot the training points

## fig {lead}
To getter a better understanding of interaction of the dimensions
plot the first three PCA dimensions
