---
style: plain
---

## <module> {doc}
Build a language detector model

The goal of this exercise is to train a linear classifier on text features
that represent sequences of up to 3 consecutive characters so as to be
recognize natural languages by using the frequencies of short character
sequences as 'fingerprints'.



## <module> {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
License: Simplified BSD

## languages_data_folder {lead}
The training data folder must be passed as first argument

## <module>#assign:docs_train, docs_test, y_train, y_test {lead}
Split the dataset in training and test set:

## <module>#call:print~1 {lead~1}
TASK: Build a vectorizer that splits strings into sequence of 1 to 3
characters instead of word tokens

## <module>#call:print~1 {lead~2}
TASK: Build a vectorizer / classifier pipeline using the previous analyzer
the pipeline instance should stored in a variable named clf

## <module>#call:print~1 {lead~3}
TASK: Fit the pipeline on the training set

## <module>#call:print~1 {lead~4}
TASK: Predict the outcome on the testing set in a variable named y_predicted

## <module>#call:print~1 {lead~5}
Print the classification report

## cm {lead}
Plot the confusion matrix

## sentences {lead~1}
import matplotlib.pyplot as plt
plt.matshow(cm, cmap=plt.cm.jet)
plt.show()

## sentences {lead~2}
Predict the result on some short new sentences:
