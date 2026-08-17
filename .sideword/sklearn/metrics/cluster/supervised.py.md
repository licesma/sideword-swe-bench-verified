---
style: numpy
---

## <module> {doc}
Utilities to evaluate the clustering performance of models.

Functions named as *_score return a scalar value to maximize: the higher the
better.


## <module> {lead}
Authors: Olivier Grisel <olivier.grisel@ensta.org>
         Wei LI <kuantkid@gmail.com>
         Diego Molla <dmolla-aliod@gmail.com>
         Arnaud Fouchet <foucheta@gmail.com>
         Thierry Guillemot <thierry.guillemot.work@gmail.com>
         Gregory Stupp <stuppie@gmail.com>
         Joel Nothman <joel.nothman@gmail.com>
         Arya McCarthy <arya@jhu.edu>
License: BSD 3 clause

## _comb2#return {lead}
the exact version is faster for k == 2: use it by default globally in
this module instead of the float approximate variant

## check_clusterings {doc}
Check that the labels arrays are 1D and of same dimension.

    Parameters
    ----------
    labels_true : int array, shape = [n_samples]
        The true labels

    labels_pred : int array, shape = [n_samples]
        The predicted labels
    

## check_clusterings#if:labels_true.ndim != 1 {lead}
input checks

## _generalized_average {doc}
Return a particular mean of two numbers.

## contingency_matrix {doc}
Build a contingency matrix describing the relationship between labels.

    Parameters
    ----------
    labels_true : int array, shape = [n_samples]
        Ground truth class labels to be used as a reference

    labels_pred : array, shape = [n_samples]
        Cluster labels to evaluate

    eps : None or float, optional.
        If a float, that value is added to all values in the contingency
        matrix. This helps to stop NaN propagation.
        If ``None``, nothing is adjusted.

    sparse : boolean, optional.
        If True, return a sparse CSR continency matrix. If ``eps is not None``,
        and ``sparse is True``, will throw ValueError.

        .. versionadded:: 0.18

    Returns
    -------
    contingency : {array-like, sparse}, shape=[n_classes_true, n_classes_pred]
        Matrix :math:`C` such that :math:`C_{i, j}` is the number of samples in
        true class :math:`i` and in predicted class :math:`j`. If
        ``eps is None``, the dtype of this array will be integer. If ``eps`` is
        given, the dtype will be float.
        Will be a ``scipy.sparse.csr_matrix`` if ``sparse=True``.
    

## contingency_matrix#assign:contingency {lead}
Using coo_matrix to accelerate simple histogram calculation,
i.e. bins are consecutive integers
Currently, coo_matrix is faster than histogram2d for simple cases

## contingency_matrix#if:sparse/else/if:eps is not None/assign:contingency {lead}
don't use += as contingency is integer

## adjusted_rand_score {lead}
clustering measures

## adjusted_rand_score#if:n_classes == n_clusters == 1 or n_classes == n_clusters == 0 or n_classes == n_clusters == n_samples {lead}
Special limit cases: no clustering since the data is not split;
or trivial clustering where each document is assigned a unique cluster.
These are perfect matches hence return 1.0.

## adjusted_rand_score#assign:contingency {lead}
Compute the ARI using the contingency data

## homogeneity_completeness_v_measure {doc}
Compute the homogeneity and completeness and V-Measure scores at once.

    Those metrics are based on normalized conditional entropy measures of
    the clustering labeling to evaluate given the knowledge of a Ground
    Truth class labels of the same samples.

    A clustering result satisfies homogeneity if all of its clusters
    contain only data points which are members of a single class.

    A clustering result satisfies completeness if all the data points
    that are members of a given class are elements of the same cluster.

    Both scores have positive values between 0.0 and 1.0, larger values
    being desirable.

    Those 3 metrics are independent of the absolute values of the labels:
    a permutation of the class or cluster label values won't change the
    score values in any way.

    V-Measure is furthermore symmetric: swapping ``labels_true`` and
    ``label_pred`` will give the same score. This does not hold for
    homogeneity and completeness. V-Measure is identical to
    :func:`normalized_mutual_info_score` with the arithmetic averaging
    method.

    Read more in the :ref:`User Guide <homogeneity_completeness>`.

    Parameters
    ----------
    labels_true : int array, shape = [n_samples]
        ground truth class labels to be used as a reference

    labels_pred : array, shape = [n_samples]
        cluster labels to evaluate

    beta : float
        Ratio of weight attributed to ``homogeneity`` vs ``completeness``.
        If ``beta`` is greater than 1, ``completeness`` is weighted more
        strongly in the calculation. If ``beta`` is less than 1,
        ``homogeneity`` is weighted more strongly.

    Returns
    -------
    homogeneity : float
       score between 0.0 and 1.0. 1.0 stands for perfectly homogeneous labeling

    completeness : float
       score between 0.0 and 1.0. 1.0 stands for perfectly complete labeling

    v_measure : float
        harmonic mean of the first two

    See also
    --------
    homogeneity_score
    completeness_score
    v_measure_score
    

