---
style: plain
---

## <module> {doc}
Build a sentiment analysis / polarity model

Sentiment analysis can be casted as a binary text classification problem,
that is fitting a linear classifier on features extracted from the text
of the user messages so as to guess whether the opinion of the author is
positive or negative.

In this examples we will use a movie review dataset.



## <module> {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
License: Simplified BSD

## movie_reviews_data_folder {lead~1}
NOTE: we put the following in a 'if __name__ == "__main__"' protected
block to be able to use a multi-core grid search that also works under
Windows, see: http://docs.python.org/library/multiprocessing.html#windows
The multiprocessing module is used as the backend of joblib.Parallel
that is used when n_jobs != 1 in GridSearchCV

## movie_reviews_data_folder {lead~2}
the training data folder must be passed as first argument

## <module>#if:__name__ == "__main__"/assign:docs_train, docs_test, y_train, y_test {lead}
split the dataset in training and test set:

## <module>#if:__name__ == "__main__"/call:print~2 {lead~1}
TASK: Build a vectorizer / classifier pipeline that filters out tokens
that are too rare or too frequent

## <module>#if:__name__ == "__main__"/call:print~2 {lead~2}
TASK: Build a grid search to find out whether unigrams or bigrams are
more useful.
Fit the pipeline on the training set using grid search for the parameters

## <module>#if:__name__ == "__main__"/call:print~2 {lead~3}
TASK: print the cross-validated scores for the each parameters set
explored by the grid search

## <module>#if:__name__ == "__main__"/call:print~2 {lead~4}
TASK: Predict the outcome on the testing set and store it in a variable
named y_predicted

## <module>#if:__name__ == "__main__"/call:print~2 {lead~5}
Print the classification report

## cm {lead}
Print and plot the confusion matrix

## <module>#if:__name__ == "__main__"/call:print~3/arg:cm {post}
import matplotlib.pyplot as plt
plt.matshow(cm)
plt.show()
