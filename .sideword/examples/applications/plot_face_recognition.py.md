---
style: plain
---

## <module> {doc}

===================================================
Faces recognition example using eigenfaces and SVMs
===================================================

The dataset used in this example is a preprocessed excerpt of the
"Labeled Faces in the Wild", aka LFW_:

  http://vis-www.cs.umass.edu/lfw/lfw-funneled.tgz (233MB)

.. _LFW: http://vis-www.cs.umass.edu/lfw/



## lfw_people {lead}
Download the data, if not already on disk and load it as numpy arrays

## <module>#assign:n_samples, h, w {lead}
introspect the images arrays to find the shapes (for plotting)

## X {lead}
for machine learning we use the 2 data directly (as relative pixel
positions info is ignored by this model)

## y {lead}
the label to predict is the id of the person

## <module>#assign:X_train, X_test, y_train, y_test {lead}
Split into a training set and a test and keep 25% of the data for testing.

## n_components {lead}
Compute a PCA (eigenfaces) on the face dataset (treated as unlabeled
dataset): unsupervised feature extraction / dimensionality reduction

## <module>#call:print~9 {lead}
Train a SVM classification model

## <module>#call:print~13 {lead}
Quantitative evaluation of the model quality on the test set

## plot_gallery {lead}
Qualitative evaluation of the predictions using matplotlib

## plot_gallery {doc}
Helper function to plot a gallery of portraits

## title {lead}
plot the result of the prediction on a portion of the test set

## <module>#call:plot_gallery~1/arg:X_test {post}
plot the gallery of the most significative eigenfaces

## <module> {post}
Face recognition problem would be much more effectively solved by training
convolutional neural networks but this family of models is outside of the scope of
the scikit-learn library. Interested readers should instead try to use pytorch or
tensorflow to implement such models.
