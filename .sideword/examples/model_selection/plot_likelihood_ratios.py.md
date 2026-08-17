---
style: plain
---

## <module> {doc}

=============================================================
Class Likelihood Ratios to measure classification performance
=============================================================

This example demonstrates the :func:`~sklearn.metrics.class_likelihood_ratios`
function, which computes the positive and negative likelihood ratios (`LR+`,
`LR-`) to assess the predictive power of a binary classifier. As we will see,
these metrics are independent of the proportion between classes in the test set,
which makes them very useful when the available data for a study has a different
class proportion than the target application.

A typical use is a case-control study in medicine, which has nearly balanced
classes while the general population has large class imbalance. In such
application, the pre-test probability of an individual having the target
condition can be chosen to be the prevalence, i.e. the proportion of a
particular population found to be affected by a medical condition. The post-test
probabilities represent then the probability that the condition is truly present
given a positive test result.

In this example we first discuss the link between pre-test and post-test odds
given by the :ref:`class_likelihood_ratios`. Then we evaluate their behavior in
some controlled scenarios. In the last section we plot them as a function of the
prevalence of the positive class.



## <module>#import:sklearn.datasets {lead~1}
Authors:  Arturo Amor <david-arturo.amor-quiroz@inria.fr>
          Olivier Grisel <olivier.grisel@ensta.org>

## <module>#import:sklearn.datasets {lead~2}
Pre-test vs. post-test analysis
===============================

Suppose we have a population of subjects with physiological measurements `X`
that can hopefully serve as indirect bio-markers of the disease and actual
disease indicators `y` (ground truth). Most of the people in the population do
not carry the disease but a minority (in this case around 10%) does:

## <module>#import:sklearn.model_selection~1 {lead}
A machine learning model is built to diagnose if a person with some given
physiological measurements is likely to carry the disease of interest. To
evaluate the model, we need to assess its performance on a held-out test set:

## <module>#import:sklearn.metrics {lead}
Then we can fit our diagnosis model and compute the positive likelihood
ratio to evaluate the usefulness of this classifier as a disease diagnosis
tool:

## <module>#import:pandas {lead}
Since the positive class likelihood ratio is much larger than 1.0, it means
that the machine learning-based diagnosis tool is useful: the post-test odds
that the condition is truly present given a positive test result are more than
12 times larger than the pre-test odds.

Cross-validation of likelihood ratios
=====================================

We assess the variability of the measurements for the class likelihood ratios
in some particular cases.

## <module>#import:sklearn.model_selection~2 {lead}
We first validate the :class:`~sklearn.linear_model.LogisticRegression` model
with default hyperparameters as used in the previous section.

## <module>#import:sklearn.dummy {lead}
We confirm that the model is useful: the post-test odds are between 12 and 20
times larger than the pre-test odds.

On the contrary, let's consider a dummy model that will output random
predictions with similar odds as the average disease prevalence in the
training set:

## <module>#assign:estimator~4 {lead}
Here both class likelihood ratios are compatible with 1.0 which makes this
classifier useless as a diagnostic tool to improve disease detection.

Another option for the dummy model is to always predict the most frequent
class, which in this case is "no-disease".

## <module>#assign:estimator~5 {lead}
The absence of positive predictions means there will be no true positives nor
false positives, leading to an undefined `LR+` that by no means should be
interpreted as an infinite `LR+` (the classifier perfectly identifying
positive cases). In such situation the
:func:`~sklearn.metrics.class_likelihood_ratios` function returns `nan` and
raises a warning by default. Indeed, the value of `LR-` helps us discard this
model.

A similar scenario may arise when cross-validating highly imbalanced data with
few samples: some folds will have no samples with the disease and therefore
they will output no true positives nor false negatives when used for testing.
Mathematically this leads to an infinite `LR+`, which should also not be
interpreted as the model perfectly identifying positive cases. Such event
leads to a higher variance of the estimated likelihood ratios, but can still
be interpreted as an increment of the post-test odds of having the condition.

## <module>#import:numpy {lead}
Invariance with respect to prevalence
=====================================

The likelihood ratios are independent of the disease prevalence and can be
extrapolated between populations regardless of any possible class imbalance,
**as long as the same model is applied to all of them**. Notice that in the
plots below **the decision boundary is constant** (see
:ref:`sphx_glr_auto_examples_svm_plot_separating_hyperplane_unbalanced.py` for
a study of the boundary decision for unbalanced classes).

Here we train a :class:`~sklearn.linear_model.LogisticRegression` base model
on a case-control study with a prevalence of 50%. It is then evaluated over
populations with varying prevalence. We use the
:func:`~sklearn.datasets.make_classification` function to ensure the
data-generating process is always the same as shown in the plots below. The
label `1` corresponds to the positive class "disease", whereas the label `0`
stands for "no-disease".

## <module>#assign:X, y~3 {lead}
fit and evaluate base model on balanced classes

## <module>#assign:fig, axs {lead}
We will now show the decision boundary for each level of prevalence. Note that
we only plot a subset of the original data to better assess the linear model
decision boundary.

## rng {lead}
down-sample for plotting

## disp {lead}
plot fixed decision boundary of base model with varying prevalence

## scoring_on_bootstrap {lead}
We define a function for bootstraping.

## results {lead}
We score the base model for each prevalence using bootstraping.

## <module>#assign:fig, (ax1, ax2) {lead}
In the plots below we observe that the class likelihood ratios re-computed
with different prevalences are indeed constant within one standard deviation
of those computed with on balanced classes.
