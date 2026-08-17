---
style: plain
---

## <module> {doc}

================================
Recognizing hand-written digits
================================

An example showing how the scikit-learn can be used to recognize images of
hand-written digits.

This example is commented in the
:ref:`tutorial section of the user manual <introduction>`.



## <module>#import:matplotlib.pyplot {lead~1}
Author: Gael Varoquaux <gael dot varoquaux at normalesup dot org>
License: BSD 3 clause

## <module>#import:matplotlib.pyplot {lead~2}
Standard scientific Python imports

## <module>#import:sklearn {lead}
Import datasets, classifiers and performance metrics

## digits {lead}
The digits dataset

## images_and_labels {lead}
The data that we are interested in is made of 8x8 images of digits, let's
have a look at the first 4 images, stored in the `images` attribute of the
dataset.  If we were working from image files, we could load them using
matplotlib.pyplot.imread.  Note that each image must have the same size. For these
images, we know which digit they represent: it is given in the 'target' of
the dataset.

## n_samples {lead}
To apply a classifier on this data, we need to flatten the image, to
turn the data in a (samples, feature) matrix:

## classifier {lead}
Create a classifier: a support vector classifier

## <module>#call:classifier.fit {lead}
We learn the digits on the first half of the digits

## expected {lead}
Now predict the value of the digit on the second half:
