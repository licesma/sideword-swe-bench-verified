---
style: numpy
---

## <module> {doc}


=============================================================
Online Latent Dirichlet Allocation with variational inference
=============================================================

This implementation is modified from Matthew D. Hoffman's onlineldavb code
Link: https://github.com/blei-lab/onlineldavb


## <module>#import:numpy {lead}
Author: Chyi-Kwei Yau
Author: Matthew D. Hoffman (original onlineldavb implementation)

## _update_doc_distribution {doc}
E-step: update document-topic distribution.

    Parameters
    ----------
    X : array-like or sparse matrix, shape=(n_samples, n_features)
        Document word matrix.

    exp_topic_word_distr : dense matrix, shape=(n_topics, n_features)
        Exponential value of expection of log topic word distribution.
        In the literature, this is `exp(E[log(beta)])`.

    doc_topic_prior : float
        Prior of document topic distribution `theta`.

    max_iters : int
        Max number of iterations for updating document topic distribution in
        the E-step.

    mean_change_tol : float
        Stopping tolerance for updating document topic distribution in E-setp.

    cal_sstats : boolean
        Parameter that indicate to calculate sufficient statistics or not.
        Set `cal_sstats` to `True` when we need to run M-step.

    random_state : RandomState instance or None
        Parameter that indicate how to initialize document topic distribution.
        Set `random_state` to None will initialize document topic distribution
        to a constant number.

    Returns
    -------
    (doc_topic_distr, suff_stats) :
        `doc_topic_distr` is unnormalized topic distribution for each document.
        In the literature, this is `gamma`. we can calculate `E[log(theta)]`
        from it.
        `suff_stats` is expected sufficient statistics for the M-step.
            When `cal_sstats == False`, this will be None.

    

## _update_doc_distribution#assign:exp_doc_topic {lead}
In the literature, this is `exp(E[log(theta)])`

## _update_doc_distribution#assign:suff_stats {lead}
diff on `component_` (only calculate it when `cal_diff` is True)

## _update_doc_distribution#for:idx_d in xrange(n_samples)/assign:exp_doc_topic_d {lead}
The next one is a copy, since the inner loop overwrites it.

## _update_doc_distribution#for:idx_d in xrange(n_samples)/for:_ in xrange(0, max_iters) {lead}
Iterate between `doc_topic_d` and `norm_phi` until convergence

## _update_doc_distribution#for:idx_d in xrange(n_samples)/for:_ in xrange(0, max_iters)/assign:norm_phi {lead}
The optimal phi_{dwk} is proportional to
exp(E[log(theta_{dk})]) * exp(E[log(beta_{dw})]).

## _update_doc_distribution#for:idx_d in xrange(n_samples)/for:_ in xrange(0, max_iters)/call:_dirichlet_expectation_1d {lead}
Note: adds doc_topic_prior to doc_topic_d, in-place.

## _update_doc_distribution#for:idx_d in xrange(n_samples)/if:cal_sstats {lead}
Contribution of document d to the expected sufficient
statistics for the M step.

