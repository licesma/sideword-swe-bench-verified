---
style: plain
---

## <module> {doc}

=======================================================================================
Topic extraction with Non-negative Matrix Factorization and Latent Dirichlet Allocation
=======================================================================================

This is an example of applying :class:`sklearn.decomposition.NMF` and
:class:`sklearn.decomposition.LatentDirichletAllocation` on a corpus
of documents and extract additive models of the topic structure of the
corpus.  The output is a list of topics, each represented as a list of
terms (weights are not shown).

Non-negative Matrix Factorization is applied with two different objective
functions: the Frobenius norm, and the generalized Kullback-Leibler divergence.
The latter is equivalent to Probabilistic Latent Semantic Indexing.

The default parameters (n_samples / n_features / n_components) should make
the example runnable in a couple of tens of seconds. You can try to
increase the dimensions of the problem, but be aware that the time
complexity is polynomial in NMF. In LDA, the time complexity is
proportional to (n_samples * iterations).



## <module>#import:__future__ {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
        Lars Buitinck
        Chyi-Kwei Yau <chyikwei.yau@gmail.com>
License: BSD 3 clause

## <module>#call:print~1 {lead}
Load the 20 newsgroups dataset and vectorize it. We use a few heuristics
to filter out useless terms early on: the posts are stripped of headers,
footers and quoted replies, and common English words, words occurring in
only one document or in at least 95% of the documents are removed.

## <module>#call:print~3 {lead}
Use tf-idf features for NMF.

## <module>#call:print~5 {lead}
Use tf (raw term count) features for LDA.

## <module>#call:print~8 {lead}
Fit the NMF model

## <module>#call:print~11 {lead}
Fit the NMF model
