---
style: plain
---

## <module> {doc}

=====================================================================
The Johnson-Lindenstrauss bound for embedding with random projections
=====================================================================


The `Johnson-Lindenstrauss lemma`_ states that any high dimensional
dataset can be randomly projected into a lower dimensional Euclidean
space while controlling the distortion in the pairwise distances.

.. _`Johnson-Lindenstrauss lemma`: https://en.wikipedia.org/wiki/Johnson%E2%80%93Lindenstrauss_lemma


## <module>#if:LooseVersion(matplotlib.__version__) >= '2.1' {lead}
`normed` is being deprecated in favor of `density` in histograms

## eps_range {lead~1}
\#########################################################
Theoretical bounds
==================
The distortion introduced by a random projection `p` is asserted by
the fact that `p` is defining an eps-embedding with good probability
as defined by:

.. math::
   (1 - eps) \|u - v\|^2 < \|p(u) - p(v)\|^2 < (1 + eps) \|u - v\|^2

Where u and v are any rows taken from a dataset of shape [n_samples,
n_features] and p is a projection by a random Gaussian N(0, 1) matrix
with shape [n_components, n_features] (or a sparse Achlioptas matrix).

The minimum number of components to guarantees the eps-embedding is
given by:

.. math::
   n\_components >= 4 log(n\_samples) / (eps^2 / 2 - eps^3 / 3)


The first plot shows that with an increasing number of samples ``n_samples``,
the minimal number of dimensions ``n_components`` increased logarithmically
in order to guarantee an ``eps``-embedding.

## eps_range {lead~2}
range of admissible distortions

## n_samples_range {lead}
range of number of samples (observation) to embed

## <module>#assign:eps_range~2 {lead~1}
\#########################################################
The second plot shows that an increase of the admissible
distortion ``eps`` allows to reduce drastically the minimal number of
dimensions ``n_components`` for a given number of samples ``n_samples``

## <module>#assign:eps_range~2 {lead~2}
range of admissible distortions

## <module>#assign:n_samples_range~2 {lead}
range of number of samples (observation) to embed

## <module>#if:'--use-digits-dataset' in sys.argv {lead}
\#########################################################
Empirical validation
====================

We validate the above bounds on the 20 newsgroups text document
(TF-IDF word frequencies) dataset or on the digits dataset:

- for the 20 newsgroups dataset some 500 documents with 100k
  features in total are projected using a sparse random matrix to smaller
  euclidean spaces with various values for the target number of dimensions
  ``n_components``.

- for the digits dataset, some 8x8 gray level pixels data for 500
  handwritten digits pictures are randomly projected to spaces for various
  larger number of dimensions ``n_components``.

The default dataset is the 20 newsgroups dataset. To run the example on the
digits dataset, pass the ``--use-digits-dataset`` command line argument to
this script.

## <module>#assign:n_samples, n_features {lead}
\#########################################################
For each value of ``n_components``, we plot:

- 2D distribution of sample pairs with pairwise distances in original
  and projected spaces as x and y axis respectively.

- 1D histogram of the ratio of those distances (projected / original).

## nonzero {lead}
select only non-identical samples pairs

## <module>#for:n_components in n_components_range/call:plt.title~2/arg:"Histogram of pairwise distance rates for n_components=%d" % n_components {post}
TODO: compute the expected value of eps and add them to the previous plot
as vertical lines / region

## <module>#call:plt.show~3 {post}
\#########################################################
We can see that for low values of ``n_components`` the distribution is wide
with many distorted pairs and a skewed distribution (due to the hard
limit of zero ratio on the left as distances are always positives)
while for larger values of n_components the distortion is controlled
and the distances are well preserved by the random projection.

## <module> {post}
\#########################################################
Remarks
=======

According to the JL lemma, projecting 500 samples without too much distortion
will require at least several thousands dimensions, irrespective of the
number of features of the original dataset.

Hence using random projections on the digits dataset which only has 64
features in the input space does not make sense: it does not allow
for dimensionality reduction in this case.

On the twenty newsgroups on the other hand the dimensionality can be
decreased from 56436 down to 10000 while reasonably preserving
pairwise distances.
