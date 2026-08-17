---
style: numpy
---

## <module> {doc}

The :mod:`sklearn.naive_bayes` module implements Naive Bayes algorithms. These
are supervised learning methods based on applying Bayes' theorem with strong
(naive) feature independence assumptions.


## <module>#import:warnings {lead}
Author: Vincent Michel <vincent.michel@inria.fr>
        Minor fixes by Fabian Pedregosa
        Amit Aides <amitibo@tx.technion.ac.il>
        Yehuda Finkelstein <yehudaf@tx.technion.ac.il>
        Lars Buitinck
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
        (parts based on earlier work by Mathieu Blondel)

License: BSD 3 clause

## _BaseNB {doc}
Abstract base class for naive Bayes estimators

## _BaseNB._joint_log_likelihood {doc}
Compute the unnormalized posterior log probability of X

        I.e. ``log P(c) + log P(x|c)`` for all rows x of X, as an array-like of
        shape (n_samples, n_classes).

        Public methods predict, predict_proba, predict_log_proba, and
        predict_joint_log_proba pass the input through _check_X before handing it
        over to _joint_log_likelihood. The term "joint log likelihood" is used
        interchangibly with "joint log probability".
        

## _BaseNB._check_X {doc}
To be overridden in subclasses with the actual checks.

        Only used in predict* methods.
        

## _BaseNB.predict_joint_log_proba {doc}
Return joint log probability estimates for the test vector X.

        For each row x of X and class y, the joint log probability is given by
        ``log P(x, y) = log P(y) + log P(x|y),``
        where ``log P(y)`` is the class prior probability and ``log P(x|y)`` is
        the class-conditional probability.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        C : ndarray of shape (n_samples, n_classes)
            Returns the joint log-probability of the samples for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute :term:`classes_`.
        

## _BaseNB.predict {doc}

        Perform classification on an array of test vectors X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        C : ndarray of shape (n_samples,)
            Predicted target values for X.
        

## _BaseNB.predict_log_proba {doc}

        Return log-probability estimates for the test vector X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        C : array-like of shape (n_samples, n_classes)
            Returns the log-probability of the samples for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute :term:`classes_`.
        

## _BaseNB.predict_log_proba#assign:log_prob_x {lead}
normalize by P(x) = P(f_1, ..., f_n)

## _BaseNB.predict_proba {doc}

        Return probability estimates for the test vector X.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            The input samples.

        Returns
        -------
        C : array-like of shape (n_samples, n_classes)
            Returns the probability of the samples for each class in
            the model. The columns correspond to the classes in sorted
            order, as they appear in the attribute :term:`classes_`.
        

