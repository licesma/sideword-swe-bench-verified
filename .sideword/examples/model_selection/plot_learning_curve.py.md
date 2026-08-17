---
style: plain
---

## <module> {doc}

=========================================================
Plotting Learning Curves and Checking Models' Scalability
=========================================================

In this example, we show how to use the class
:class:`~sklearn.model_selection.LearningCurveDisplay` to easily plot learning
curves. In addition, we give an interpretation to the learning curves obtained
for a naive Bayes and SVM classifiers.

Then, we explore and draw some conclusions about the scalability of these predictive
models by looking at their computational cost and not only at their statistical
accuracy.


## <module>#import:sklearn.datasets {lead}
Learning Curve
==============

Learning curves show the effect of adding more samples during the training
process. The effect is depicted by checking the statistical performance of
the model in terms of training score and testing score.

Here, we compute the learning curve of a naive Bayes classifier and a SVM
classifier with a RBF kernel using the digits dataset.

## <module>#import:matplotlib.pyplot {lead}
The :meth:`~sklearn.model_selection.LearningCurveDisplay.from_estimator`
displays the learning curve given the dataset and the predictive model to
analyze. To get an estimate of the scores uncertainty, this method uses
a cross-validation procedure.

## <module>#import:sklearn.model_selection~2 {lead}
We first analyze the learning curve of the naive Bayes classifier. Its shape
can be found in more complex datasets very often: the training score is very
high when using few samples for training and decreases when increasing the
number of samples, whereas the test score is very low at the beginning and
then increases when adding samples. The training and test scores become more
realistic when all the samples are used for training.

We see another typical learning curve for the SVM classifier with RBF kernel.
The training score remains high regardless of the size of the training set.
On the other hand, the test score increases with the size of the training
dataset. Indeed, it increases up to a point where it reaches a plateau.
Observing such a plateau is an indication that it might not be useful to
acquire new data to train the model since the generalization performance of
the model will not increase anymore.

Complexity analysis
===================

In addition to these learning curves, it is also possible to look at the
scalability of the predictive models in terms of training and scoring times.

The :class:`~sklearn.model_selection.LearningCurveDisplay` class does not
provide such information. We need to resort to the
:func:`~sklearn.model_selection.learning_curve` function instead and make
the plot manually.

## <module>#for:ax_idx, (fit_times, score_times, estimator) in enumerate( zip( [fit_times_nb, fit_times_svm], [score_times_nb, score_times_svm], [naive_bayes, svc], ) )/call:ax[0, ax_idx].plot {lead}
scalability regarding the fit time

## <module>#for:ax_idx, (fit_times, score_times, estimator) in enumerate( zip( [fit_times_nb, fit_times_svm], [score_times_nb, score_times_svm], [naive_bayes, svc], ) )/call:ax[1, ax_idx].plot {lead}
scalability regarding the score time

## <module>#assign:fig, ax~3 {lead}
We see that the scalability of the SVM and naive Bayes classifiers is very
different. The SVM classifier complexity at fit and score time increases
rapidly with the number of samples. Indeed, it is known that the fit time
complexity of this classifier is more than quadratic with the number of
samples which makes it hard to scale to dataset with more than a few
10,000 samples. In contrast, the naive Bayes classifier scales much better
with a lower complexity at fit and score time.

Subsequently, we can check the trade-off between increased training time and
the cross-validation score.

## <module> {post}
In these plots, we can look for the inflection point for which the
cross-validation score does not increase anymore and only the training time
increases.
