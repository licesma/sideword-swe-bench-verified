---
style: plain
---

## <module> {doc}

=================================================================
Test with permutations the significance of a classification score
=================================================================

This example demonstrates the use of
:func:`~sklearn.model_selection.permutation_test_score` to evaluate the
significance of a cross-validated score using permutations.



## <module> {lead}
Authors:  Alexandre Gramfort <alexandre.gramfort@inria.fr>
          Lucy Liu
License: BSD 3 clause

## <module>#import:sklearn.datasets {lead}
Dataset
-------

We will use the :ref:`iris_dataset`, which consists of measurements taken
from 3 types of irises.

## <module>#import:numpy {lead}
We will also generate some random feature data (i.e., 20 features),
uncorrelated with the class labels in the iris dataset.

## X_rand {lead}
Use same number of samples as in iris and 20 features

## <module>#import:sklearn.svm {lead}
Permutation test score
----------------------

Next, we calculate the
:func:`~sklearn.model_selection.permutation_test_score` using the original
iris dataset, which strongly predict the labels and
the randomly generated features and iris labels, which should have
no dependency between features and labels. We use the
:class:`~sklearn.svm.SVC` classifier and :ref:`accuracy_score` to evaluate
the model at each round.

:func:`~sklearn.model_selection.permutation_test_score` generates a null
distribution by calculating the accuracy of the classifier
on 1000 different permutations of the dataset, where features
remain the same but labels undergo different permutations. This is the
distribution for the null hypothesis which states there is no dependency
between the features and labels. An empirical p-value is then calculated as
the percentage of permutations for which the score obtained is greater
that the score obtained using the original data.

## <module>#import:matplotlib.pyplot {lead}
Original data
^^^^^^^^^^^^^

Below we plot a histogram of the permutation scores (the null
distribution). The red line indicates the score obtained by the classifier
on the original data. The score is much better than those obtained by
using permuted data and the p-value is thus very low. This indicates that
there is a low likelihood that this good score would be obtained by chance
alone. It provides evidence that the iris dataset contains real dependency
between features and labels and the classifier was able to utilize this
to obtain good results.

## <module>#assign:fig, ax~2 {lead}
Random data
^^^^^^^^^^^

Below we plot the null distribution for the randomized data. The permutation
scores are similar to those obtained using the original iris dataset
because the permutation always destroys any feature label dependency present.
The score obtained on the original randomized data in this case though, is
very poor. This results in a large p-value, confirming that there was no
feature label dependency in the original data.

## <module> {post}
Another possible reason for obtaining a high p-value is that the classifier
was not able to use the structure in the data. In this case, the p-value
would only be low for classifiers that are able to utilize the dependency
present. In our case above, where the data is random, all classifiers would
have a high p-value as there is no structure present in the data.

Finally, note that this test has been shown to produce low p-values even
if there is only weak structure in the data [1]_.

.. topic:: References:

  .. [1] Ojala and Garriga. `Permutation Tests for Studying Classifier
         Performance
         <http://www.jmlr.org/papers/volume11/ojala10a/ojala10a.pdf>`_. The
         Journal of Machine Learning Research (2010) vol. 11