## GaussianNB.fit {doc}
Fit Gaussian Naive Bayes according to X, y.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples
            and `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

            .. versionadded:: 0.17
               Gaussian Naive Bayes supports fitting with *sample_weight*.

        Returns
        -------
        self : object
            Returns the instance itself.
        

## GaussianNB._check_X {doc}
Validate X, used only in predict* methods.

## GaussianNB._update_mean_variance {doc}
Compute online update of Gaussian mean and variance.

        Given starting sample count, mean, and variance, a new set of
        points X, and optionally sample weights, return the updated mean and
        variance. (NB - each dimension (column) in X is treated as independent
        -- you get variance, not covariance).

        Can take scalar mean and variance, or vector mean and variance to
        simultaneously update a number of independent Gaussians.

        See Stanford CS tech report STAN-CS-79-773 by Chan, Golub, and LeVeque:

        http://i.stanford.edu/pub/cstr/reports/cs/tr/79/773/CS-TR-79-773.pdf

        Parameters
        ----------
        n_past : int
            Number of samples represented in old mean and variance. If sample
            weights were given, this should contain the sum of sample
            weights represented in old mean and variance.

        mu : array-like of shape (number of Gaussians,)
            Means for Gaussians in original set.

        var : array-like of shape (number of Gaussians,)
            Variances for Gaussians in original set.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        total_mu : array-like of shape (number of Gaussians,)
            Updated mean for each Gaussian over the combined set.

        total_var : array-like of shape (number of Gaussians,)
            Updated variance for each Gaussian over the combined set.
        

## GaussianNB._update_mean_variance#if:sample_weight is not None {lead}
Compute (potentially weighted) mean and variance of new datapoints

## GaussianNB._update_mean_variance#assign:total_mu {lead}
Combine mean of old and new data, taking into consideration
(weighted) number of observations

## GaussianNB._update_mean_variance#assign:old_ssd {lead}
Combine variance of old and new data, taking into consideration
(weighted) number of observations. This is achieved by combining
the sum-of-squared-differences (ssd)

## GaussianNB.partial_fit {doc}
Incremental fit on a batch of samples.

        This method is expected to be called several times consecutively
        on different chunks of a dataset so as to implement out-of-core
        or online learning.

        This is especially useful when the whole dataset is too big to fit in
        memory at once.

        This method has some performance and numerical stability overhead,
        hence it is better to call partial_fit on chunks of data that are
        as large as possible (as long as fitting in the memory budget) to
        hide the overhead.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        classes : array-like of shape (n_classes,), default=None
            List of all the classes that can possibly appear in the y vector.

            Must be provided at the first call to partial_fit, can be omitted
            in subsequent calls.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

            .. versionadded:: 0.17

        Returns
        -------
        self : object
            Returns the instance itself.
        

## GaussianNB._partial_fit {doc}
Actual implementation of Gaussian NB fitting.

        Parameters
        ----------
        X : array-like of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        classes : array-like of shape (n_classes,), default=None
            List of all the classes that can possibly appear in the y vector.

            Must be provided at the first call to partial_fit, can be omitted
            in subsequent calls.

        _refit : bool, default=False
            If true, act as though this were the first time we called
            _partial_fit (ie, throw away any past fitting and start over).

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
        

## GaussianNB.epsilon_ {lead}
If the ratio of data variance between dimensions is too small, it
will cause numerical errors. To address this, we artificially
boost the variance by epsilon, a small fraction of the standard
deviation of the largest dimension.

## GaussianNB._partial_fit#if:first_call/assign:n_features {lead}
This is the first call to partial_fit:
initialize various cumulative counters

## GaussianNB._partial_fit#if:first_call/if:self.priors is not None {lead}
Initialise the class prior
Take into account the priors

## GaussianNB._partial_fit#if:first_call/if:self.priors is not None/if:len(priors) != n_classes {lead}
Check that the provided prior matches the number of classes

## GaussianNB._partial_fit#if:first_call/if:self.priors is not None/if:not np.isclose(priors.sum(), 1.0) {lead}
Check that the sum is 1

## GaussianNB._partial_fit#if:first_call/if:self.priors is not None/if:(priors < 0).any() {lead}
Check that the priors are non-negative

## GaussianNB._partial_fit#if:first_call/if:self.priors is not None/else/assign:self.class_prior_ {lead}
Initialize the priors to zeros for each class

## GaussianNB._partial_fit#if:first_call/else/assign:self.var_[:, :] {lead}
Put epsilon back in each time

## GaussianNB._partial_fit#if:self.priors is None {lead}
Update if only no priors is provided

## GaussianNB._partial_fit#if:self.priors is None/assign:self.class_prior_ {lead}
Empirical prior, with sample_weight taken into account

## _BaseDiscreteNB {doc}
Abstract base class for naive Bayes on discrete/categorical data

    Any estimator based on this class should provide:

    __init__
    _joint_log_likelihood(X) as per _BaseNB
    _update_feature_log_prob(alpha)
    _count(X, Y)
    

## _BaseDiscreteNB._count {doc}
Update counts that are used to calculate probabilities.

        The counts make up a sufficient statistic extracted from the data.
        Accordingly, this method is called each time `fit` or `partial_fit`
        update the model. `class_count_` and `feature_count_` must be updated
        here along with any model specific counts.

        Parameters
        ----------
        X : {ndarray, sparse matrix} of shape (n_samples, n_features)
            The input samples.
        Y : ndarray of shape (n_samples, n_classes)
            Binarized class labels.
        

## _BaseDiscreteNB._update_feature_log_prob {doc}
Update feature log probabilities based on counts.

        This method is called each time `fit` or `partial_fit` update the
        model.

        Parameters
        ----------
        alpha : float
            smoothing parameter. See :meth:`_check_alpha`.
        

## _BaseDiscreteNB._check_X {doc}
Validate X, used only in predict* methods.

## _BaseDiscreteNB._check_X_y {doc}
Validate X and y in fit methods.

## _BaseDiscreteNB._update_class_log_prior {doc}
Update class log priors.

        The class log priors are based on `class_prior`, class count or the
        number of classes. This method is called each time `fit` or
        `partial_fit` update the model.
        

## _BaseDiscreteNB._update_class_log_prior#if:class_prior is not None/elif:self.fit_prior/with:warnings.catch_warnings()/call:warnings.simplefilter {lead}
silence the warning when count is 0 because class was not yet
observed

## _BaseDiscreteNB._update_class_log_prior#if:class_prior is not None/elif:self.fit_prior/assign:self.class_log_prior_ {lead}
empirical prior, with sample_weight taken into account

## _BaseDiscreteNB._check_alpha#if:isinstance(alpha, np.ndarray)/if:alpha_min < 0 {lead}
check that all alpha are positive

## _BaseDiscreteNB._check_alpha#assign:_force_alpha {lead}
TODO(1.4): Replace w/ deprecation of self.force_alpha
See gh #22269

## _BaseDiscreteNB.partial_fit {doc}
Incremental fit on a batch of samples.

        This method is expected to be called several times consecutively
        on different chunks of a dataset so as to implement out-of-core
        or online learning.

        This is especially useful when the whole dataset is too big to fit in
        memory at once.

        This method has some performance overhead hence it is better to call
        partial_fit on chunks of data that are as large as possible
        (as long as fitting in the memory budget) to hide the overhead.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        classes : array-like of shape (n_classes,), default=None
            List of all the classes that can possibly appear in the y vector.

            Must be provided at the first call to partial_fit, can be omitted
            in subsequent calls.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## _BaseDiscreteNB.partial_fit#if:_check_partial_fit_first_call(self, classes)/assign:n_classes {lead}
This is the first call to partial_fit:
initialize various cumulative counters

## _BaseDiscreteNB.partial_fit#if:Y.shape[1] == 1/if:len(self.classes_) == 2/else {trail}
degenerate case: just one class

## _BaseDiscreteNB.partial_fit#assign:Y~2 {lead}
label_binarize() returns arrays with dtype=np.int64.
We convert it to np.float64 to support sample_weight consistently

## _BaseDiscreteNB.partial_fit#call:self._count {lead}
Count raw events from data before updating the class log prior
and feature log probas

## _BaseDiscreteNB.partial_fit#assign:alpha {lead}
XXX: OPTIM: we could introduce a public finalization method to
be called by the user explicitly just once after several consecutive
calls to partial_fit and prior any call to predict[_[log_]proba]
to avoid computing the smooth log probas at each call to partial fit

## _BaseDiscreteNB.fit {doc}
Fit Naive Bayes classifier according to X, y.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## _BaseDiscreteNB.fit#if:Y.shape[1] == 1/if:len(self.classes_) == 2/else {trail}
degenerate case: just one class

## _BaseDiscreteNB.fit#if:sample_weight is not None {lead}
LabelBinarizer().fit_transform() returns arrays with dtype=np.int64.
We convert it to np.float64 to support sample_weight consistently;
this means we also don't have to cast X to floating point

## _BaseDiscreteNB.fit#assign:n_classes {lead}
Count raw events from data before updating the class log prior
and feature log probas

## MultinomialNB._count {doc}
Count and smooth feature occurrences.

## MultinomialNB._update_feature_log_prob {doc}
Apply smoothing to raw counts and recompute log probabilities

## MultinomialNB._joint_log_likelihood {doc}
Calculate the posterior log probability of the samples X

## ComplementNB._count {doc}
Count feature occurrences.

## ComplementNB._update_feature_log_prob {doc}
Apply smoothing to raw counts and compute the weights.

## ComplementNB._update_feature_log_prob#if:self.norm {lead}
_BaseNB.predict uses argmax, but ComplementNB operates with argmin.

## ComplementNB._joint_log_likelihood {doc}
Calculate the class scores for the samples in X.

## BernoulliNB._check_X {doc}
Validate X, used only in predict* methods.

## BernoulliNB._count {doc}
Count and smooth feature occurrences.

## BernoulliNB._update_feature_log_prob {doc}
Apply smoothing to raw counts and recompute log probabilities

## BernoulliNB._joint_log_likelihood {doc}
Calculate the posterior log probability of the samples X

## BernoulliNB._joint_log_likelihood#assign:jll~1 {lead}
Compute  neg_prob · (1 - X).T  as  ∑neg_prob - X · neg_prob

## CategoricalNB.fit {doc}
Fit Naive Bayes classifier according to X, y.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features. Here, each feature of X is
            assumed to be from a different categorical distribution.
            It is further assumed that all categories of each feature are
            represented by the numbers 0, ..., n - 1, where n refers to the
            total number of categories for the given feature. This can, for
            instance, be achieved with the help of OrdinalEncoder.

        y : array-like of shape (n_samples,)
            Target values.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## CategoricalNB.partial_fit {doc}
Incremental fit on a batch of samples.

        This method is expected to be called several times consecutively
        on different chunks of a dataset so as to implement out-of-core
        or online learning.

        This is especially useful when the whole dataset is too big to fit in
        memory at once.

        This method has some performance overhead hence it is better to call
        partial_fit on chunks of data that are as large as possible
        (as long as fitting in the memory budget) to hide the overhead.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Training vectors, where `n_samples` is the number of samples and
            `n_features` is the number of features. Here, each feature of X is
            assumed to be from a different categorical distribution.
            It is further assumed that all categories of each feature are
            represented by the numbers 0, ..., n - 1, where n refers to the
            total number of categories for the given feature. This can, for
            instance, be achieved with the help of OrdinalEncoder.

        y : array-like of shape (n_samples,)
            Target values.

        classes : array-like of shape (n_classes,), default=None
            List of all the classes that can possibly appear in the y vector.

            Must be provided at the first call to partial_fit, can be omitted
            in subsequent calls.

        sample_weight : array-like of shape (n_samples,), default=None
            Weights applied to individual samples (1. for unweighted).

        Returns
        -------
        self : object
            Returns the instance itself.
        

## CategoricalNB._check_X {doc}
Validate X, used only in predict* methods.

## CategoricalNB._validate_n_categories#assign:n_categories_X {lead}
rely on max for n_categories categories are encoded between 0...n-1

## CategoricalNB._count._update_cat_count_dims#if:diff > 0/return {lead}
we append a column full of zeros for each new category
