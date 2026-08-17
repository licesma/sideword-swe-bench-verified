---
style: numpy
---

## <module> {doc}


=============================================================
Online Latent Dirichlet Allocation with variational inference
=============================================================

This implementation is modified from Matthew D. Hoffman's onlineldavb code
Link: https://github.com/blei-lab/onlineldavb


## <module>#import:numbers {lead}
Author: Chyi-Kwei Yau
Author: Matthew D. Hoffman (original onlineldavb implementation)

## _update_doc_distribution {doc}
E-step: update document-topic distribution.

    Parameters
    ----------
    X : {array-like, sparse matrix} of shape (n_samples, n_features)
        Document word matrix.

    exp_topic_word_distr : ndarray of shape (n_topics, n_features)
        Exponential value of expectation of log topic word distribution.
        In the literature, this is `exp(E[log(beta)])`.

    doc_topic_prior : float
        Prior of document topic distribution `theta`.

    max_doc_update_iter : int
        Max number of iterations for updating document topic distribution in
        the E-step.

    mean_change_tol : float
        Stopping tolerance for updating document topic distribution in E-step.

    cal_sstats : bool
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

## _update_doc_distribution#assign:ctype {lead}
These cython functions are called in a nested loop on usually very small arrays
(lenght=n_topics). In that case, finding the appropriate signature of the
fused-typed function can be more costly than its execution, hence the dispatch
is done outside of the loop.

## _update_doc_distribution#for:idx_d in range(n_samples)/assign:exp_doc_topic_d {lead}
The next one is a copy, since the inner loop overwrites it.

## _update_doc_distribution#for:idx_d in range(n_samples)/for:_ in range(0, max_doc_update_iter) {lead}
Iterate between `doc_topic_d` and `norm_phi` until convergence

## _update_doc_distribution#for:idx_d in range(n_samples)/for:_ in range(0, max_doc_update_iter)/assign:norm_phi {lead}
The optimal phi_{dwk} is proportional to
exp(E[log(theta_{dk})]) * exp(E[log(beta_{dw})]).

## _update_doc_distribution#for:idx_d in range(n_samples)/for:_ in range(0, max_doc_update_iter)/call:dirichlet_expectation_1d {lead}
Note: adds doc_topic_prior to doc_topic_d, in-place.

## _update_doc_distribution#for:idx_d in range(n_samples)/if:cal_sstats {lead}
Contribution of document d to the expected sufficient
statistics for the M step.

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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        cal_sstats : bool
            Parameter that indicate whether to calculate sufficient statistics
            or not. Set ``cal_sstats`` to True when we need to run M-step.

        random_init : bool
            Parameter that indicate whether to initialize document topic
            distribution randomly in the E-step. Set it to True in training
            steps.

        parallel : joblib.Parallel, default=None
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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        total_samples : int
            Total number of documents. It is only used when
            batch_update is `False`.

        batch_update : bool
            Parameter that controls updating method.
            `True` for batch learning, `False` for online learning.

        parallel : joblib.Parallel, default=None
            Pre-initialized instance of joblib.Parallel

        Returns
        -------
        doc_topic_distr : ndarray of shape (n_samples, n_components)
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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self
            Partially fitted estimator.
        

## LatentDirichletAllocation.partial_fit#if:first_time~2 {lead}
initialize parameters or check

## LatentDirichletAllocation.fit {doc}
Learn model for the data X with variational Bayes method.

        When `learning_method` is 'online', use mini-batch update.
        Otherwise, use batch update.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        y : Ignored
            Not used, present here for API consistency by convention.

        Returns
        -------
        self
            Fitted estimator.
        

## LatentDirichletAllocation.fit#call:self._init_latent_vars {lead}
initialize parameters

## LatentDirichletAllocation.fit#assign:last_bound {lead}
change to perplexity later

## LatentDirichletAllocation.fit#with:Parallel(n_jobs=n_jobs, verbose=max(0, self.verbose - 1))/for:i in range(max_iter)/if:learning_method == "online"/else/call:self._em_step {lead}
batch update

## LatentDirichletAllocation.fit#with:Parallel(n_jobs=n_jobs, verbose=max(0, self.verbose - 1))/for:i in range(max_iter)/if:evaluate_every > 0 and (i + 1) % evaluate_every == 0 {lead}
check perplexity

## LatentDirichletAllocation.fit#assign:doc_topics_distr, _ {lead}
calculate final perplexity value on train set

## LatentDirichletAllocation._unnormalized_transform {doc}
Transform data X according to fitted model.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        Returns
        -------
        doc_topic_distr : ndarray of shape (n_samples, n_components)
            Document topic distribution for X.
        

## LatentDirichletAllocation.transform {doc}
Transform data X according to the fitted model.

           .. versionchanged:: 0.18
              *doc_topic_distr* is now normalized

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        Returns
        -------
        doc_topic_distr : ndarray of shape (n_samples, n_components)
            Document topic distribution for X.
        

## LatentDirichletAllocation._approx_bound {doc}
Estimate the variational bound.

        Estimate the variational bound over "all documents" using only the
        documents passed in as X. Since log-likelihood of each word cannot
        be computed directly, we use this bound to estimate it.

        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        doc_topic_distr : ndarray of shape (n_samples, n_components)
            Document topic distribution. In the literature, this is called
            gamma.

        sub_sampling : bool, default=False
            Compensate for subsampling of documents.
            It is used in calculate bound in online learning.

        Returns
        -------
        score : float

        

## LatentDirichletAllocation._approx_bound._loglikelihood#assign:score~1 {lead}
calculate log-likelihood

## LatentDirichletAllocation._approx_bound#for:idx_d in range(0, n_samples) {lead}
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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        y : Ignored
            Not used, present here for API consistency by convention.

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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        doc_topic_distr : ndarray of shape (n_samples, n_components), \
                default=None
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
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            Document word matrix.

        sub_sampling : bool
            Do sub-sampling or not.

        Returns
        -------
        score : float
            Perplexity score.
        

## LatentDirichletAllocation._n_features_out {doc}
Number of transformed output features.
