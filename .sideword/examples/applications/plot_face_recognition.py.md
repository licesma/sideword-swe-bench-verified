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

Expected results for the top 5 most represented people in the dataset:

================== ============ ======= ========== =======
                   precision    recall  f1-score   support
================== ============ ======= ========== =======
     Ariel Sharon       0.67      0.92      0.77        13
     Colin Powell       0.75      0.78      0.76        60
  Donald Rumsfeld       0.78      0.67      0.72        27
    George W Bush       0.86      0.86      0.86       146
Gerhard Schroeder       0.76      0.76      0.76        25
      Hugo Chavez       0.67      0.67      0.67        15
       Tony Blair       0.81      0.69      0.75        36

      avg / total       0.80      0.80      0.80       322
================== ============ ======= ========== =======



## <module>#call:logging.basicConfig {lead}
Display progress logs on stdout

## lfw_people {lead}
\#############################################################################
Download the data, if not already on disk and load it as numpy arrays

## <module>#assign:n_samples, h, w {lead}
introspect the images arrays to find the shapes (for plotting)

## X {lead}
for machine learning we use the 2 data directly (as relative pixel
positions info is ignored by this model)

## y {lead}
the label to predict is the id of the person

## <module>#assign:X_train, X_test, y_train, y_test {lead~1}
\#############################################################################
Split into a training set and a test set using a stratified k fold

## <module>#assign:X_train, X_test, y_train, y_test {lead~2}
split into a training and testing set

## n_components {lead}
\#############################################################################
Compute a PCA (eigenfaces) on the face dataset (treated as unlabeled
dataset): unsupervised feature extraction / dimensionality reduction

## <module>#call:print~10 {lead}
\#############################################################################
Train a SVM classification model

## <module>#call:print~14 {lead}
\#############################################################################
Quantitative evaluation of the model quality on the test set

## plot_gallery {lead}
\#############################################################################
Qualitative evaluation of the predictions using matplotlib

## plot_gallery {doc}
Helper function to plot a gallery of portraits

## title {lead}
plot the result of the prediction on a portion of the test set

## eigenface_titles {lead}
plot the gallery of the most significative eigenfaces
