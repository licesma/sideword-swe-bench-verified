---
style: numpy
---

## <module> {doc}
RCV1 dataset.

The dataset page is available at

    http://jmlr.csail.mit.edu/papers/volume5/lewis04a/


## <module>#import:logging {lead}
Author: Tom Dupre la Tour
License: BSD 3 clause

## XY_METADATA {lead}
The original vectorized data can be found at:
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/a13-vector-files/lyrl2004_vectors_test_pt0.dat.gz
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/a13-vector-files/lyrl2004_vectors_test_pt1.dat.gz
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/a13-vector-files/lyrl2004_vectors_test_pt2.dat.gz
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/a13-vector-files/lyrl2004_vectors_test_pt3.dat.gz
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/a13-vector-files/lyrl2004_vectors_train.dat.gz
while the original stemmed token files can be found
in the README, section B.12.i.:
   http://www.ai.mit.edu/projects/jmlr/papers/volume5/lewis04a/lyrl2004_rcv1v2_README.htm

## TOPICS_METADATA {lead}
The original data can be found at:
http://jmlr.csail.mit.edu/papers/volume5/lewis04a/a08-topic-qrels/rcv1-v2.topics.qrels.gz

## fetch_rcv1 {doc}
Load the RCV1 multilabel dataset (classification).

    Download it if necessary.

    Version: RCV1-v2, vectors, full sets, topics multilabels.

    =================   =====================
    Classes                               103
    Samples total                      804414
    Dimensionality                      47236
    Features            real, between 0 and 1
    =================   =====================

    Read more in the :ref:`User Guide <rcv1_dataset>`.

    .. versionadded:: 0.17

    Parameters
    ----------
    data_home : string, optional
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    subset : string, 'train', 'test', or 'all', default='all'
        Select the dataset to load: 'train' for the training set
        (23149 samples), 'test' for the test set (781265 samples),
        'all' for both, with the training samples first if shuffle is False.
        This follows the official LYRL2004 chronological split.

    download_if_missing : boolean, default=True
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    random_state : int, RandomState instance or None (default)
        Determines random number generation for dataset shuffling. Pass an int
        for reproducible output across multiple function calls.
        See :term:`Glossary <random_state>`.

    shuffle : bool, default=False
        Whether to shuffle dataset.

    return_X_y : boolean, default=False.
        If True, returns ``(dataset.data, dataset.target)`` instead of a Bunch
        object. See below for more information about the `dataset.data` and
        `dataset.target` object.

        .. versionadded:: 0.20

    Returns
    -------
    dataset : dict-like object with the following attributes:

    dataset.data : scipy csr array, dtype np.float64, shape (804414, 47236)
        The array has 0.16% of non zero values.

    dataset.target : scipy csr array, dtype np.uint8, shape (804414, 103)
        Each sample has a value of 1 in its categories, and 0 in others.
        The array has 3.15% of non zero values.

    dataset.sample_id : numpy array, dtype np.uint32, shape (804414,)
        Identification number of each sample, as ordered in dataset.data.

    dataset.target_names : numpy array, dtype object, length (103)
        Names of each target (RCV1 topics), as ordered in dataset.target.

    dataset.DESCR : string
        Description of the RCV1 dataset.

    (data, target) : tuple if ``return_X_y`` is True

        .. versionadded:: 0.20
    

## fetch_rcv1#if:download_if_missing and (not exists(samples_path) or not exists(sample_id_path)) {lead}
load data (X) and sample_id

## fetch_rcv1#if:download_if_missing and (not exists(samples_path) or not exists(sample_id_path))/assign:X {lead}
Training data is before testing data

## fetch_rcv1#if:download_if_missing and (not exists(samples_path) or not exists(sample_id_path))/for:f in files {lead}
delete archives

## fetch_rcv1#if:download_if_missing and (not exists(samples_path) or not exists(sample_id_path))/else/assign:X, sample_id/arg:[samples_path, sample_id_path]/item:samples_path {post}
TODO: Revert to the following two lines in v0.23
X = joblib.load(samples_path)
sample_id = joblib.load(sample_id_path)

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path)) {lead}
load target (y), categories, and sample_id_bis

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/assign:n_cat {lead}
parse the target file

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/call:remove {lead}
delete archive

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/assign:permutation {lead}
Samples in X are ordered with sample_id,
whereas in y, they are ordered with sample_id_bis.

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/assign:categories~1 {lead}
save category names in a list, with same order than y

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/assign:order {lead}
reorder categories in lexicographic order

## fetch_rcv1#if:download_if_missing and (not exists(sample_topics_path) or not exists(topics_path))/else/assign:y, categories/arg:[sample_topics_path, topics_path]/item:sample_topics_path {post}
TODO: Revert to the following two lines in v0.23
y = joblib.load(sample_topics_path)
categories = joblib.load(topics_path)

## _inverse_permutation {doc}
inverse permutation p

## _inverse_permutation#call:np.put/arg:s {trail}
s[p] = i

## _find_permutation {doc}
find the permutation from a to b