## LatentDirichletAllocation {doc}
Latent Dirichlet Allocation with online variational Bayes algorithm

    .. versionadded:: 0.17

    Read more in the :ref:`User Guide <LatentDirichletAllocation>`.

    Parameters
    ----------
    n_components : int, optional (default=10)
        Number of topics.

    doc_topic_prior : float, optional (default=None)
        Prior of document topic distribution `theta`. If the value is None,
        defaults to `1 / n_components`.
        In the literature, this is called `alpha`.

    topic_word_prior : float, optional (default=None)
        Prior of topic word distribution `beta`. If the value is None, defaults
        to `1 / n_components`.
        In the literature, this is called `eta`.

    learning_method : 'batch' | 'online', default='online'
        Method used to update `_component`. Only used in `fit` method.
        In general, if the data size is large, the online update will be much
        faster than the batch update.
        The default learning method is going to be changed to 'batch' in the
        0.20 release.
        Valid options::

            'batch': Batch variational Bayes method. Use all training data in
                each EM update.
                Old `components_` will be overwritten in each iteration.
            'online': Online variational Bayes method. In each EM update, use
                mini-batch of training data to update the ``components_``
                variable incrementally. The learning rate is controlled by the
                ``learning_decay`` and the ``learning_offset`` parameters.

    learning_decay : float, optional (default=0.7)
        It is a parameter that control learning rate in the online learning
        method. The value should be set between (0.5, 1.0] to guarantee
        asymptotic convergence. When the value is 0.0 and batch_size is
        ``n_samples``, the update method is same as batch learning. In the
        literature, this is called kappa.

    learning_offset : float, optional (default=10.)
        A (positive) parameter that downweights early iterations in online
        learning.  It should be greater than 1.0. In the literature, this is
        called tau_0.

    max_iter : integer, optional (default=10)
        The maximum number of iterations.

    batch_size : int, optional (default=128)
        Number of documents to use in each EM iteration. Only used in online
        learning.

    evaluate_every : int, optional (default=0)
        How often to evaluate perplexity. Only used in `fit` method.
        set it to 0 or negative number to not evalute perplexity in
        training at all. Evaluating perplexity can help you check convergence
        in training process, but it will also increase total training time.
        Evaluating perplexity in every iteration might increase training time
        up to two-fold.

    total_samples : int, optional (default=1e6)
        Total number of documents. Only used in the `partial_fit` method.

    perp_tol : float, optional (default=1e-1)
        Perplexity tolerance in batch learning. Only used when
        ``evaluate_every`` is greater than 0.

    mean_change_tol : float, optional (default=1e-3)
        Stopping tolerance for updating document topic distribution in E-step.

    max_doc_update_iter : int (default=100)
        Max number of iterations for updating document topic distribution in
        the E-step.

    n_jobs : int, optional (default=1)
        The number of jobs to use in the E-step. If -1, all CPUs are used. For
        ``n_jobs`` below -1, (n_cpus + 1 + n_jobs) are used.

    verbose : int, optional (default=0)
        Verbosity level.

    random_state : int, RandomState instance or None, optional (default=None)
        If int, random_state is the seed used by the random number generator;
        If RandomState instance, random_state is the random number generator;
        If None, the random number generator is the RandomState instance used
        by `np.random`.

    n_topics : int, optional (default=None)
        This parameter has been renamed to n_components and will
        be removed in version 0.21.
        .. deprecated:: 0.19

    Attributes
    ----------
    components_ : array, [n_components, n_features]
        Variational parameters for topic word distribution. Since the complete
        conditional for topic word distribution is a Dirichlet,
        ``components_[i, j]`` can be viewed as pseudocount that represents the
        number of times word `j` was assigned to topic `i`.
        It can also be viewed as distribution over the words for each topic
        after normalization:
        ``model.components_ / model.components_.sum(axis=1)[:, np.newaxis]``.

    n_batch_iter_ : int
        Number of iterations of the EM step.

    n_iter_ : int
        Number of passes over the dataset.

    References
    ----------
    [1] "Online Learning for Latent Dirichlet Allocation", Matthew D. Hoffman,
        David M. Blei, Francis Bach, 2010

    [2] "Stochastic Variational Inference", Matthew D. Hoffman, David M. Blei,
        Chong Wang, John Paisley, 2013

    [3] Matthew D. Hoffman's onlineldavb code. Link:
        https://github.com/blei-lab/onlineldavb

    

## LatentDirichletAllocation._check_params {doc}
Check model parameters.

## LatentDirichletAllocation._init_latent_vars {doc}
Initialize latent variables.

## LatentDirichletAllocation.components_ {lead}
In the literature, this is called `lambda`

## LatentDirichletAllocation.exp_dirichlet_component_ {lead}
In the literature, this is `exp(E[log(beta)])`

## LatentDirichletAllocation._e_step {doc}
E-step in EM update.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        cal_sstats : boolean
            Parameter that indicate whether to calculate sufficient statistics
            or not. Set ``cal_sstats`` to True when we need to run M-step.

        random_init : boolean
            Parameter that indicate whether to initialize document topic
            distribution randomly in the E-step. Set it to True in training
            steps.

        parallel : joblib.Parallel (optional)
            Pre-initialized instance of joblib.Parallel.

        Returns
        -------
        (doc_topic_distr, suff_stats) :
            `doc_topic_distr` is unnormalized topic distribution for each
            document. In the literature, this is called `gamma`.
            `suff_stats` is expected sufficient statistics for the M-step.
            When `cal_sstats == False`, it will be None.

        

## LatentDirichletAllocation._e_step#assign:random_state {lead}
Run e-step in parallel

## LatentDirichletAllocation._e_step#assign:n_jobs {lead}
TODO: make Parallel._effective_n_jobs public instead?

## LatentDirichletAllocation._e_step#assign:doc_topics, sstats_list {lead}
merge result

## LatentDirichletAllocation._e_step#if:cal_sstats/assign:suff_stats~1 {lead}
This step finishes computing the sufficient statistics for the
M-step.

## LatentDirichletAllocation._em_step {doc}
EM update for 1 iteration.

        update `_component` by batch VB or online VB.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        total_samples : integer
            Total number of documents. It is only used when
            batch_update is `False`.

        batch_update : boolean
            Parameter that controls updating method.
            `True` for batch learning, `False` for online learning.

        parallel : joblib.Parallel
            Pre-initialized instance of joblib.Parallel

        Returns
        -------
        doc_topic_distr : array, shape=(n_samples, n_components)
            Unnormalized document topic distribution.
        

## LatentDirichletAllocation._em_step#assign:_, suff_stats {lead}
E-step

## LatentDirichletAllocation._em_step#if:batch_update {lead}
M-step

## LatentDirichletAllocation._em_step#if:batch_update/else/assign:weight {lead}
online update
In the literature, the weight is `rho`

## LatentDirichletAllocation._em_step#assign:self.exp_dirichlet_component_ {lead}
update `component_` related variables

