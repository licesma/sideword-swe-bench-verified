---
style: numpy
---

## <module>#import:os.path {lead}
Authors: Peter Prettenhofer
License: BSD 3 clause

## ARCHIVE {lead}
The original data can be found at:
http://www.dcc.fc.up.pt/~ltorgo/Regression/cal_housing.tgz

## MODULE_DOCS {lead}
Grab the module-level docstring to use as a description of the
dataset

## fetch_california_housing {doc}
Loader for the California housing dataset from StatLib.

    Read more in the :ref:`User Guide <datasets>`.

    Parameters
    ----------
    data_home : optional, default: None
        Specify another download and cache folder for the datasets. By default
        all scikit-learn data is stored in '~/scikit_learn_data' subfolders.

    download_if_missing : optional, default=True
        If False, raise a IOError if the data is not locally available
        instead of trying to download the data from the source site.

    Returns
    -------
    dataset : dict-like object with the following attributes:

    dataset.data : ndarray, shape [20640, 8]
        Each row corresponding to the 8 feature values in order.

    dataset.target : numpy array of shape (20640,)
        Each value corresponds to the average house value in units of 100,000.

    dataset.feature_names : array of length 8
        Array of ordered feature names used in the dataset.

    dataset.DESCR : string
        Description of the California housing dataset.

    Notes
    ------

    This dataset consists of 20,640 samples and 9 features.
    

## fetch_california_housing#if:not exists(filepath)/with:tarfile.open(mode="r:gz", name=archive_path)/assign:columns_index {lead}
Columns are not in the same order compared to the previous
URL resource on lib.stat.cmu.edu

## fetch_california_housing#assign:data[:, 2] {lead}
avg rooms = total rooms / households

## fetch_california_housing#assign:data[:, 3] {lead}
avg bed rooms = total bed rooms / households

## fetch_california_housing#assign:data[:, 5] {lead}
avg occupancy = population / households

## fetch_california_housing#assign:target {lead}
target in units of 100,000
