---
style: plain
---

## <module> {doc}

=======================================
Release Highlights for scikit-learn 1.1
=======================================

.. currentmodule:: sklearn

We are pleased to announce the release of scikit-learn 1.1! Many bug fixes
and improvements were added, as well as some new key features. We detail
below a few of the major features of this release. **For an exhaustive list of
all the changes**, please refer to the :ref:`release notes <changes_1_1>`.

To install the latest version (with pip)::

    pip install --upgrade scikit-learn

or with conda::

    conda install -c conda-forge scikit-learn



## <module>#import:sklearn.ensemble {lead}
Quantile loss in :class:`ensemble.HistGradientBoostingRegressor`
----------------------------------------------------------------
:class:`ensemble.HistGradientBoostingRegressor` can model quantiles with
`loss="quantile"` and the new parameter `quantile`.

## rng {lead}
Simple regression function for X * cos(X)

## <module>#import:sklearn.compose {lead}
`get_feature_names_out` Available in all Transformers
-----------------------------------------------------
:term:`get_feature_names_out` is now available in all Transformers. This enables
:class:`pipeline.Pipeline` to construct the output feature names for more complex
pipelines:

## <module>#import:pandas {lead}
Here we slice the pipeline to include all the steps but the last one. The output
feature names of this pipeline slice are the features put into logistic
regression. These names correspond directly to the coefficients in the logistic
regression:

## <module>#import:sklearn.preprocessing~2 {lead}
Grouping infrequent categories in :class:`OneHotEncoder`
--------------------------------------------------------
:class:`OneHotEncoder` supports aggregating infrequent categories into a single
output for each feature. The parameters to enable the gathering of infrequent
categories are `min_frequency` and `max_categories`. See the
:ref:`User Guide <one_hot_encoder_infrequent_categories>` for more details.

## encoded {lead}
Since dog and snake are infrequent categories, they are grouped together when
transformed:

## <module>#import:numpy~3 {lead~1}
Performance improvements
------------------------
Reductions on pairwise distances for dense float64 datasets has been refactored
to better take advantage of non-blocking thread parallelism. For example,
:meth:`neighbors.NearestNeighbors.kneighbors` and
:meth:`neighbors.NearestNeighbors.radius_neighbors` can respectively be up to ×20 and
×5 faster than previously. In summary, the following functions and estimators
now benefit from improved performance:

- :func:`metrics.pairwise_distances_argmin`
- :func:`metrics.pairwise_distances_argmin_min`
- :class:`cluster.AffinityPropagation`
- :class:`cluster.Birch`
- :class:`cluster.MeanShift`
- :class:`cluster.OPTICS`
- :class:`cluster.SpectralClustering`
- :func:`feature_selection.mutual_info_regression`
- :class:`neighbors.KNeighborsClassifier`
- :class:`neighbors.KNeighborsRegressor`
- :class:`neighbors.RadiusNeighborsClassifier`
- :class:`neighbors.RadiusNeighborsRegressor`
- :class:`neighbors.LocalOutlierFactor`
- :class:`neighbors.NearestNeighbors`
- :class:`manifold.Isomap`
- :class:`manifold.LocallyLinearEmbedding`
- :class:`manifold.TSNE`
- :func:`manifold.trustworthiness`
- :class:`semi_supervised.LabelPropagation`
- :class:`semi_supervised.LabelSpreading`

To know more about the technical details of this work, you can read
`this suite of blog posts <https://blog.scikit-learn.org/technical/performances/>`_.

Moreover, the computation of loss functions has been refactored using
Cython resulting in performance improvements for the following estimators:

- :class:`linear_model.LogisticRegression`
- :class:`linear_model.GammaRegressor`
- :class:`linear_model.PoissonRegressor`
- :class:`linear_model.TweedieRegressor`

## <module>#import:numpy~3 {lead~2}
MiniBatchNMF: an online version of NMF
--------------------------------------
The new class :class:`decomposition.MiniBatchNMF` implements a faster but less
accurate version of non-negative matrix factorization (:class:`decomposition.NMF`).
:class:`MiniBatchNMF` divides the data into mini-batches and optimizes the NMF model
in an online manner by cycling over the mini-batches, making it better suited for
large datasets. In particular, it implements `partial_fit`, which can be used for
online learning when the data is not readily available from the start, or when the
data does not fit into memory.

## <module>#import:sklearn.datasets~2 {lead}
BisectingKMeans: divide and cluster
-----------------------------------
The new class :class:`cluster.BisectingKMeans` is a variant of :class:`KMeans`, using
divisive hierarchical clustering. Instead of creating all centroids at once, centroids
are picked progressively based on a previous clustering: a cluster is split into two
new clusters repeatedly until the target number of clusters is reached, giving a
hierarchical structure to the clustering.