## LatentDirichletAllocation._check_non_neg_array {doc}
check X format

        check X format and make sure no negative value in X.

        Parameters
        ----------
        X :  array-like or sparse matrix

        

## LatentDirichletAllocation.partial_fit {doc}
Online VB with Mini-Batch update.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        y : Ignored

        Returns
        -------
        self
        

## LatentDirichletAllocation.partial_fit#if:not hasattr(self, 'components_') {lead}
initialize parameters or check

## LatentDirichletAllocation.fit {doc}
Learn model for the data X with variational Bayes method.

        When `learning_method` is 'online', use mini-batch update.
        Otherwise, use batch update.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        y : Ignored

        Returns
        -------
        self
        

## LatentDirichletAllocation.fit#call:self._init_latent_vars {lead}
initialize parameters

## LatentDirichletAllocation.fit#assign:last_bound {lead}
change to perplexity later

## LatentDirichletAllocation.fit#with:Parallel(n_jobs=n_jobs, verbose=max(0, self.verbose - 1))/for:i in xrange(max_iter)/if:learning_method == 'online'/else/call:self._em_step {lead}
batch update

## LatentDirichletAllocation.fit#with:Parallel(n_jobs=n_jobs, verbose=max(0, self.verbose - 1))/for:i in xrange(max_iter)/if:evaluate_every > 0 and (i + 1) % evaluate_every == 0 {lead}
check perplexity

## LatentDirichletAllocation.fit#assign:doc_topics_distr, _ {lead}
calculate final perplexity value on train set

## LatentDirichletAllocation._unnormalized_transform {doc}
Transform data X according to fitted model.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        Returns
        -------
        doc_topic_distr : shape=(n_samples, n_components)
            Document topic distribution for X.
        

## LatentDirichletAllocation._unnormalized_transform#assign:X {lead}
make sure feature size is the same in fitted model and in X

## LatentDirichletAllocation.transform {doc}
Transform data X according to the fitted model.

           .. versionchanged:: 0.18
              *doc_topic_distr* is now normalized

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        Returns
        -------
        doc_topic_distr : shape=(n_samples, n_components)
            Document topic distribution for X.
        

## LatentDirichletAllocation._approx_bound {doc}
Estimate the variational bound.

        Estimate the variational bound over "all documents" using only the
        documents passed in as X. Since log-likelihood of each word cannot
        be computed directly, we use this bound to estimate it.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        doc_topic_distr : array, shape=(n_samples, n_components)
            Document topic distribution. In the literature, this is called
            gamma.

        sub_sampling : boolean, optional, (default=False)
            Compensate for subsampling of documents.
            It is used in calculate bound in online learning.

        Returns
        -------
        score : float

        

## LatentDirichletAllocation._approx_bound._loglikelihood#assign:score~1 {lead}
calculate log-likelihood

## LatentDirichletAllocation._approx_bound#for:idx_d in xrange(0, n_samples) {lead}
E[log p(docs | theta, beta)]

## LatentDirichletAllocation._approx_bound#assign:score~2 {lead}
compute E[log p(theta | alpha) - log q(theta | gamma)]

## LatentDirichletAllocation._approx_bound#if:sub_sampling {lead}
Compensate for the subsampling of the population of documents

## LatentDirichletAllocation._approx_bound#assign:score~3 {lead}
E[log p(beta | eta) - log q (beta | lambda)]

## LatentDirichletAllocation.score {doc}
Calculate approximate log-likelihood as score.

        Parameters
        ----------
        X : array-like or sparse matrix, shape=(n_samples, n_features)
            Document word matrix.

        y : Ignored

        Returns
        -------
        score : float
            Use approximate bound as score.
        

## LatentDirichletAllocation._perplexity_precomp_distr {doc}
Calculate approximate perplexity for data X with ability to accept
        precomputed doc_topic_distr

        Perplexity is defined as exp(-1. * log-likelihood per word)

        Parameters
        ----------
        X : array-like or sparse matrix, [n_samples, n_features]
            Document word matrix.

        doc_topic_distr : None or array, shape=(n_samples, n_components)
            Document topic distribution.
            If it is None, it will be generated by applying transform on X.

        Returns
        -------
        score : float
            Perplexity score.
        

## LatentDirichletAllocation.perplexity {doc}
Calculate approximate perplexity for data X.

        Perplexity is defined as exp(-1. * log-likelihood per word)

        .. versionchanged:: 0.19
           *doc_topic_distr* argument has been deprecated and is ignored
           because user no longer has access to unnormalized distribution

        Parameters
        ----------
        X : array-like or sparse matrix, [n_samples, n_features]
            Document word matrix.

        doc_topic_distr : None or array, shape=(n_samples, n_components)
            Document topic distribution.
            This argument is deprecated and is currently being ignored.

            .. deprecated:: 0.19

        sub_sampling : bool
            Do sub-sampling or not.

        Returns
        -------
        score : float
            Perplexity score.
        