## mutual_info_score {doc}
Mutual Information between two clusterings.

    The Mutual Information is a measure of the similarity between two labels of
    the same data. Where :math:`|U_i|` is the number of the samples
    in cluster :math:`U_i` and :math:`|V_j|` is the number of the
    samples in cluster :math:`V_j`, the Mutual Information
    between clusterings :math:`U` and :math:`V` is given as:

    .. math::

        MI(U,V)=\\sum_{i=1}^{|U|} \\sum_{j=1}^{|V|} \\frac{|U_i\\cap V_j|}{N}
        \\log\\frac{N|U_i \\cap V_j|}{|U_i||V_j|}

    This metric is independent of the absolute values of the labels:
    a permutation of the class or cluster label values won't change the
    score value in any way.

    This metric is furthermore symmetric: switching ``label_true`` with
    ``label_pred`` will return the same score value. This can be useful to
    measure the agreement of two independent label assignments strategies
    on the same dataset when the real ground truth is not known.

    Read more in the :ref:`User Guide <mutual_info_score>`.

    Parameters
    ----------
    labels_true : int array, shape = [n_samples]
        A clustering of the data into disjoint subsets.

    labels_pred : array, shape = [n_samples]
        A clustering of the data into disjoint subsets.

    contingency : {None, array, sparse matrix}, \
                  shape = [n_classes_true, n_classes_pred]
        A contingency matrix given by the :func:`contingency_matrix` function.
        If value is ``None``, it will be computed, otherwise the given value is
        used, with ``labels_true`` and ``labels_pred`` ignored.

    Returns
    -------
    mi : float
       Mutual information, a non-negative value

    Notes
    -----
    The logarithm used is the natural logarithm (base-e).

    See also
    --------
    adjusted_mutual_info_score: Adjusted against chance Mutual Information
    normalized_mutual_info_score: Normalized Mutual Information
    

## mutual_info_score#if:isinstance(contingency, np.ndarray)/assign:nzx, nzy {lead}
For an array

## mutual_info_score#if:isinstance(contingency, np.ndarray)/elif:sp.issparse(contingency)/assign:nzx, nzy, nz_val {lead}
For a sparse matrix

## mutual_info_score#assign:outer {lead}
Don't need to calculate the full outer product, just for non-zeroes

## adjusted_mutual_info_score#if:classes.shape[0] == clusters.shape[0] == 1 or classes.shape[0] == clusters.shape[0] == 0 {lead}
Special limit cases: no clustering since the data is not split.
This is a perfect match hence return 1.0.

## adjusted_mutual_info_score#assign:mi {lead}
Calculate the MI for the two clusterings

## adjusted_mutual_info_score#assign:emi {lead}
Calculate the expected value for the mutual information

## adjusted_mutual_info_score#assign:h_true, h_pred {lead}
Calculate entropy for each labeling

## adjusted_mutual_info_score#if:denominator < 0 {lead}
Avoid 0.0 / 0.0 when expectation equals maximum, i.e a perfect match.
normalizer should always be >= emi, but because of floating-point
representation, sometimes emi is slightly larger. Correct this
by preserving the sign.

## normalized_mutual_info_score#if:classes.shape[0] == clusters.shape[0] == 1 or classes.shape[0] == clusters.shape[0] == 0 {lead}
Special limit cases: no clustering since the data is not split.
This is a perfect match hence return 1.0.

## normalized_mutual_info_score#assign:mi {lead}
Calculate the MI for the two clusterings

## normalized_mutual_info_score#assign:h_true, h_pred {lead}
Calculate the expected value for the mutual information
Calculate entropy for each labeling

## normalized_mutual_info_score#assign:normalizer~2 {lead}
Avoid 0.0 / 0.0 when either entropy is zero.

## entropy {doc}
Calculates the entropy for a labeling.

    Parameters
    ----------
    labels : int array, shape = [n_samples]
        The labels

    Notes
    -----
    The logarithm used is the natural logarithm (base-e).
    

## entropy#return {lead}
log(a / b) should be calculated as log(a) - log(b) for
possible loss of precision
